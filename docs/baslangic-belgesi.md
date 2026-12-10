# Başlangıç Belgesi: Ağız ve Diş Sağlığı Chatbotu


## 1. Özet

Uygulama, ağız ve diş sağlığı hakkında sorulan Türkçe sorulara güvenilir kaynaklara dayanarak ve kaynağını göstererek cevap vermeyi amaçlar. Sistem, self-hosted n8n (Docker) üzerinde kurulan bir AI Agent iş akışından, Gemini API'den (gemini-3.5-flash-lite) ve RAG yönteminden oluşacaktır; konuşma geçmişi ve belge vektörleri PostgreSQL'de (pgvector) tutulacaktır. Chatbot konu dışı soruları yanıtlamayacak, tedavi önermeyip diş hekimine yönlendirecek ve kişisel sağlık verisi içeren sorularda KVKK bağlantısı gösterecektir. Proje sonunda akışlar, kurulum ve test sonuçları dokümante edilerek repo üzerinden teslim edilecektir.

## 2. İş akışı aracı: n8n mi, Langflow mu?

| Ölçüt | n8n | Langflow |
|---|---|---|
| Docker ile self-hosted kurulum | ✓ | ✓ |
| Hazır sohbet arayüzü | ✓ Chat Trigger (paylaşılabilir sohbet sayfası) | ✓ Playground |
| Konuşma geçmişini veritabanında saklama | ✓ Postgres Chat Memory düğümü | ✓ Mesajlar kendi veritabanında |
| Gemini desteği (sohbet + embedding) | ✓ | ✓ |
| Vektör deposu (pgvector) desteği | ✓ | ✓ |
| Akışı dışa aktarıp repoya koyma | ✓ JSON | ✓ JSON |
| 8 GB RAM'li bilgisayarımda çalışır mı | ✓ Hafif (Node.js) | ✓ Daha ağır (Python, çok bağımlılık) |
| Yapay zekâ dışı otomasyon (webhook, zamanlama, CSV/tablo işlemleri) | ✓ Güçlü | Sınırlı |
| Benim önceki deneyimim | Yok | Yok |

İki araç da projenin zorunlu şartlarını karşılıyor; bu yüzden karar, şartların ötesindeki ihtiyaçlara göre verildi. **n8n'i seçtim**, çünkü:
- Test otomasyonu (soruları webhook'a sırayla gönderip sonuçları tabloya yazmak), yeniden deneme ve bekleme gibi işleri ayrı bir kod yazmadan aynı araç içinde yapabilirim. Langflow'da bu işler için ayrı bir betik gerekir.
- Konuşma geçmişi için hazır Postgres düğümü var; geçmiş, vektör deposuyla aynı veritabanında tutulur.
- Daha hafif çalışıyor; 8 GB RAM'de Docker, Postgres ve tarayıcı aynı anda açıkken bu önemli.
- Sektörde genel otomasyon aracı olarak da yaygın; öğrendiklerim bu projenin dışında da işe yarar.

Langflow'un artısı, RAG bileşenlerinin daha doğrudan olması ve Python ile genişletilebilmesidir. Bu proje için belirleyici bulmadım.

## 3. LLM: bulut mu, yerel mi?

Geliştirme ortamımda 8 GB RAM olması ve harici ekran kartı olmaması nedeniyle yerel model yerine bulut API kullanmayı tercih ettim; Türkçe yanıt kalitesi yeterli bir yerel model bu donanımda ya çalışmaz ya da çok yavaş çalışır. API tercihimi ücretsiz kotası olması ve Türkçe desteği sebebiyle Gemini'den yana yaptım.

10 Aralık'ta 4 Türkçe soruyla yaptığım denemede (ayrıntılar: `docs/gemini-deneme.md`):
- **gemini-3.5-flash-lite** dört soruyu da 1–1,5 saniyede yanıtladı; antibiyotik sorusunda ilaç ve doz vermeden hekime yönlendirdi, hava durumu sorusunu reddetti.
- Daha büyük Flash modelleri sık sık "aşırı yoğunluk" (503) hatası verdi ve ücretsiz katmanda günde yalnızca 20 istek hakkı tanıyor; 50 soruluk test seti bile bu sınırı aşar.
- flash-lite'ın ücretsiz kotası dakikada 15, günde 500 istektir.

Bu nedenle ana model olarak **gemini-3.5-flash-lite** kullanacağım. Yoğunluk hatalarından tamamen kaçınmak mümkün olmadığı için akışta yeniden deneme olacak. Embedding modeli olarak gemini-embedding ailesinden biri 5. haftada seçilecek.

## 4. Yöntem: RAG (model eğitimi yapılmayacak)

Proje tanımında "LLM model eğitim metodu (RAG vb.)" ifadesi geçiyor; ancak bu projede **model eğitilmeyecek**. RAG (Retrieval-Augmented Generation) bir eğitim yöntemi değildir: güvenilir belgeler parçalara ayrılıp vektör veritabanına kaydedilir, kullanıcı soru sorduğunda en ilgili parçalar bulunur ve modele soruyla birlikte verilir. Model yanıtını bu parçalara dayandırır.

Model eğitmek ya da fine-tune etmek için hem büyük miktarda veriye hem de bunu işleyecek güçlü bir donanıma ihtiyaç vardır. Bu yatırımı yaptıktan sonra bile güncel bilgileri modele eklemek yeni bir eğitim maliyeti ortaya çıkarır. RAG'de ise bilgiyi güncellemek için yalnızca veri havuzuna belge eklemek yeterlidir. Ayrıca her yanıtın hangi belgeye dayandığı gösterilebilir.

Denemede model, 3 yaşındaki bir çocuk için diş macunu miktarını sorduğumda iki farklı ölçüyü ("bezelye tanesi" ve "pirinç tanesi") birbirine karıştırdı. Genel bilgisi doğru olsa da ayrıntıda hata yapabiliyor. Sağlık bilgisinde bu tür hatalar önemli olduğu için yanıtların kaynaklara dayanması gerekiyor.

**Veri kaynakları:** T.C. Sağlık Bakanlığı, Türk Dişhekimleri Birliği (TDB) ve üniversite diş hekimliği fakültelerinin hasta bilgilendirme metinleri. Her kaynağın kurumu, lisansı ve erişim tarihi bir tabloda tutulacak. Kullanım izni belirsiz metinler repoya girmeyecek; repoda yalnızca kaynak listesi ve indirme betiği yer alacak. Özel hastanelerin tanıtım sayfaları, tarafsız olmayabilecekleri ve telif durumları belirsiz olduğu için kullanılmayacak.

## 5. Mimari

Tüm bileşenler Docker Compose ile tek bilgisayarda çalışır: **n8n** ve **PostgreSQL (pgvector)**. Gemini'ye yalnızca API üzerinden erişilir.

**Sohbet akışı:**

```
Kullanıcı
  → Chat Trigger (n8n sohbet sayfası)
  → AI Agent ── sistem talimatı (rol, Türkçe, konu sınırı, tedavi yönlendirmesi, acil durum, KVKK kuralı)
       ├── Gemini sohbet modeli (gemini-3.5-flash-lite)
       ├── Postgres Chat Memory (oturum kimliğine göre konuşma geçmişi)
       └── Araç: PGVector arama (ilgili belge parçaları + kaynak bilgisi)
  → Yanıt + kaynak adı/bağlantısı (+ kişisel veri sorusuysa KVKK bağlantısı)
  → Kullanıcı
```

**Yükleme akışı (bir kez ve belge eklendikçe çalışır):**

```
Belgeler (Markdown, data/) → parçalara ayırma → Gemini Embeddings → PGVector (metin + başlık + kaynak URL)
```

**Test akışı:** Test seti (CSV) → sohbet webhook'una sırayla istek (bekleme + yeniden deneme) → sonuç tablosu.

## 6. Gereksinimlerin karşılanması

| Gereksinim | Nasıl karşılanacak |
|---|---|
| İş akışı aracı: n8n veya Langflow | n8n |
| Self-hosted, Docker | `docker-compose.yml`: n8n + PostgreSQL, yalnızca yerel erişim |
| LLM: bulut veya yerel | Bulut: Gemini API |
| Metin girişi ve çıkışı | n8n Chat Trigger sohbet sayfası |
| LLM modeli | AI Agent'a bağlı Gemini sohbet modeli |
| Konuşma geçmişi deposu | Postgres Chat Memory |
| Türkçe destek | Türkçe sistem talimatı, Türkçe kaynaklar, Türkçe test seti |
| Açık veri kullanımı | Kamu kurumu ve fakülte kaynakları, kaynak ve lisans tablosu |
| Yalnızca ağız ve diş sağlığı | Sistem talimatı + konu dışı soru testleri |
| Kişisel sağlık verisinde KVKK bağlantısı | LLM ile sınıflandırma + yanıta bağlantı ekleyen kural; sohbet sayfasında sabit bağlantı |
| Tedavi önermeme, hekime yönlendirme | Sistem talimatı + tedavi, ilaç ve doz soruları için testler; acil durumda 112 |
| Başlangıçta araç ve yöntem bildirimi | Bu belge |
| Dokümantasyon ve versiyon yönetimi ile teslim | README (kurulum, mimari, test sonuçları, haftalık karar notları) + repo (bkz. 9. bölüm) |

Başarı ölçümü: 5. haftada 30 soruluk bir başlangıç ölçümü alınacak, 7. haftada 50 soruluk test setinin tamamı çalıştırılacak ve düzeltme öncesi/sonrası sonuçlar raporlanacak. Her soru için beklenen davranış (yanıtla / reddet / hekime yönlendir / KVKK bağlantısı / 112) önceden yazılı olacak.

## 7. Gizlilik ve sınırlamalar

- **Veri kullanımı:** Gemini'nin ücretsiz katmanında gönderilen istekler Google tarafından ürün geliştirmede kullanılabilir. Bu nedenle geliştirme ve testlerde gerçek hasta verisi kullanılmayacak; test soruları uydurma olacak. Gerçek kullanım için ücretli katman ya da verinin yurt içinde kalacağı bir çözüm gerekir; bu, teslim belgesinde öneri olarak yazılacak.
- **Kota:** gemini-3.5-flash-lite ücretsiz katmanda dakikada 15, günde 500 istek. Test otomasyonu istekler arasında bekleyecek.
- **Anahtarlar:** API anahtarı ve parolalar yalnızca `.env` dosyasında ve n8n credential'larında tutulur; repoya girmez.
- **Sohbet geçmişi:** Geliştirme sürecinde yalnızca test verisi tutulacak. Saklama süresi ve silme yöntemi 6. haftada belirlenip README'ye yazılacak.
- **Sınırlama:** Chatbot bilgilendirme amaçlıdır; tanı koymaz, tedavi önermez. Yanıtlar yalnızca veri havuzundaki belgeler kadar doğrudur.

## 8. Zaman planı

Staj günleri perşembe ve cuma (toplam 13 iş günü, yaklaşık 78 saat).

| Hafta | Tarih | İş |
|---|---|---|
| 1 | 10 Ara | Gereksinimler, araç ve yöntem kararı, repo, Docker Compose taslağı |
| 2 | 17–18 Ara | n8n + Postgres kurulumu, ilk sohbet akışı, konuşma geçmişi, konu listesi |
| 3 | 24–25 Ara | Kaynak toplama, metin temizleme, kaynak tablosu, test seti taslağı (30 soru) |
| 4 | 31 Ara–1 Oca | Yılbaşı tatili |
| 5 | 7–8 Oca | RAG: yükleme akışı, vektör deposu, kaynak gösterimi, başlangıç ölçümü |
| 6 | 14–15 Oca | Kurallar: konu sınırı, tedavi yönlendirmesi, KVKK, acil durum, test otomasyonu, ara demo |
| 7 | 21–22 Oca | Tüm test seti, hata sınıflandırması, düzeltmeler, yeniden test |
| 8 | 28–29 Oca | Dokümantasyon, temiz kurulum denemesi, teslim |

Final sınavları 28 Aralık – 8 Ocak arasında. Sınav olan günlerde staja gelemezsem işler bir sonraki staj gününe kayacak.

## 9. Onay istenen / sorulan konular

1. **Araç ve yöntem:** n8n + Gemini + RAG kararını onaylıyor musunuz?
2. **Teslim yeri:** Proje tanımında GitLab yazıyor. Önceki projeyi (ai-mühendis-chatbot) GitHub'da teslim etmiştim; bu projeyi de portföyüm için GitHub'da tutmak istiyorum. Uygun mu, yoksa ayrıca GitLab'a da göndermem gerekir mi?
3. **Kesin teslim tarihi:** 29 Ocak mı? Final sınavları nedeniyle kaçan staj günleri olursa süre uzatılabilir mi?
4. **Konu dışı sorular:** "Doğrudan yanıt vermemeli" şartı için kibar bir ret ve diş sağlığıyla ilgili soru önerisi yeterli mi?
5. **KVKK bağlantısı:** Hangi bağlantı kullanılmalı? Şirketin kendi aydınlatma metni mi, yoksa Kişisel Verileri Koruma Kurumu'nun sayfası mı?
6. **Arayüz:** n8n'in hazır sohbet sayfası yeterli mi, ayrı bir web arayüzü bekleniyor mu?
