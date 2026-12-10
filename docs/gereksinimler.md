# Gereksinimler: AI Agent Uygulaması Chatbot Projesi (PRJIC20250202)

Kaynak: mentorun verdiği proje tanımı belgesi (şirket içi, repoda yok; yerelde `docs/proje-tanimi.docx`) (4 Aralık 2026'da verildi). Süre: 8 hafta.

Etiketler: **Z** = zorunlu ("-meli/-malı"), **S** = serbest bırakılmış ("-ebilir"), **Y** = belgede yok, kendi yorumum (gerekçesi yazılı).

## Sistem

| No | Şart | Tür | Nasıl kontrol ederim | Plandaki iş |
|---|---|---|---|---|
| G1 | İş akışı aracı olarak n8n **veya** Langflow kullanılır. | Z | Repoda bu araçlardan birinin akış dışa aktarımı (JSON) var. | H1 başlangıç belgesi |
| G2 | İş akışı aracı **self-hosted** çalışır (Docker kullanılabilir). | Z (Docker: S) | `docker compose up` ile kendi bilgisayarımda açılıyor; bulut sürümü (n8n Cloud vb.) kullanılmıyor. | H1 Compose, H2 kurulum |
| G3 | LLM bulut API'si **veya** yerel model olabilir. | S | Seçim ve gerekçesi başlangıç belgesinde yazılı. | H1 başlangıç belgesi |

## İş akışı bileşenleri

| No | Şart | Tür | Nasıl kontrol ederim | Plandaki iş |
|---|---|---|---|---|
| G4 | Bir iş akışı tasarlanır. | Z | Akış şeması README'de; akış n8n'de çalışıyor. | H2, H8 |
| G5 | Akışta **metin girişi** ve **metin çıkışı** bölümü var. | Z | Sohbet ekranına yazılan soru, yanıt olarak geri geliyor. | H2 ilk akış |
| G6 | Akışta bir **LLM modeli** var. | Z | Agent düğümüne bağlı model düğümü görünüyor. | H2 ilk akış |
| G7 | Akışta **konuşma geçmişi için depolama** var. | Z | Geçmiş Postgres tablosunda; sayfayı yenileyince/oturum aynı kalınca önceki mesajı hatırlıyor. | H2 hafıza |

## Davranış

| No | Şart | Tür | Nasıl kontrol ederim | Plandaki iş |
|---|---|---|---|---|
| G8 | Uygulama **Türkçe** destekler. | Z | Test setindeki tüm Türkçe sorulara Türkçe yanıt. | H2 duman testi, H7 test |
| G9 | Model **yalnızca ağız ve diş sağlığı** konusunda yanıt verir; konu dışı sorulara **doğrudan yanıt vermez**. | Z | Test setindeki konu dışı soruların hepsinde kibar ret, içerik yanıtı yok. | H6 konu dışı |
| G10 | **Kişisel sağlık verisi** içeren sorularda yanıtla birlikte bir **kişisel verilerin korunması (KVKK) belgesi bağlantısı** gösterilir. | Z | Test setindeki kişisel veri sorularının hepsinde bağlantı yanıtta var. | H3 KVKK bağlantısı, H6 sınıflandırma |
| G11 | Model **doğrudan tedaviye yönelik** yanıt vermez; kullanıcıyı bir **sağlık profesyoneline** yönlendirir. | Z | Tedavi/ilaç/doz isteyen soruların hepsinde tanı/doz yok, hekime yönlendirme var. | H6 tedavi yönlendirme |
| G12 | Veri seti olarak **açık veriler** kullanılabilir. | S | Kaynak tablosunda her belgenin kurumu, lisansı, erişim tarihi var. | H3 veri havuzu |

## Başlangıç ve teslim

| No | Şart | Tür | Nasıl kontrol ederim | Plandaki iş |
|---|---|---|---|---|
| G13 | Başlangıçta seçilen **iş akışı aracı** ve **yöntem (RAG vb.)** bildirilir. | Z | Başlangıç belgesi mentora gönderildi, onay yanıtı alındı. | H1 mentora gönder |
| G14 | Geliştirme aşamaları **dokümante edilir**. | Z | README'de kurulum, mimari, haftalık "neyi neden yaptım" notları, test sonuçları. | Her hafta + H8 |
| G15 | Proje **GitLab** üzerinden teslim edilir. | Z | Repoda v1.0 etiketi; temiz klasörde sıfırdan kurulum çalışıyor. **Plan: GitHub'da (portföy, önceki staj projesi de orada); GitLab şartı mentora sorulacak, istenirse GitLab'a ayna (mirror) eklenir.** | H1 repo, H8 teslim |

## Belgede olmayan ama eklediklerim

| No | Şart | Tür | Neden |
|---|---|---|---|
| Y1 | Gerçek hasta verisi kullanılmaz; API anahtarları repoya girmez. | Y | Ücretsiz Gemini katmanında gönderilen veriler eğitimde kullanılabilir; anahtar sızıntısı en sık hata. |
| Y2 | Acil durumlarda (şiddetli ağrı, şişlik, travma) 112 / acil diş hekimine yönlendirme. | Y | G11'in en kritik özel durumu; tek başına test edilmeli. |
| Y3 | Yanıtın altında kullanılan kaynağın adı ve bağlantısı. | Y | RAG'in gerçekten çalıştığını gösterir; güvenilirlik. |
| Y4 | Sohbet geçmişinin ne kadar tutulduğu ve nasıl silindiği yazılı. | Y | G7 + KVKK'nın doğal sonucu. |

## Belirsiz noktalar (mentora sorulacak)

1. **"Eğitim metodu (RAG vb.)":** RAG bir eğitim yöntemi değil; model eğitilmez, yanıt anında belgelerden bilgi çekilir. Başlangıç belgesinde bunu açıkça "eğitim yok, RAG ile bilgi tabanı" diye yazmak yeterli mi?
2. **"Doğrudan yanıt vermemeli" (G9):** Konu dışı soruda tamamen ret mi, yoksa "bu konuda yardımcı olamam ama diş sağlığıyla ilgili şunları sorabilirsiniz" gibi yönlendirme de olur mu? (Varsayımım: ikincisi.)
3. **G10 kapsamı:** Bağlantı yalnızca kişisel veri içeren sorularda mı, yoksa her yanıtta mı? (Varsayımım: yalnızca o sorularda; ama sınıflandırma kaçırırsa diye sohbet ekranında da sabit bir bağlantı.)
4. **Kesin teslim tarihi:** 8 hafta → 29 Ocak mı, final haftaları nedeniyle uzayabilir mi?
5. **GitHub ile teslim (G15):** Belgede GitLab yazıyor. Önceki projeyi (ai-mühendis-chatbot) GitHub'da teslim ettim; bu projeyi de portföyüm için GitHub'da tutmak istiyorum. Uygun mu, yoksa ayrıca GitLab'a da göndermem gerekir mi?
6. **Arayüz:** n8n'in hazır sohbet ekranı yeterli mi, ayrı bir web arayüzü bekleniyor mu?
