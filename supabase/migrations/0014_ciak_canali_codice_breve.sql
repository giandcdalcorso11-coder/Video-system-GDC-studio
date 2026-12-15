-- Codice breve della sessione (8 caratteri, es. 7F3K-92QD = prime 8 lettere del canale in maiuscolo):
-- la regia lo pubblica con il collegamento di abbinamento (solo parte pubblica), le camere lo risolvono.
-- Applicata sul progetto GDC project 2 come migrazione «ciak_canali_codice_breve» (testo identico a quello eseguito).
-- Tabelle ciak_canali, ciak_tentativi (RLS attiva, nessun permesso diretto); funzioni ciak_pubblica_canale, ciak_chiudi_canale,
-- ciak_risolvi_codice (eseguibili da anon: limite di 20 codici sbagliati al minuto in tutto il sistema).

create table if not exists public.ciak_canali (
  codice text primary key check (codice ~ '^[A-Z0-9]{8}$'),
  collegamento text not null check (char_length(collegamento) between 20 and 1200),
  nome text not null default '',
  creato_il timestamptz not null default now(),
  scade_il timestamptz not null default (now() + interval '24 hours'),
  chiuso boolean not null default false
);
create table if not exists public.ciak_tentativi (
  quando timestamptz not null default now(),
  esito text not null
);
create index if not exists ciak_tentativi_quando on public.ciak_tentativi(quando);
alter table public.ciak_canali enable row level security;
alter table public.ciak_tentativi enable row level security;
revoke all on public.ciak_canali, public.ciak_tentativi from anon, authenticated;

create or replace function public.ciak_pubblica_canale(p_codice text, p_collegamento text, p_nome text default '', p_ore int default 24) returns void
language plpgsql security definer set search_path = public as $$
declare c text := upper(regexp_replace(coalesce(p_codice,''), '[^A-Za-z0-9]', '', 'g'));
begin
  if c !~ '^[A-Z0-9]{8}$' or p_collegamento !~ '^gdc1\.[A-Za-z0-9_-]{16,}$' then raise exception 'non valido'; end if;
  insert into public.ciak_canali(codice, collegamento, nome, scade_il) values (c, p_collegamento, left(coalesce(p_nome,''),60), now() + make_interval(hours => greatest(1, least(coalesce(p_ore,24), 72))))
  on conflict (codice) do update set nome = excluded.nome, scade_il = excluded.scade_il where public.ciak_canali.collegamento = excluded.collegamento;
  delete from public.ciak_canali where scade_il < now() - interval '2 days';
end $$;

create or replace function public.ciak_chiudi_canale(p_codice text, p_collegamento text) returns void
language plpgsql security definer set search_path = public as $$
begin
  update public.ciak_canali set chiuso = true where codice = upper(regexp_replace(coalesce(p_codice,''), '[^A-Za-z0-9]', '', 'g')) and collegamento = p_collegamento;
end $$;

create or replace function public.ciak_risolvi_codice(p_codice text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare c text := upper(regexp_replace(coalesce(p_codice,''), '[^A-Za-z0-9]', '', 'g')); r public.ciak_canali;
begin
  if (select count(*) from public.ciak_tentativi where quando > now() - interval '1 minute' and esito = 'no') >= 20 then
    return jsonb_build_object('esito', 'troppi-tentativi');
  end if;
  delete from public.ciak_tentativi where quando < now() - interval '1 day';
  select * into r from public.ciak_canali where codice = c;
  if not found then insert into public.ciak_tentativi(esito) values ('no'); return jsonb_build_object('esito', 'non-trovato'); end if;
  if r.chiuso or r.scade_il < now() then return jsonb_build_object('esito', 'conclusa', 'nome', r.nome); end if;
  insert into public.ciak_tentativi(esito) values ('si');
  return jsonb_build_object('esito', 'ok', 'collegamento', r.collegamento, 'nome', r.nome);
end $$;

revoke all on function public.ciak_pubblica_canale(text, text, text, int), public.ciak_chiudi_canale(text, text), public.ciak_risolvi_codice(text) from public;
grant execute on function public.ciak_pubblica_canale(text, text, text, int), public.ciak_chiudi_canale(text, text), public.ciak_risolvi_codice(text) to anon, authenticated;
