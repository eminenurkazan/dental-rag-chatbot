-- İlk kurulumda bir kez çalışır (boş veritabanında).

-- Vektör araması için pgvector eklentisi.
CREATE EXTENSION IF NOT EXISTS vector;

-- Sohbet geçmişi tablosu. n8n'in Postgres Chat Memory düğümü bu tabloyu yoksa kendisi oluşturur;
-- burada önceden, kayıt zamanı (created_at) sütunuyla oluşturuyoruz ki saklama süresi uygulanabilsin.
-- Mevcut kurulumlar için: db/migrations/001_sohbet_gecmisi_tarih.sql
CREATE TABLE IF NOT EXISTS n8n_chat_histories (
  id         SERIAL PRIMARY KEY,
  session_id VARCHAR(255) NOT NULL,
  message    JSONB NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS n8n_chat_histories_session_idx ON n8n_chat_histories (session_id);
CREATE INDEX IF NOT EXISTS n8n_chat_histories_created_idx ON n8n_chat_histories (created_at);
