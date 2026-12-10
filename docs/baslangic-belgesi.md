# Başlangıç Belgesi: Ağız ve Diş Sağlığı Chatbotu

**Proje:** AI Agent Uygulaması Chatbot Projesi (PRJIC20250202)
**Hazırlayan:** Emine Nur Kazan · **Tarih:** 10 Aralık 2026
**Amaç:** Proje başlangıç kriteri (G13): iş akışı aracı ve yöntem kararını bildirmek.

<!--
NASIL YAZILIR: Her bölümün altındaki sorulara KENDİ cümlelerinle cevap ver, sonra soruları sil.
Kısa yaz; mentor 5 dakikada okuyabilmeli. Toplam 1–2 sayfa yeter.
Yardımcı dosyalar: docs/gereksinimler.md, docs/gemini-deneme.md
-->

## 1. Özet

<!-- 3 cümle: Ne yapıyorum? Hangi araçla, hangi modelle, hangi yöntemle? Sonunda ne teslim edilecek? -->

## 2. İş akışı aracı: n8n mi, Langflow mu?

<!--
Tabloyu doldur (✓ / ✗ / kısa not). Sonra tablonun altına "n8n'i seçtim çünkü..." diye 2–3 cümle yaz.
İpucu: Önceki ai-mühendis-chatbot projesinde ne kullandın, ne öğrendin? Bu bir gerekçe olabilir.
-->

| Ölçüt | n8n | Langflow |
|---|---|---|
| Docker ile self-hosted kurulum | | |
| Hazır sohbet arayüzü (Chat Trigger / Playground) | | |
| Konuşma geçmişini veritabanında saklama | | |
| Gemini desteği (sohbet + embedding) | | |
| Vektör deposu (pgvector) desteği | | |
| Akışı dışa aktarıp repoya (GitHub) koyma | | |
| 8 GB RAM'li bilgisayarımda çalışır mı | | |
| Benim önceki deneyimim | | |

## 3. LLM: bulut mu, yerel mi?

<!--
- Bilgisayarım: 8 GB RAM, harici ekran kartı yok. Yerel model (Llama vb.) neden pratik değil?
- Neden Gemini? (ücretsiz katman, Türkçe kalitesi: docs/gemini-deneme.md'deki sonuçlardan 1–2 tanesini yaz)
- Hangi model: gemini-3.5-flash-lite. Neden büyük model değil? (503 hataları, hız)
-->

## 4. Yöntem: RAG (ve neden "eğitim" değil)

<!--
- Belgede "LLM model eğitim metodu (RAG vb.)" yazıyor. RAG'de model eğitilmez. Kendi cümlenle: RAG nedir, fine-tuning'den farkı ne?
- Neden fine-tuning değil? (veri miktarı, maliyet, güncelleme kolaylığı)
- Florür sorusundaki karışıklık (gemini-deneme.md) RAG'i neden gerekli kılıyor?
- Veri kaynakları: hangi kurumlar? (Sağlık Bakanlığı, TDB, fakülteler) Lisansı belirsiz metin repoya girmez.
-->

## 5. Mimari

<!--
Akışı oklarla yaz (şema daha sonra çizilebilir). Şu parçaları sıraya koy:
kullanıcı, Chat Trigger, AI Agent, Gemini sohbet modeli, Postgres Chat Memory,
vektör deposu (PGVector), sistem talimatı, KVKK bağlantısı, yükleme akışı (belge → parça → embedding → depo).
Hepsi Docker Compose ile: n8n + PostgreSQL (pgvector).
-->

```
Kullanıcı → ...
```

## 6. Gereksinimlerin karşılanması

<!-- Her zorunlu gereksinim (G1–G15) için tek satır: "nasıl karşılanacak". Tablo olabilir. -->

## 7. Gizlilik ve sınırlamalar

<!--
- Gemini ücretsiz katmanında gönderilen veriler Google tarafından ürün geliştirmede kullanılabilir. Sonuç: gerçek hasta verisi kullanılmayacak, testler uydurma sorularla.
- Kota/hız sınırı: dakikada/günde kaç istek? (AI Studio'dan baktığın değer)
- API anahtarı .env'de, repoya girmez.
- Sohbet geçmişi ne kadar tutulacak?
-->

## 8. Zaman planı

<!-- 8 haftayı 1 satırda birer hafta olarak yaz (proje-plani.html'den). Final haftası ve yılbaşı notu. -->

## 9. Onay istenen / sorulan konular

<!-- docs/gereksinimler.md sonundaki "Belirsiz noktalar"dan seç. Kesin teslim tarihi ve GitHub ile teslim sorusu mutlaka burada. -->
