-- Personalizzazione a 3 colori (funzione Pro): {principale, secondario, terziario} in #RRGGBB; null = predefiniti.
-- Applicata sul progetto GDC project 2 (migrazione "ciak_profili_colori").
alter table public.ciak_profili add column if not exists colori jsonb;
grant update (colori) on public.ciak_profili to authenticated;
