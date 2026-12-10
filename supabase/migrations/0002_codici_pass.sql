-- Codici invito e pass a ore (il pass parte dal primo uso). Il codice si salva solo come hash.
create extension if not exists pgcrypto;
create table if not exists public.access_codes (
  id uuid primary key default gen_random_uuid(),
  code_hash text not null unique,
  label text not null default '',            -- "per chi"
  duration_hours int not null check (duration_hours between 1 and 720),
  redeem_by timestamptz not null,            -- scadenza entro cui va riscattato
  max_uses int not null default 1 check (max_uses >= 1),
  uses int not null default 0,
  revoked boolean not null default false,
  perms jsonb not null default '{}'::jsonb,  -- regia, camere, qualità alta, slow-mo/time-lapse, trasferimento, copia online, profili e preset
  created_by uuid, created_at timestamptz not null default now()
);
create table if not exists public.passes (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  code_id uuid not null references public.access_codes(id),
  starts_at timestamptz not null default now(), ends_at timestamptz not null,
  perms jsonb not null default '{}'::jsonb
);
create table if not exists public.redeem_attempts (id bigserial primary key, at timestamptz default now(), user_id uuid, ok boolean);
alter table public.access_codes enable row level security; alter table public.passes enable row level security; alter table public.redeem_attempts enable row level security;
create policy "titolari: codici" on public.access_codes for all using (public.is_owner()) with check (public.is_owner());
create policy "titolari: pass" on public.passes for select using (public.is_owner());
create policy "ognuno vede i propri pass" on public.passes for select using (user_id = auth.uid());
create policy "titolari: tentativi" on public.redeem_attempts for select using (public.is_owner());

-- Riscatto: unica strada per ottenere un pass. Limite: 5 tentativi sbagliati in 10 minuti per utente.
create or replace function public.redeem_code(p_code text) returns jsonb language plpgsql security definer set search_path = public as $$
declare c public.access_codes; v_end timestamptz; fails int;
begin
  if auth.uid() is null then return jsonb_build_object('ok', false, 'why', 'login'); end if;
  select count(*) into fails from public.redeem_attempts where user_id = auth.uid() and not ok and at > now() - interval '10 minutes';
  if fails >= 5 then return jsonb_build_object('ok', false, 'why', 'troppi_tentativi'); end if;
  select * into c from public.access_codes where code_hash = encode(digest(upper(replace(trim(p_code), '-', '')), 'sha256'), 'hex') for update;
  if not found or c.revoked or c.redeem_by < now() or c.uses >= c.max_uses then
    insert into public.redeem_attempts(user_id, ok) values (auth.uid(), false); return jsonb_build_object('ok', false, 'why', 'non_valido'); end if;
  v_end := now() + make_interval(hours => c.duration_hours);
  update public.access_codes set uses = uses + 1 where id = c.id;
  insert into public.passes(user_id, code_id, ends_at, perms) values (auth.uid(), c.id, v_end, c.perms);
  insert into public.redeem_attempts(user_id, ok) values (auth.uid(), true);
  return jsonb_build_object('ok', true, 'ends_at', v_end, 'perms', c.perms);
end $$;
revoke all on function public.redeem_code(text) from public; grant execute on function public.redeem_code(text) to authenticated;
-- Nota: i codici si creano da una funzione riservata ai titolari (hash = sha256 del codice senza trattini, maiuscolo); la funzione di creazione va scritta insieme alla Dashboard.
