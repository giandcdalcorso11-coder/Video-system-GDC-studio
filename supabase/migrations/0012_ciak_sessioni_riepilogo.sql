-- Riepilogo della sessione alla chiusura: {camere, durata, clip, segni, sospese, sospeseMb}
alter table public.ciak_sessioni add column if not exists riepilogo jsonb;
