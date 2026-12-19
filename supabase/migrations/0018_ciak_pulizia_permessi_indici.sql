-- Pulizia dei permessi e rifiniture (applicata su "GDC project 2", nome in cronologia: ciak_pulizia_permessi_indici). Non tocca nulla del thumbnail.
revoke truncate, trigger, references on public.ciak_preset from authenticated;
revoke truncate, trigger, references on public.ciak_sessioni from authenticated;
revoke execute on function public.ciak_admin_guard(text, jsonb) from public, anon, authenticated;
drop policy if exists ciak_riscatti_mio on public.ciak_riscatti;
create policy ciak_riscatti_mio on public.ciak_riscatti for select to authenticated using (user_id = (select auth.uid()));
create index if not exists ciak_riscatti_codice_id_idx on public.ciak_riscatti (codice_id);
create index if not exists ciak_codice_tentativi_user_quando_idx on public.ciak_codice_tentativi (user_id, quando);
alter table public.ciak_tentativi add column if not exists id bigint generated always as identity primary key;
alter table public.ciak_codice_tentativi add column if not exists id bigint generated always as identity primary key;
