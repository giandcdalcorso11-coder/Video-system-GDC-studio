-- Registro tecnico per assistenza, per tutti (anche senza account): solo dati tecnici, mai video, foto o file.
-- Proposta: il codice sessione (8 caratteri) è l'identificativo da dare all'assistenza.
create table if not exists public.session_logs (
  id bigserial primary key, ts timestamptz not null default now(),
  session_code text not null,            -- es. 7F3K92QD
  user_id uuid,                          -- se l'utente ha un account
  role text, ver text, device text, level text, msg text, data jsonb
);
create index if not exists session_logs_code on public.session_logs(session_code, ts);
alter table public.session_logs enable row level security;
create policy "chiunque può scrivere (sola scrittura)" on public.session_logs for insert with check (true);
create policy "solo i titolari leggono" on public.session_logs for select using (public.is_owner());
-- Pulizia: da pianificare con pg_cron quando si fissa la conservazione (proposta 30 giorni)
create or replace function public.purge_session_logs(p_days int default 30) returns int language sql security definer set search_path = public as
$$ with d as (delete from public.session_logs where ts < now() - make_interval(days => p_days) returning 1) select count(*)::int from d $$;
-- select cron.schedule('purge-session-logs', '17 3 * * *', $$select public.purge_session_logs(30)$$);
