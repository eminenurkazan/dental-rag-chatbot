# Ağız ve Diş Sağlığı Chatbotu

Ağız ve diş sağlığı sorularını Türkçe yanıtlayan, yanıtlarını güvenilir kaynaklara dayandıran (RAG) bir chatbot.
n8n (self-hosted, Docker) + PostgreSQL/pgvector + Gemini API.

> Staj projesi: AI Agent Uygulaması Chatbot Projesi (PRJIC20250202), 8 hafta, Aralık 2026 – Ocak 2027.
> Bu chatbot bilgilendirme amaçlıdır; tanı koymaz, tedavi önermez.

## Özellikler (hedef)

- Türkçe soru-cevap, konuşma geçmişi (Postgres)
- Yalnızca ağız ve diş sağlığı; konu dışı sorular kibarca reddedilir
- Tedavi/ilaç/doz sorularında diş hekimine yönlendirme; acil durumlarda 112
- Kişisel sağlık verisi içeren sorularda KVKK aydınlatma metni bağlantısı
- Yanıtın altında kullanılan kaynak

## Kurulum

> H8'de tamamlanacak. Taslak:

1. Docker Desktop kurulu olmalı.
2. `.env.example` dosyasını `.env` olarak kopyala ve değerleri doldur.
3. `docker compose up -d`
4. Tarayıcıda http://localhost:5678 → n8n hesabı oluştur.
5. Akışları içe aktar (`workflows/`), credential'ları tanımla.

## Proje yapısı

| Yol | İçerik |
|---|---|
| `docker-compose.yml` | n8n + PostgreSQL (pgvector) |
| `db/init.sql` | pgvector eklentisi |
| `data/` | RAG belgeleri (lisansı uygun olanlar) |
| `docs/` | Proje tanımı, gereksinimler, başlangıç belgesi, denemeler |
| `scripts/` | Yardımcı betikler (ör. Gemini denemesi) |
| `workflows/` | n8n akışlarının JSON dışa aktarımı (H2'den itibaren) |

## Mimari

> Başlangıç belgesindeki şema buraya taşınacak.

## Test sonuçları

> H7'de doldurulacak.

## Gizlilik ve sınırlamalar

- API anahtarları yalnızca `.env` dosyasında tutulur; repoya girmez.
- Gemini ücretsiz katmanı kullanıldığı için gerçek hasta verisi kullanılmaz.
- Sohbet geçmişi Postgres'te tutulur; son mesajı 30 günden eski oturumlar her gece `sohbet-gecmisi-temizligi` akışıyla silinir (her saat başı kontrol).
- Ayrıntılar H8'de.

## Haftalık notlar: neyi neden böyle yaptım

### Hafta 1 (10 Aralık)

<!-- Emine: 3 cümle. Ne karar verdim, neden? -->

### Hafta 2 (17–18 Aralık)

- Model sıcaklığını varsayılanda bıraktım; duman testinde yanıtlar tutarsız çıkarsa düşüreceğim.
