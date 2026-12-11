-- Interruttori di emergenza: una sola riga leggibile da tutti (chiave pubblica), modificabile solo dai titolari.
create table if not exists public.owners (user_id uuid primary key references auth.users(id) on delete cascade, created_at timestamptz default now());
alter table public.owners enable row level security;
create policy "owner legge se stesso" on public.owners for select using (user_id = auth.uid());

create or replace function public.is_owner() returns boolean language sql stable security definer set search_path = public as
$$ select exists (select 1 from public.owners where user_id = auth.uid()) $$;

create table if not exists public.app_control (
  id int primary key default 1 check (id = 1),
  stop_all boolean not null default false,
  block_new_sessions boolean not null default false,
  block_new_cameras boolean not null default false,
  relay_off boolean not null default false,
  cloud_off boolean not null default false,
  notice text not null default '',
  reload_after timestamptz,
  updated_at timestamptz not null default now(),
  updated_by uuid
);
insert into public.app_control (id) values (1) on conflict do nothing;
alter table public.app_control enable row level security;
create policy "tutti leggono gli interruttori" on public.app_control for select using (true);
create policy "solo i titolari li cambiano" on public.app_control for update using (public.is_owner()) with check (public.is_owner());

-- Registro di ogni cambio (chi, quando, cosa)
create table if not exists public.control_log (id bigserial primary key, at timestamptz default now(), by uuid, before jsonb, after jsonb);
alter table public.control_log enable row level security;
create policy "i titolari leggono il registro" on public.control_log for select using (public.is_owner());
create or replace function public.control_audit() returns trigger language plpgsql security definer set search_path = public as
$$ begin insert into public.control_log(by, before, after) values (auth.uid(), to_jsonb(old), to_jsonb(new)); new.updated_at = now(); new.updated_by = auth.uid(); return new; end $$;
drop trigger if exists app_control_audit on public.app_control;
create trigger app_control_audit before update on public.app_control for each row execute function public.control_audit();
