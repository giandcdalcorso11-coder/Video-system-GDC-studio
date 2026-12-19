-- Registro tecnico (gdc_dev_logs): limiti contro gli abusi. Applicata su "GDC project 2" (nome in cronologia: gdc_dev_logs_limiti).
-- 1) l'anonimo e l'utente possono scrivere solo i campi che l'app manda (non `ts`; `id` è già GENERATED ALWAYS)
-- 2) la data la mette sempre il server; i messaggi si tagliano a 1.500 caratteri (taglio, mai rifiuto: un messaggio lungo non blocca il gruppo di 100 log)
-- 3) tetti: 20.000 righe per sessione (senza numero di riga non si scrive), ultime 60.000 righe in totale, e 7 giorni
revoke insert on public.gdc_dev_logs from anon, authenticated;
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
