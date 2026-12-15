-- Riscatto dei codici invito: ogni account può usare un codice una sola volta; i permessi valgono per `ore` ore (0 = senza scadenza propria).
create table if not exists public.ciak_riscatti (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null,
  codice_id uuid not null references public.ciak_codici(id) on delete cascade,
  permessi jsonb not null default '{}'::jsonb,
  fino timestamptz,
  creato_il timestamptz not null default now(),
  unique (user_id, codice_id)
);
alter table public.ciak_riscatti enable row level security;
create policy ciak_riscatti_mio on public.ciak_riscatti for select to authenticated using (user_id = auth.uid());
revoke all on public.ciak_riscatti from anon, authenticated; grant select on public.ciak_riscatti to authenticated;
create table if not exists public.ciak_codice_tentativi (user_id uuid not null, quando timestamptz not null default now(), esito text not null);
alter table public.ciak_codice_tentativi enable row level security;
revoke all on public.ciak_codice_tentativi from anon, authenticated;

create or replace function public.ciak_usa_codice(p_codice text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare u uuid := auth.uid(); c public.ciak_codici; k text := upper(btrim(coalesce(p_codice,''))); f timestamptz;
begin
  if u is null then return jsonb_build_object('esito','accesso'); end if;
  if (select count(*) from public.ciak_codice_tentativi where user_id = u and quando > now() - interval '1 minute' and esito = 'no') >= 8 then
    return jsonb_build_object('esito','troppi-tentativi');
  end if;
  delete from public.ciak_codice_tentativi where quando < now() - interval '1 day';
  select * into c from public.ciak_codici where codice = k;
  if not found or c.stato = 'revocato' then insert into public.ciak_codice_tentativi(user_id, esito) values (u,'no'); return jsonb_build_object('esito','non-valido'); end if;
  if exists (select 1 from public.ciak_riscatti where user_id = u and codice_id = c.id) then return jsonb_build_object('esito','gia-usato'); end if;
  if c.scade_il is not null and c.scade_il < now() then return jsonb_build_object('esito','scaduto'); end if;
  if c.usi >= c.usi_max then return jsonb_build_object('esito','gia-usato'); end if;
  f := case when c.ore > 0 then now() + make_interval(hours => c.ore) else null end;
  insert into public.ciak_riscatti(user_id, codice_id, permessi, fino) values (u, c.id, c.permessi, f);
  update public.ciak_codici set usi = usi + 1 where id = c.id;
  insert into public.ciak_codice_tentativi(user_id, esito) values (u,'si');
  return jsonb_build_object('esito','valido','fino',f,'permessi',c.permessi);
end $$;

-- il pass attivo dell'utente (il più lungo tra quelli non scaduti)
create or replace function public.ciak_pass_attivo() returns jsonb
language sql stable security definer set search_path = public as $$
  select coalesce((select jsonb_build_object('fino', fino, 'permessi', permessi) from public.ciak_riscatti
    where user_id = auth.uid() and (fino is null or fino > now()) order by fino desc nulls first limit 1), 'null'::jsonb)
$$;
revoke all on function public.ciak_usa_codice(text), public.ciak_pass_attivo() from public, anon;
grant execute on function public.ciak_usa_codice(text), public.ciak_pass_attivo() to authenticated;
