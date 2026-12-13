-- Ciak Stuff: profili, preset, sessioni. Tutte le tabelle e funzioni hanno prefisso ciak_
-- (il progetto è condiviso con un'altra app: non toccare altro). Nessun trigger su auth.users:
-- il profilo si crea dall'app al primo accesso con ciak_crea_profilo().

create table if not exists public.ciak_profili (
  user_id uuid primary key references auth.users(id) on delete cascade,
  nome text not null default '' check (char_length(nome) <= 60),
  lingua text not null default 'it' check (lingua in ('it','en')),
  tema text not null default 'auto' check (tema in ('auto','light','dark')),
  piano text not null default 'gratis' check (piano in ('gratis','pro')),   -- "pro" = Pro / Pass. "Nessun account" = nessuna riga.
  creato_il timestamptz not null default now()
);

create table if not exists public.ciak_preset (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  nome text not null check (char_length(nome) between 1 and 60),
  info text not null default '' check (char_length(info) <= 300),
  valori jsonb not null default '{}'::jsonb,   -- blocco unico: main,res,cmd,conf,stat,pc,del,view,rec,loc,cam,col
  creato_il timestamptz not null default now(),
  aggiornato_il timestamptz not null default now()
);
create index if not exists ciak_preset_user on public.ciak_preset(user_id);

create table if not exists public.ciak_sessioni (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  nome text not null default '' check (char_length(nome) <= 60),
  codice text not null default '',
  stato text not null default 'attiva' check (stato in ('attiva','conclusa')),
  creato_il timestamptz not null default now(),
  conclusa_il timestamptz
);
create index if not exists ciak_sessioni_user on public.ciak_sessioni(user_id, creato_il desc);

alter table public.ciak_profili enable row level security;
alter table public.ciak_preset enable row level security;
alter table public.ciak_sessioni enable row level security;

-- ognuno vede e modifica solo le proprie righe
create policy ciak_profili_sel on public.ciak_profili for select to authenticated using (user_id = (select auth.uid()));
create policy ciak_profili_upd on public.ciak_profili for update to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy ciak_preset_all on public.ciak_preset for all to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy ciak_sessioni_all on public.ciak_sessioni for all to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- l'utente può cambiare solo nome/lingua/tema: il piano lo cambia solo l'amministratore (SQL)
revoke all on public.ciak_profili from anon, authenticated;
grant select on public.ciak_profili to authenticated;
grant update (nome, lingua, tema) on public.ciak_profili to authenticated;
revoke all on public.ciak_preset, public.ciak_sessioni from anon;
grant select, insert, update, delete on public.ciak_preset, public.ciak_sessioni to authenticated;

-- crea il profilo (piano gratis) per l'utente collegato; se esiste lo restituisce
create or replace function public.ciak_crea_profilo(p_nome text default '')
returns public.ciak_profili language plpgsql security definer set search_path = public as $$
declare r public.ciak_profili;
begin
  if auth.uid() is null then raise exception 'non autenticato'; end if;
  insert into public.ciak_profili(user_id, nome) values (auth.uid(), left(coalesce(p_nome,''),60))
    on conflict (user_id) do nothing;
  select * into r from public.ciak_profili where user_id = auth.uid();
  return r;
end $$;
revoke all on function public.ciak_crea_profilo(text) from public, anon;
grant execute on function public.ciak_crea_profilo(text) to authenticated;

-- limiti per piano (letti dall'app al posto di Plan.max fisso)
create or replace function public.ciak_diritti()
returns jsonb language sql stable security definer set search_path = public as $$
  select case coalesce((select piano from public.ciak_profili where user_id = auth.uid()), 'nessuno')
    when 'pro' then '{"piano":"pro","camere_max":16,"res_max":"4K","colori":true}'::jsonb
    when 'gratis' then '{"piano":"gratis","camere_max":4,"res_max":"1080p","colori":false}'::jsonb
    else '{"piano":"nessuno","camere_max":2,"res_max":"720p","colori":false}'::jsonb end;
$$;
revoke all on function public.ciak_diritti() from public, anon;
grant execute on function public.ciak_diritti() to authenticated;
