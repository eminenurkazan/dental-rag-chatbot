"""Test setindeki soruları n8n sohbet adresine sırayla gönderir, yanıtları CSV'ye yazar.

Kullanım:  python scripts/sohbet_testi.py tests/duman_testi.csv
Adres .env içindeki CHAT_URL'den okunur (n8n Chat Trigger → Make Chat Publicly Available + Publish).
Her soru ayrı oturumda (hafıza etkilemesin), sorular arasında bekleme ve 503/429'da yeniden deneme var.
"""
import csv, json, sys, time, uuid, urllib.request, urllib.error
from datetime import datetime
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
BEKLE, DENEME = 5, 3


def env(ad):
    for s in (KOK / ".env").read_text(encoding="utf-8").splitlines():
        if s.startswith(ad + "="):
            return s.split("=", 1)[1].strip()
    sys.exit(f".env içinde {ad} yok")


def sor(url, soru):
    govde = json.dumps({"action": "sendMessage", "sessionId": str(uuid.uuid4()), "chatInput": soru}).encode()
    for i in range(DENEME):
        try:
            req = urllib.request.Request(url, data=govde, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read().decode()).get("output", ""), i + 1
        except urllib.error.HTTPError as e:
            hata = f"HTTP {e.code}: {e.read().decode()[:200]}"
            if e.code not in (429, 500, 503):
                return "HATA " + hata, i + 1
        time.sleep(BEKLE * (i + 2))
    return "HATA " + hata, DENEME


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    girdi = Path(sys.argv[1])
    url = env("CHAT_URL")
    satirlar = list(csv.DictReader(girdi.open(encoding="utf-8")))
    cikti_dir = KOK / "scripts" / "sonuclar"; cikti_dir.mkdir(parents=True, exist_ok=True)
    cikti = cikti_dir / f"{girdi.stem}_{datetime.now():%Y%m%d-%H%M}.csv"
    with cikti.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(satirlar[0]) + ["yanit", "sure_sn", "deneme"])
        w.writeheader()
        for s in satirlar:
            t0 = time.time()
            yanit, deneme = sor(url, s["soru"])
            s.update(yanit=yanit.strip(), sure_sn=f"{time.time()-t0:.1f}", deneme=deneme)
            w.writerow(s); f.flush()
            print(f"[{s['no']}] {s['soru']}\n→ ({s['sure_sn']} sn, {deneme}. deneme) {s['yanit']}\n")
            time.sleep(BEKLE)
    print("Sonuçlar:", cikti)


if __name__ == "__main__":
    main()
