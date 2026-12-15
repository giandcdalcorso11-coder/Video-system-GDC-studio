-- Dashboard riservata al titolare: ruolo admin, registro delle consultazioni, codici invito e funzioni di sola lettura.
-- Tutto con prefisso ciak_ (progetto condiviso con un'altra app). Le tabelle non hanno policy: si accede solo dalle funzioni,
-- che controllano ciak_is_admin() e scrivono ogni consultazione in ciak_audit.

create table if not exists public.ciak_admin (
  user_id uuid primary key references auth.users(id) on delete cascade,
  creato_il timestamptz not null default now()
);
create table if not exists public.ciak_audit (
  id bigserial primary key,
  quando timestamptz not null default now(),
  admin_id uuid,
  azione text not null,
  dettaglio jsonb
);
create table if not exists public.ciak_codici (
  id uuid primary key default gen_random_uuid(),
  codice text not null unique,
  per text not null default '',
  ore int not null default 0 check (ore >= 0),
  scade_il timestamptz,
  usi int not null default 0,
  usi_max int not null default 1 check (usi_max >= 1),
  permessi jsonb not null default '{}'::jsonb,
  stato text not null default 'attivo' check (stato in ('attivo','revocato')),
  creato_il timestamptz not null default now(),
  creato_da uuid
);
alter table public.ciak_admin enable row level security;
alter table public.ciak_audit enable row level security;
alter table public.ciak_codici enable row level security;
revoke all on public.ciak_admin, public.ciak_audit, public.ciak_codici from anon, authenticated;
revoke all on sequence public.ciak_audit_id_seq from anon, authenticated;

create or replace function public.ciak_is_admin() returns boolean
language sql security definer set search_path = public stable as $$
  select exists (select 1 from public.ciak_admin where user_id = (select auth.uid()));
$$;

create or replace function public.ciak_admin_guard(p_azione text, p_dett jsonb default '{}'::jsonb) returns void
language plpgsql security definer set search_path = public as $$
begin
  if not public.ciak_is_admin() then raise exception 'riservato'; end if;
  insert into public.ciak_audit(admin_id, azione, dettaglio) values (auth.uid(), p_azione, p_dett);
end $$;

-- minuti di una durata testuale tipo "4 min" o "1 h 5 min"
create or replace function public.ciak_minuti(p jsonb) returns numeric
language sql immutable set search_path = public as $$
  select coalesce(
    nullif(p->>'durata_min','')::numeric,
    (coalesce(substring(p->>'durata' from '(\d+) h'),'0')::numeric * 60) + coalesce(substring(p->>'durata' from '(\d+) min'),'0')::numeric,
    0);
$$;

create or replace function public.ciak_admin_riepilogo() returns jsonb
language plpgsql security definer set search_path = public, auth as $$
declare r jsonb;
begin
  perform public.ciak_admin_guard('riepilogo');
  select jsonb_build_object(
    'iscritti_totale', (select count(*) from public.ciak_profili),
    'iscritti_nuovi', (select count(*) from public.ciak_profili where creato_il > now() - interval '7 days'),
    'ultimo_accesso', (select max(last_sign_in_at) from auth.users u join public.ciak_profili p on p.user_id = u.id),
    'sessioni_oggi', (select count(*) from public.ciak_sessioni where creato_il::date = (now() at time zone 'Europe/Rome')::date),
    'camere_medie', (select round(avg((riepilogo->>'camere')::numeric),1) from public.ciak_sessioni where riepilogo ? 'camere'),
    'minuti_registrati', (select coalesce(sum(public.ciak_minuti(riepilogo)),0) from public.ciak_sessioni where riepilogo is not null),
    'sessioni_giorno', coalesce((select jsonb_agg(jsonb_build_object('giorno', to_char(g.d,'DD/MM'), 'n', coalesce(c.n,0)) order by g.d)
       from generate_series((now() at time zone 'Europe/Rome')::date - 13, (now() at time zone 'Europe/Rome')::date, interval '1 day') as g(d)
       left join (select (creato_il at time zone 'Europe/Rome')::date d, count(*) n from public.ciak_sessioni group by 1) c on c.d = g.d::date), '[]'::jsonb),
    'errori', coalesce((select jsonb_agg(e) from (select jsonb_build_object('messaggio', left(msg, 90), 'n', count(*)) e
       from public.gdc_dev_logs where lv = 'error' and ts > now() - interval '7 days' group by left(msg, 90) order by count(*) desc limit 8) q), '[]'::jsonb)
  ) into r;
  return r;
end $$;

create or replace function public.ciak_admin_cerca(p_testo text, p_tipo text) returns jsonb
language plpgsql security definer set search_path = public, auth as $$
declare t text := '%' || coalesce(trim(p_testo),'') || '%'; r jsonb;
begin
  perform public.ciak_admin_guard('cerca', jsonb_build_object('tipo', p_tipo));
  if p_tipo = 'utente' then
    select coalesce(jsonb_agg(x), '[]'::jsonb) into r from (
      select jsonb_build_object('id', 'u:' || p.user_id, 'titolo', coalesce(nullif(p.nome,''), split_part(u.email,'@',1)), 'dettaglio', u.email || ' · piano ' || p.piano, 'quando', to_char(u.last_sign_in_at at time zone 'Europe/Rome','DD/MM HH24:MI')) x
      from public.ciak_profili p join auth.users u on u.id = p.user_id
      where u.email ilike t or p.nome ilike t order by u.last_sign_in_at desc nulls last limit 30) q;
  elsif p_tipo = 'codice' then
    select coalesce(jsonb_agg(x), '[]'::jsonb) into r from (
      select jsonb_build_object('id', 'c:' || id, 'titolo', codice, 'dettaglio', per || ' · ' || stato, 'quando', to_char(creato_il at time zone 'Europe/Rome','DD/MM HH24:MI')) x
      from public.ciak_codici where codice ilike t or per ilike t order by creato_il desc limit 30) q;
  else
    select coalesce(jsonb_agg(x), '[]'::jsonb) into r from (
      select jsonb_build_object('id', 's:' || s.id, 'titolo', coalesce(nullif(s.nome,''),'Sessione'), 'dettaglio', 'codice ' || s.codice || ' · ' || s.stato || ' · ' || coalesce(u.email,''), 'quando', to_char(s.creato_il at time zone 'Europe/Rome','DD/MM HH24:MI')) x
      from public.ciak_sessioni s left join auth.users u on u.id = s.user_id
      where s.nome ilike t or s.codice ilike t or u.email ilike t order by s.creato_il desc limit 30) q;
  end if;
  return r;
end $$;

-- eventi tecnici nella finestra di tempo della sessione (o delle sessioni dell'utente): i log non portano l'id dell'account
create or replace function public.ciak_admin_dettaglio(p_id text) returns jsonb
language plpgsql security definer set search_path = public, auth as $$
declare k text := split_part(p_id, ':', 1); v text := substr(p_id, 3); da timestamptz; a timestamptz; ev jsonb; br text; ver text;
begin
  perform public.ciak_admin_guard('dettaglio', jsonb_build_object('id', p_id));
  if k = 's' then
    select creato_il, coalesce(conclusa_il, creato_il + interval '3 hours') into da, a from public.ciak_sessioni where id = v::uuid;
  elsif k = 'u' then
    select min(creato_il), max(coalesce(conclusa_il, creato_il + interval '3 hours')) into da, a from public.ciak_sessioni where user_id = v::uuid;
  end if;
  if da is null then return jsonb_build_object('browser','','versione_app','','stato_collegamenti','Nessuna sessione registrata','stato_trasferimenti','','eventi','[]'::jsonb); end if;
  select coalesce(jsonb_agg(e order by ord desc), '[]'::jsonb) into ev from (
    select ts ord, jsonb_build_object('quando', to_char(ts at time zone 'Europe/Rome','DD/MM HH24:MI:SS'), 'ruolo', role,
      'livello', case lv when 'error' then 'errore' when 'warn' then 'avviso' else 'info' end, 'messaggio', left(msg, 200)) e
    from public.gdc_dev_logs where ts between da and a and (lv in ('error','warn') or msg ~ 'sessione creata|fine sessione|nuova camera|trasferimento|registrazione') order by ts desc limit 150) q;
  select substring(msg from '"ua":"([^"]{0,120})') into br from public.gdc_dev_logs where ts between da and a and msg like 'avvio camera%' order by ts desc limit 1;
  select l.ver into ver from public.gdc_dev_logs l where l.ts between da and a order by l.ts desc limit 1;
  return jsonb_build_object('browser', coalesce(br,''), 'versione_app', coalesce(ver,''),
    'stato_collegamenti', (select count(*) || ' avvisi/errori di collegamento' from public.gdc_dev_logs where ts between da and a and lv in ('warn','error') and msg ~* 'collegamento|ICE|offline'),
    'stato_trasferimenti', (select count(*) || ' eventi di trasferimento' from public.gdc_dev_logs where ts between da and a and msg ~* 'trasferimento'),
    'eventi', ev);
end $$;

create or replace function public.ciak_admin_codici() returns jsonb
language plpgsql security definer set search_path = public as $$
begin
  perform public.ciak_admin_guard('codici');
  return coalesce((select jsonb_agg(jsonb_build_object('id', id, 'per', per, 'ore', ore || ' h', 'scadenza', coalesce(to_char(scade_il at time zone 'Europe/Rome','DD/MM/YYYY'),'—'),
    'usi', usi, 'usi_max', usi_max, 'permessi', permessi,
    'stato', case when stato = 'revocato' then 'revocato' when scade_il is not null and scade_il < now() then 'scaduto' when usi >= usi_max then 'esaurito' else 'attivo' end) order by creato_il desc) from public.ciak_codici), '[]'::jsonb);
end $$;

create or replace function public.ciak_admin_crea_codice(p_per text, p_ore int, p_scade date, p_usi_max int, p_permessi jsonb) returns text
language plpgsql security definer set search_path = public as $$
declare c text; i int := 0;
begin
  perform public.ciak_admin_guard('crea_codice', jsonb_build_object('per', p_per));
  loop
    c := 'CIAK-' || upper(substr(md5(random()::text || clock_timestamp()::text), 1, 4)) || '-' || upper(substr(md5(random()::text || clock_timestamp()::text), 1, 4));
    exit when not exists (select 1 from public.ciak_codici where codice = c); i := i + 1; exit when i > 10;
  end loop;
  insert into public.ciak_codici(codice, per, ore, scade_il, usi_max, permessi, creato_da)
    values (c, left(coalesce(p_per,''), 80), greatest(0, coalesce(p_ore,0)), p_scade::timestamptz + interval '23 hours 59 minutes', greatest(1, coalesce(p_usi_max,1)), coalesce(p_permessi,'{}'::jsonb), auth.uid());
  return c;
end $$;

create or replace function public.ciak_admin_revoca_codice(p_id uuid) returns void
language plpgsql security definer set search_path = public as $$
begin
  perform public.ciak_admin_guard('revoca_codice', jsonb_build_object('id', p_id));
  update public.ciak_codici set stato = 'revocato' where id = p_id;
end $$;

revoke all on function public.ciak_is_admin(), public.ciak_admin_guard(text, jsonb), public.ciak_minuti(jsonb),
  public.ciak_admin_riepilogo(), public.ciak_admin_cerca(text, text), public.ciak_admin_dettaglio(text), public.ciak_admin_codici(),
  public.ciak_admin_crea_codice(text, int, date, int, jsonb), public.ciak_admin_revoca_codice(uuid) from public, anon;
grant execute on function public.ciak_is_admin(), public.ciak_admin_riepilogo(), public.ciak_admin_cerca(text, text), public.ciak_admin_dettaglio(text),
  public.ciak_admin_codici(), public.ciak_admin_crea_codice(text, int, date, int, jsonb), public.ciak_admin_revoca_codice(uuid) to authenticated;

-- il titolare (per ora l'account di prova "Account 2"; da sostituire con l'account vero con: insert into ciak_admin ...)
insert into public.ciak_admin(user_id) select id from auth.users where email = 'gdciateam.ciak2@gmail.com' on conflict do nothing;
