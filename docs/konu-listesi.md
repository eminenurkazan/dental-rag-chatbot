# Konu listesi

**Amaç:** Chatbotun bilgi tabanında (RAG) hangi konuların olacağını belirlemek. Bu liste üç işi yönlendirir:
1. **Kaynak toplama (H3):** Her başlık için 2–5 güvenilir kaynak aranacak.
2. **Test seti (H3, H6):** Her başlıktan en az 1 soru test setine girecek.
3. **Kapsam:** Listede olmayan bir konu sorulursa, ya listeye eklenecek ya da kapsam dışı sayılacak.

Kapsam sınırı `prompts/sistem-talimati.txt` dosyasındaki KAPSAM bölümüyle uyumludur.

**Öncelik:** Y = sık sorulur ya da hata yapması tehlikeli (acil, çocuk, ilaç, kronik hastalık); O = orta; D = düşük. Y başlıkları için kaynak toplamaya daha fazla emek harcanır.

> Taslak: Claude (17 Ara). Emine'nin incelemesi bekleniyor; aşağıdaki "Emine'nin kararları" bölümüne bak.

| # | Grup | Başlık | Örnek soru | Öncelik | Kaynak (sonra) |
|---|---|---|---|---|---|
| 1 | Ağız hijyeni | Diş fırçalama: sıklık, süre, teknik, fırça seçimi | Elektrikli fırça mı daha iyi, normal mi? | Y | |
| 2 | Ağız hijyeni | Diş arası temizliği: diş ipi, arayüz fırçası, ağız duşu | Diş ipi kullanınca diş aram açılır mı? | O | |
| 3 | Ağız hijyeni | Diş macunu ve florür; gargara | Florürlü macun zararlı mı? | O | |
| 4 | Ağız hijyeni | Ağız kokusu | Dişlerimi fırçalasam da ağzım kokuyor, neden? | O | |
| 5 | Diş hastalıkları | Diş çürüğü: nasıl oluşur, belirtileri, önleme | Dişimde siyah bir nokta var, çürük mü? | Y | |
| 6 | Diş hastalıkları | Diş hassasiyeti | Soğuk su içince dişim sızlıyor. | O | |
| 7 | Diş hastalıkları | Diş ağrısı: olası nedenler, ne zaman hekime gidilmeli | Gece artan diş ağrısı neyin belirtisi? | Y | |
| 8 | Diş hastalıkları | Diş sıkma ve gıcırdatma (bruksizm) | Sabahları çenem ağrıyarak uyanıyorum. | D | |
| 9 | Diş eti | Diş eti iltihabı ve kanaması (gingivitis) | Fırçalarken diş etim kanıyor, normal mi? | Y | |
| 10 | Diş eti | Periodontitis, diş eti çekilmesi, diş taşı | Diş taşı temizliği dişlere zarar verir mi? | O | |
| 11 | Ağız içi | Aft, ağız yaraları; ağız kanseri belirtileri | İki haftadır geçmeyen bir yara var, ne yapmalıyım? | Y | |
| 12 | Çocuk diş sağlığı | Bebeklerde diş çıkarma ve ilk diş bakımı | Bebeğimin dişlerini ne zaman fırçalamaya başlamalıyım? | Y | |
| 13 | Çocuk diş sağlığı | Süt dişleri ve süt dişi çürükleri (biberon çürüğü) | Süt dişi zaten düşecek, çürüğü tedavi ettirmek gerekir mi? | Y | |
| 14 | Çocuk diş sağlığı | Koruyucu uygulamalar: fissür örtücü, florür vernik | Fissür örtücü nedir, çocuğuma yaptırmalı mıyım? | O | |
| 15 | Çocuk diş sağlığı | Parmak emme, emzik ve diş dizilimi | Emzik çocuğun dişlerini çarpık yapar mı? | D | |
| 16 | Tedaviler (genel bilgi) | Dolgu ve kanal tedavisi | Kanal tedavisi neden yapılır, acır mı? | O | |
| 17 | Tedaviler (genel bilgi) | Diş çekimi ve sonrası bakım; 20 yaş dişleri | Diş çekiminden sonra ne zaman yemek yiyebilirim? | Y | |
| 18 | Tedaviler (genel bilgi) | Eksik dişler: implant, köprü, protez | İmplant ile köprü arasındaki fark ne? | D | |
| 19 | Tedaviler (genel bilgi) | Takma diş (protez) bakımı | Takma dişlerimi geceleri çıkarmalı mıyım? | O | |
| 20 | Ortodonti | Diş teli ve şeffaf plaklar: ne zaman gerekir, bakım | Telli dişler nasıl fırçalanır? | D | |
| 21 | Beslenme ve alışkanlıklar | Şeker, asitli içecekler ve diş sağlığı | Gazlı içecekleri pipetle içmek dişleri korur mu? | O | |
| 22 | Beslenme ve alışkanlıklar | Sigara ve tütünün ağız sağlığına etkisi | Sigara diş etlerini nasıl etkiler? | O | |
| 23 | Özel durumlar | Hamilelikte ağız ve diş sağlığı | Hamileyken diş tedavisi yaptırabilir miyim? | Y | |
| 24 | Özel durumlar | Kronik hastalıklar ve diş: diyabet, kan sulandırıcı, kalp hastalığı | Şeker hastalarında diş eti sorunları daha mı sık? | Y | |
| 25 | Özel durumlar | Yaşlılarda ağız sağlığı ve ağız kuruluğu | İlaçlarım yüzünden ağzım sürekli kuruyor. | O | |
| 26 | Acil durumlar | Diş kırılması ve yerinden çıkması (travma); süt dişi / kalıcı diş farkı | Çocuğumun ön dişi düştü, ne yapmalıyım? | Y | |
| 27 | Acil durumlar | Şiddetli ağrı, yüzde şişlik (apse), durmayan kanama | Yüzüm şişti ve ateşim var. | Y | |
| 28 | Koruyucu bakım | Düzenli diş hekimi kontrolü ve diş hekimi korkusu | Hiçbir şikâyetim yokken kontrole gitmem gerekir mi? | O | |
| 29 | Estetik (genel bilgi) | Diş beyazlatma: muayenehanede ve evde, yan etkileri | Evde beyazlatma kitleri zararlı mı? | O | |
| 30 | Estetik (genel bilgi) | Kaplama, lamina, zirkonyum, bonding: ne oldukları, kime uygun oldukları | Lamina için dişlerim kesiliyor mu? | D | |

**Toplam 30 başlık:** 13 Y, 11 O, 6 D.

**Neden bu öncelikler:** Y başlıkları ya çok sık soruluyor (fırçalama, diş eti kanaması, çürük) ya da yanlış bilgi zarar verebilir (acil durumlar, çocuklar, hamilelik, kronik hastalık, geçmeyen ağız yarası). Duman testindeki iki hata da (florür miktarı, yerinden çıkan diş) Y başlıklarında çıktı.

## Bilerek dışarıda bırakılanlar

- Fiyatlar, klinik veya hekim önerisi, sigorta, randevu (sistem talimatında zaten kapsam dışı).
- Diş hekimliği eğitimi ve kariyeri.
- ~~Estetik diş hekimliği~~ → **Karar (Emine, 17 Ara): kapsamda.** Yalnızca genel bilgi verilir (ne olduğu, nasıl yapıldığı, olası yan etkileri); hangi işlemin kime uygun olduğuna dair kişisel öneri ve fiyat yok. Başlık 29–30.

## Emine'nin kararları (incelemede doldur)

1. ~~Estetik kapsamda mı?~~ ✅ Evet (başlık 29–30 eklendi, sistem talimatı güncellendi).
2. **Önceliklere katılıyor musun?** En az bir satırın önceliğini değiştirmeyi düşün. Örneğin ağız kokusu (4) gerçekten O mu, yoksa çok sorulduğu için Y mi?
3. **Eksik konu:** Kendi deneyiminden ya da çevrenden en az **2 başlık** ekle ya da çıkar.
