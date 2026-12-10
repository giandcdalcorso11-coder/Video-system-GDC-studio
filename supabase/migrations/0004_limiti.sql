-- Limiti contro gli abusi (zero costi): chiamate al relay e dimensione del registro tecnico.
create table if not exists public.turn_calls (id bigserial primary key, at timestamptz not null default now(), who text not null);
create index if not exists turn_calls_who_at on public.turn_calls(who, at);
alter table public.turn_calls enable row level security;   -- nessuna policy: solo la funzione (service role) la usa
create or replace function public.purge_turn_calls() returns int language sql security definer set search_path = public as
$$ with d as (delete from public.turn_calls where at < now() - interval '2 days' returning 1) select count(*)::int from d $$;
-- select cron.schedule('purge-turn-calls', '23 3 * * *', $$select public.purge_turn_calls()$$);

-- Registro tecnico: riga troppo lunga tagliata, e al massimo 5000 righe all'ora per sessione.
create or replace function public.session_logs_limit() returns trigger language plpgsql as $$
begin
  new.msg := left(coalesce(new.msg, ''), 2000);
  new.session_code := left(coalesce(new.session_code, ''), 16);
  if new.data is not null and octet_length(new.data::text) > 4000 then new.data := jsonb_build_object('troncato', true); end if;
  if (select count(*) from public.session_logs where session_code = new.session_code and ts > now() - interval '1 hour') >= 5000 then return null; end if;
  return new;
end $$;
drop trigger if exists session_logs_limit on public.session_logs;
create trigger session_logs_limit before insert on public.session_logs for each row execute function public.session_logs_limit();
