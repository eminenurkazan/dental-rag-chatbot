#!/usr/bin/env bash
# n8n akışlarını workflows/ klasörüne JSON olarak dışa aktarır (credential'lar yalnızca ad/kimlik olarak yer alır, anahtarlar girmez).
# Kullanım (proje kökünde, Git Bash):  bash scripts/akislari_disa_aktar.sh
set -euo pipefail
export MSYS_NO_PATHCONV=1
docker compose exec -T n8n rm -rf /tmp/akislar
docker compose exec -T n8n n8n export:workflow --all --pretty --separate --output=/tmp/akislar/
docker compose cp n8n:/tmp/akislar/. workflows/_gecici/
python -I - <<'PY'
import json, pathlib, re
for f in pathlib.Path("workflows/_gecici").glob("*.json"):
    w = json.loads(f.read_text(encoding="utf-8"))
    for k in ["pinData", "staticData", "shared", "meta", "versionId", "activeVersionId", "triggerCount"]:
        w.pop(k, None)
    ad = re.sub(r"[^a-z0-9-]+", "-", w["name"].lower()).strip("-")
    pathlib.Path(f"workflows/{ad}.json").write_text(json.dumps(w, ensure_ascii=False, indent=2), encoding="utf-8")
    print("dışa aktarıldı:", ad)
PY
rm -rf workflows/_gecici
