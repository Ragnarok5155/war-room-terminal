#!/usr/bin/env python3
"""Avisa en Discord que hay terminal nuevo. Sin dependencias externas.

Lee docs/hoy.json y publica un embed con semáforo, régimen y BTC.
La URL del webhook llega por la variable de entorno DISCORD_WEBHOOK
(secreto de GitHub Actions). Si no está, no hace nada.
"""
import json, os, sys, urllib.request

hook = os.environ.get("DISCORD_WEBHOOK", "").strip()
site = os.environ.get("SITE_URL", "").strip()
if not hook:
    print("DISCORD_WEBHOOK no configurado: se omite el aviso.")
    sys.exit(0)

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(root, "docs/hoy.json"), encoding="utf-8"))
sem = (d.get("informe") or {}).get("semaforo") or {}
mri = (d.get("regimen") or {}).get("mri") or {}
cg = (d.get("cg_mercado") or {}).get("kpi") or {}
fu = d.get("fuentes", [])
ok = sum(1 for f in fu if f["estado"] == "OK")
color = {"rojo": 0xFF6B64, "naranja": 0xFF8C42, "amarillo": 0xF2B33D, "verde": 0x3CCF6E}.get(sem.get("color"), 0x3FD9E0)
c = d["meta"]["corte"]

campos = []
if sem:
    campos.append({"name": "Semáforo", "value": f'**{sem.get("etiqueta","")} {sem.get("vector") or ""}**', "inline": True})
if mri:
    campos.append({"name": "MRI", "value": f'{mri.get("regimen")} · {mri.get("score")}', "inline": True})
if cg.get("btc_precio"):
    campos.append({"name": "BTC", "value": f'${cg["btc_precio"]:,.0f} · F&G {cg.get("fear_greed","—")}', "inline": True})
campos.append({"name": "Fuentes", "value": f"{ok}/{len(fu)} al día", "inline": True})

payload = {
    "username": "WAR ROOM TERMINAL",
    "embeds": [{
        "title": f"WAR ROOM TERMINAL · corte {c[8:10]}/{c[5:7]}/{c[:4]}",
        "url": site or None,
        "color": color,
        "fields": campos,
        "footer": {"text": "No es asesoramiento financiero."},
    }],
}
req = urllib.request.Request(hook, data=json.dumps(payload).encode(), headers={
    "Content-Type": "application/json", "User-Agent": "war-room-terminal"})
with urllib.request.urlopen(req, timeout=20) as r:
    print("Discord:", r.status)
