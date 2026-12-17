-- Sohbet geçmişi tablosuna kayıt zamanı ekler (saklama süresi / silme kuralı için).
-- n8n bu sütunu bilmez; INSERT ederken boş bırakır, varsayılan değer (now()) doldurur.
-- Mevcut bir kurulumda bir kez çalıştırılır:
--   docker compose exec -T postgres psql -U n8n -d n8n -f - < db/migrations/001_sohbet_gecmisi_tarih.sql
ALTER TABLE n8n_chat_histories
  ADD COLUMN IF NOT EXISTS created_at timestamptz NOT NULL DEFAULT now();
CREATE INDEX IF NOT EXISTS n8n_chat_histories_session_idx ON n8n_chat_histories (session_id);
CREATE INDEX IF NOT EXISTS n8n_chat_histories_created_idx ON n8n_chat_histories (created_at);
