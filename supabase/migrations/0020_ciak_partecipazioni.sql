-- 0020: storico delle sessioni fatte come camera, legato all'account (ogni utente vede solo le sue righe).
-- Non si salva il canale della sessione: la chiave è un identificativo casuale scelto dal dispositivo.
create table if not exists public.ciak_partecipazioni (
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  chiave uuid not null,
  nome text not null default '' check (length(nome) <= 80),
  camera text not null default '' check (length(camera) <= 40),
  clip integer not null default 0 check (clip between 0 and 100000),
  creato_il timestamptz not null default now(),
  primary key (user_id, chiave)
);
alter table public.ciak_partecipazioni enable row level security;
revoke all on public.ciak_partecipazioni from anon, authenticated;
grant select, insert, update, delete on public.ciak_partecipazioni to authenticated;
create policy ciak_partecipazioni_proprie on public.ciak_partecipazioni for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

create or replace function public.ciak_elimina_mio_account()
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  uid uuid := auth.uid();
  vecchia_app boolean;
begin
  if uid is null then raise exception 'non autenticato'; end if;
  if exists (select 1 from public.ciak_admin where user_id = uid) then
    return jsonb_build_object('esito', 'admin');
  end if;

  delete from public.ciak_riscatti where user_id = uid;
  delete from public.ciak_codice_tentativi where user_id = uid;
  delete from public.ciak_preset where user_id = uid;
  delete from public.ciak_sessioni where user_id = uid;
  delete from public.ciak_partecipazioni where user_id = uid;
  delete from public.ciak_profili where user_id = uid;
  update public.ciak_codici set creato_da = null where creato_da = uid;

  vecchia_app := exists (select 1 from public.thumb_clients where owner_user_id = uid)
              or exists (select 1 from storage.objects where owner = uid or owner_id = uid::text);

  insert into public.ciak_audit(admin_id, azione, dettaglio)
    values (null, 'account_eliminato', jsonb_build_object('accesso', case when vecchia_app then 'mantenuto' else 'eliminato' end));

  if vecchia_app then
    return jsonb_build_object('esito', 'ok', 'accesso', 'mantenuto');
  end if;
  delete from auth.users where id = uid;
  return jsonb_build_object('esito', 'ok', 'accesso', 'eliminato');
end $$;

revoke all on function public.ciak_elimina_mio_account() from public, anon;
grant execute on function public.ciak_elimina_mio_account() to authenticated;
