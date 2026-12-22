-- 0019: cancellazione dell'account dall'app (solo l'utente che chiama).
-- Cancella i dati ciak_ dell'utente. L'accesso (auth.users) è condiviso con la vecchia app Thumbnail
-- Generator: viene cancellato solo se l'utente non ha nulla là (thumb_clients, oggetti nello storage).
-- Il titolare/admin non può cancellarsi da qui. Non tocca thumb_*, bucket, funzioni della vecchia app (D1).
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
