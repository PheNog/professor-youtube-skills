"""Varredura leve e retomável por nicho. Para no primeiro aviso de robô/429.
uso: python varrer_leve.py nichos.json estado.json [segundos] [min_views]"""
import sys, json, os, time, random, statistics, urllib.parse
from datetime import datetime, timezone
import yt_dlp
if len(sys.argv) < 3: sys.exit(__doc__)
NICHOS, EST = sys.argv[1], sys.argv[2]
LIM = float(sys.argv[3]) if len(sys.argv) > 3 else 540
MINV = int(sys.argv[4]) if len(sys.argv) > 4 else 15000
T0 = time.time()
class Parou(Exception): pass
class Log:
    def debug(s, m): pass
    warning = debug
    def error(s, m):
        if any(k in m.lower() for k in ("not a bot", "429", "too many requests", "unusual traffic", "captcha")): raise Parou(m[:200])
def ler(u, fim):
    o = {"quiet": True, "no_warnings": True, "skip_download": True, "ignoreerrors": False, "extract_flat": "in_playlist",
         "playlistend": fim, "logger": Log(), "retries": 0, "extractor_retries": 0,
         "extractor_args": {"youtubetab": {"approximate_date": [""]}, "youtube": {"lang": ["en"]}}}
    try:
        with yt_dlp.YoutubeDL(o) as y: return y.extract_info(u, download=False) or {}
    except Parou: raise
    except Exception as e:
        Log().error(str(e)); return {}
E = json.load(open(EST, encoding="utf-8")) if os.path.exists(EST) else {"buscas": {}, "canais": {}}
def salva(): json.dump(E, open(EST, "w", encoding="utf-8"), ensure_ascii=False)
def pausa(): time.sleep(random.uniform(1.0, 2.0))
N = json.load(open(NICHOS, encoding="utf-8"))
try:
    for g, ks in N.items():
        for k in ks:
            if g + "|" + k in E["buscas"]: continue
            if time.time() - T0 > LIM: raise TimeoutError
            es = ler("https://www.youtube.com/results?" + urllib.parse.urlencode({"search_query": k, "sp": "EgIIAw=="}), 40).get("entries") or []
            E["buscas"][g + "|" + k] = [[e["channel_id"], e.get("view_count") or 0] for e in es if e and e.get("channel_id") and (e.get("duration") or 0) >= 480 and (e.get("view_count") or 0) >= MINV]
            print(f"{g}|{k}: {len(es)} -> {len(E['buscas'][g+'|'+k])}", flush=True); salva(); pausa()
    fila = {}
    for gk, cs in E["buscas"].items():
        for c, v in cs: fila[c] = max(v, fila.get(c, 0))
    falta = [c for c in sorted(fila, key=lambda c: -fila[c]) if c not in E["canais"]]
    print("canais", len(fila), "faltam", len(falta), flush=True)
    for c in falta:
        if time.time() - T0 > LIM: raise TimeoutError
        i = ler(f"https://www.youtube.com/channel/{c}/videos", 70)
        vs = [v for v in i.get("entries") or [] if v]; now = time.time()
        E["canais"][c] = {"canal": i.get("channel"), "n": len(vs), "videos": [{"id": v["id"], "t": v.get("title"), "v": v.get("view_count") or 0,
            "min": round((v.get("duration") or 0) / 60), "dias": round((now - v["timestamp"]) / 86400) if v.get("timestamp") else None} for v in vs]}
        salva(); pausa()
    print("COMPLETO", len(E["canais"]))
except Parou as e: salva(); print("PAROU: YouTube pediu verificação:", e, "| buscas", len(E["buscas"]), "canais", len(E["canais"]))
except TimeoutError: salva(); print("TEMPO: rode de novo | buscas", len(E["buscas"]), "canais", len(E["canais"]))
