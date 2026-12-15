-- Il pass a ore si riscatta col codice (utilizzabile fino alla scadenza del codice) e parte solo quando l'utente lo attiva.
-- Applicata via MCP (vedi funzioni ciak_usa_codice, ciak_attiva_pass, ciak_pass_attivo nel database).
alter table public.ciak_riscatti add column if not exists ore int not null default 0, add column if not exists utilizzabile_fino timestamptz, add column if not exists attivato_il timestamptz;
-- ciak_usa_codice: registra il riscatto con attivato_il nullo se ore > 0; ciak_attiva_pass(): imposta attivato_il e fino = now() + ore (uno alla volta);
-- ciak_pass_attivo(): {stato: attivo | da-attivare, ore, fino | utilizzabile_fino, permessi} oppure null.
