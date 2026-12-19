-- Registro tecnico (gdc_dev_logs): definizione completa nello stato attuale, per il PROGETTO PULITO.
-- NON riapplicare su "GDC project 2": lì esiste già (create nel 2026-11 con le migrazioni gdc_dev_logs, _numero_riga, _dedupe_grant_colonne,
-- _dedupe_trigger e poi 0017_gdc_dev_logs_limiti). Da applicare per prima nel progetto dedicato, prima di 0010–0018.
create table if not exists public.gdc_dev_logs (
  id bigint generated always as identity primary key,
  ts timestamptz not null default now(),
  sess text not null check (char_length(sess) <= 40),
  role text not null check (role = any (array['camera','dashboard','test'])),
  dev text not null check (char_length(dev) <= 60),
  ver text check (char_length(ver) <= 40),
  t_ms bigint,
  lv text check (char_length(lv) <= 10),
  msg text not null check (char_length(msg) <= 4000),
  n integer
);
-- Colonne e vincoli allineati allo stato reale del progetto attuale (verificato il 2026-12-19: ver, t_ms, lv, n ammettono null).
create index if not exists gdc_dev_logs_ts_idx on public.gdc_dev_logs (ts desc);
create index if not exists gdc_dev_logs_sess_idx on public.gdc_dev_logs (sess, id);
create unique index if not exists gdc_dev_logs_sess_n_uq on public.gdc_dev_logs (sess, n);

alter table public.gdc_dev_logs enable row level security;
drop policy if exists gdc_dev_logs_insert on public.gdc_dev_logs;
create policy gdc_dev_logs_insert on public.gdc_dev_logs for insert to anon, authenticated with check (true);
revoke all on public.gdc_dev_logs from anon, authenticated;
grant insert (sess, n, role, dev, ver, t_ms, lv, msg) on public.gdc_dev_logs to anon, authenticated;

create or replace function public.gdc_dev_logs_dedupe() returns trigger language plpgsql security definer set search_path = public as $b$
begin
  if new.n is null or new.n < 0 or new.n > 20000 then return null; end if;
  if exists (select 1 from public.gdc_dev_logs where sess = new.sess and n = new.n) then return null; end if;
  new.ts := now(); new.msg := left(new.msg, 1500);
  return new;
end $b$;

create or replace function public.gdc_dev_logs_cleanup() returns trigger language plpgsql security definer set search_path = public as $b$
declare soglia bigint;
begin
  if random() < 0.02 then
    delete from public.gdc_dev_logs where ts < now() - interval '7 days';
    select id into soglia from public.gdc_dev_logs order by id desc offset 60000 limit 1;
    if soglia is not null then delete from public.gdc_dev_logs where id <= soglia; end if;
  end if;
  return null;
end $b$;

drop trigger if exists gdc_dev_logs_dedupe_trg on public.gdc_dev_logs;
create trigger gdc_dev_logs_dedupe_trg before insert on public.gdc_dev_logs for each row execute function public.gdc_dev_logs_dedupe();
drop trigger if exists gdc_dev_logs_cleanup_trg on public.gdc_dev_logs;
create trigger gdc_dev_logs_cleanup_trg after insert on public.gdc_dev_logs for each statement execute function public.gdc_dev_logs_cleanup();
