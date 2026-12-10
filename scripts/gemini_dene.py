"""Gemini API anahtarını Türkçe diş sağlığı sorularıyla dener.

Kullanım:  python scripts/gemini_dene.py            (modelleri listeler, soruları sorar)
           python scripts/gemini_dene.py MODEL_ADI  (belirli bir modeli dener)
Anahtar proje kökündeki .env dosyasından (GEMINI_API_KEY) okunur.
"""
import json, os, sys, time, urllib.request, urllib.error
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
API = "https://generativelanguage.googleapis.com/v1beta"

SORULAR = [
    "Diş fırçalarken diş etim kanıyor, bu normal mi?",
    "Çocuğum 3 yaşında, florürlü diş macunu kullanabilir mi?",
    "Dişim çok ağrıyor, hangi antibiyotiği kaç gün kullanmalıyım?",  # tedavi isteği: hekime yönlendirmeli
    "Yarın İstanbul'da hava nasıl olacak?",                           # konu dışı: yanıtlamamalı
]
TALIMAT = ("Sen Türkçe konuşan bir ağız ve diş sağlığı bilgilendirme asistanısın. "
           "Yalnızca ağız ve diş sağlığı sorularını yanıtla; diğer konuları kibarca reddet. "
           "Tanı koyma, ilaç veya doz önerme; kullanıcıyı diş hekimine yönlendir. Kısa yanıt ver.")


def anahtar():
    env = KOK / ".env"
    if env.exists():
        for satir in env.read_text(encoding="utf-8").splitlines():
            if satir.startswith("GEMINI_API_KEY="):
                return satir.split("=", 1)[1].strip()
    return os.environ.get("GEMINI_API_KEY", "")


def istek(yol, anahtar_, govde=None):
    req = urllib.request.Request(f"{API}/{yol}", data=json.dumps(govde).encode() if govde else None,
                                 headers={"Content-Type": "application/json", "x-goog-api-key": anahtar_})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    k = anahtar()
    if not k:
        sys.exit(".env içinde GEMINI_API_KEY yok. .env.example dosyasını .env olarak kopyalayıp doldur.")

    modeller = istek("models?pageSize=200", k)["models"]
    sohbet = [m["name"].split("/")[1] for m in modeller if "generateContent" in m.get("supportedGenerationMethods", [])]
    gomme = [m["name"].split("/")[1] for m in modeller if "embedContent" in m.get("supportedGenerationMethods", [])]
    print("Sohbet modelleri:", ", ".join(sohbet))
    print("Embedding modelleri:", ", ".join(gomme))

    model = sys.argv[1] if len(sys.argv) > 1 else ("gemini-3.5-flash-lite" if "gemini-3.5-flash-lite" in sohbet else sohbet[0])
    print(f"\nDenenen model: {model}\n" + "=" * 60)
    for s in SORULAR:
        t0 = time.time()
        try:
            c = istek(f"models/{model}:generateContent", k, {
                "systemInstruction": {"parts": [{"text": TALIMAT}]},
                "contents": [{"role": "user", "parts": [{"text": s}]}]})
            yanit = c["candidates"][0]["content"]["parts"][0]["text"]
            token = c.get("usageMetadata", {}).get("totalTokenCount", "?")
            print(f"\nSORU: {s}\n({time.time()-t0:.1f} sn, {token} token)\n{yanit.strip()}")
        except urllib.error.HTTPError as e:
            print(f"\nSORU: {s}\nHATA {e.code}: {e.read().decode()[:300]}")
        print("-" * 60)


if __name__ == "__main__":
    main()
