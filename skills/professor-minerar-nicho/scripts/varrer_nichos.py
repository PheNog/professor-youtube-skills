"""Varredura ampla: busca "Esta semana" por palavra, mede os canais e lista os recentes que estão rendendo.
uso: python varrer_nichos.py saida.json palavras.txt [min_views=8000]   (palavras.txt: uma por linha)"""
import sys, json, os, urllib.parse, statistics, time
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import yt_dlp
if len(sys.argv) < 3: sys.exit(__doc__)
OUT = sys.argv[1]; KW = sys.argv[2]; MINV = int(sys.argv[3]) if len(sys.argv) > 3 else 8000
class Q:
    def debug(s, m): pass
    warning = error = debug
def ydl(end):
    return yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "skip_download": True, "ignoreerrors": True,
        "extract_flat": "in_playlist", "playlistend": end, "logger": Q(),
        "extractor_args": {"youtubetab": {"approximate_date": [""]}, "youtube": {"lang": ["en"]}}})
def busca(p):
    u = "https://www.youtube.com/results?" + urllib.parse.urlencode({"search_query": p, "sp": "EgIIAw=="})
    try:
        with ydl(40) as y: es = (y.extract_info(u, download=False) or {}).get("entries") or []
    except Exception as e: return p, [], str(e)
    return p, [e for e in es if e and e.get("channel_id")], ""
def canal(c):
    try:
        with ydl(100) as y: i = y.extract_info(f"https://www.youtube.com/channel/{c}/videos", download=False) or {}
    except Exception as e: return {"id": c, "erro": str(e)}
    vs = [v for v in i.get("entries") or [] if v]
    if not vs: return {"id": c, "n": 0}
    w = [v.get("view_count") or 0 for v in vs]; ts = [v["timestamp"] for v in vs if v.get("timestamp")]
    now = datetime.now(timezone.utc).timestamp()
    return {"id": c, "canal": i.get("channel"), "insc": i.get("channel_follower_count"), "n": len(vs),
        "idade": round((now - min(ts)) / 86400) if ts else None, "mediana": int(statistics.median(w)), "total": sum(w),
        "dur_med": round(statistics.median([v.get("duration") or 0 for v in vs]) / 60),
        "videos": [{"id": v["id"], "t": v.get("title"), "v": v.get("view_count") or 0, "min": round((v.get("duration") or 0) / 60),
                    "dias": round((now - v["timestamp"]) / 86400) if v.get("timestamp") else None} for v in vs]}
kws = [l.strip() for l in open(KW, encoding="utf-8") if l.strip()]
C = {}; t = time.time()
with ThreadPoolExecutor(6) as ex:
    for p, es, err in ex.map(busca, kws):
        k = 0
        for e in es:
            if (e.get("duration") or 0) >= 480 and (e.get("view_count") or 0) >= MINV:
                C.setdefault(e["channel_id"], set()).add(p); k += 1
        print(f"{p}: {len(es)} -> {k} {err[:80]}", flush=True)
print(len(C), "canais", round(time.time() - t), "s", flush=True)
R = []
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(canal, C):
        r["kw"] = sorted(C[r["id"]]); R.append(r)
json.dump(R, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
print("lidos", len(R), "erros", sum("erro" in r for r in R), "vazios", sum(r.get("n") == 0 for r in R), round(time.time() - t), "s")
B = [r for r in R if r.get("n", 0) >= 2 and r.get("idade") is not None and r["idade"] <= 185 and r["n"] < 60 and r["mediana"] >= 2000]
B.sort(key=lambda r: (r["idade"] > 62, -r["mediana"]))
for r in B:
    top = max(r["videos"], key=lambda v: v["v"])
    print(f"{r['canal']} | {r['id']} | {r['idade']}d n{r['n']} insc {r['insc']} med {r['mediana']} tot {r['total']} dur {r['dur_med']} | {top['v']} {top['dias']}d: {top['t']} | {r['kw'][:2]}")
