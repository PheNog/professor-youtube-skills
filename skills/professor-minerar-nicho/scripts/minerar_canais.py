#!/usr/bin/env python
"""Minera canais para modelar a partir de palavras-chave (método da aula 03-01).

Para cada palavra-chave: busca no YouTube com o filtro de data de envio
("Esta semana" por padrão, igual ao professor em [03-01 04:38]), junta os
canais que apareceram e, para cada canal, lê a aba Vídeos (só vídeos longos)
e calcula: nº de vídeos, views totais, mediana de views, vídeo top e
outlier = views do top / mediana do canal. Lê também a data do vídeo mais
antigo (idade do canal) e os inscritos. Grava tudo num CSV.

Uso:
  python minerar_canais.py "Nietzsche" "Segunda Guerra Mundial" -o saida.csv
  python minerar_canais.py --periodo mes --por-busca 30 "taxa selic"

Requer yt-dlp instalado como módulo (python -m yt_dlp). Não faz login.
"""
import argparse
import csv
import statistics
import sys
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

try:
    import yt_dlp
except ImportError:
    sys.exit("yt-dlp não encontrado: instale com 'python -m pip install yt-dlp'")

# Parâmetro "sp" do filtro "Data de envio" da busca do YouTube.
# 'semana' = EgIIAw== (é o que aparece na URL da tela em [03-01 04:38]).
PERIODOS = {
    "hora": "EgIIAQ==",
    "hoje": "EgIIAg==",
    "semana": "EgIIAw==",
    "mes": "EgIIBA==",
    "ano": "EgIIBQ==",
    "todos": None,
}

CAMPOS = [
    "palavras_chave", "canal", "url_canal", "inscritos", "n_videos",
    "n_videos_e_parcial", "idade_dias", "data_video_mais_antigo",
    "views_totais", "mediana_views", "media_views", "top_views",
    "outlier_top_mediana", "top_titulo", "top_url", "hits_na_busca",
    "veredito",
]


def _ydl(flat=True, end=None):
    opts = {"quiet": True, "no_warnings": True, "skip_download": True,
            "ignoreerrors": True}
    if flat:
        opts["extract_flat"] = "in_playlist"
        # datas aproximadas ("há 2 semanas") nas entradas da aba Vídeos
        opts["extractor_args"] = {"youtubetab": {"approximate_date": [""]}}
    if end:
        opts["playlistend"] = end
    return yt_dlp.YoutubeDL(opts)


def buscar(palavra, periodo, limite, min_dur):
    """Retorna lista de (channel_id, channel_url, canal) da busca filtrada."""
    q = {"search_query": palavra}
    if PERIODOS[periodo]:
        q["sp"] = PERIODOS[periodo]
    url = "https://www.youtube.com/results?" + urllib.parse.urlencode(q)
    with _ydl(end=limite) as y:
        info = y.extract_info(url, download=False) or {}
    achados = []
    for e in info.get("entries") or []:
        if not e or not e.get("channel_id"):
            continue
        dur = e.get("duration") or 0
        if dur and dur < min_dur:  # ignora shorts/vídeos curtos demais
            continue
        achados.append((e["channel_id"], e.get("channel") or "?"))
    return achados


def analisar_canal(cid, max_videos):
    url = f"https://www.youtube.com/channel/{cid}/videos"
    with _ydl(end=max_videos) as y:
        info = y.extract_info(url, download=False) or {}
    vids = [v for v in (info.get("entries") or []) if v]
    views = [v.get("view_count") or 0 for v in vids]
    r = {"canal": info.get("channel") or info.get("uploader") or cid,
         "url_canal": f"https://www.youtube.com/channel/{cid}",
         "n_videos": len(vids),
         "n_videos_e_parcial": "sim" if len(vids) >= max_videos else "nao"}
    if not vids:
        return r
    med = statistics.median(views)
    top_i = max(range(len(vids)), key=lambda i: views[i])
    r.update({
        "views_totais": sum(views),
        "mediana_views": int(med),
        "media_views": int(sum(views) / len(views)),
        "top_views": views[top_i],
        "outlier_top_mediana": round(views[top_i] / med, 1) if med else "",
        "top_titulo": vids[top_i].get("title", ""),
        "top_url": f"https://www.youtube.com/watch?v={vids[top_i]['id']}",
    })
    # A aba vem do mais novo pro mais antigo; com approximate_date o yt-dlp
    # converte o "há 3 semanas" em timestamp (aproximado, sem abrir o vídeo,
    # o que evita o bloqueio "confirm you're not a bot").
    ts = [v.get("timestamp") for v in vids if v.get("timestamp")]
    if ts:
        dt = datetime.fromtimestamp(min(ts), tz=timezone.utc)
        r["data_video_mais_antigo"] = dt.date().isoformat()
        if r["n_videos_e_parcial"] == "nao":
            r["idade_dias"] = (datetime.now(timezone.utc) - dt).days
    r["inscritos"] = info.get("channel_follower_count") or ""
    return r


def veredito(r, max_dias_facil, max_dias_dificil, max_videos_poucos,
             min_mediana):
    """Regra do curso: recente + poucos vídeos + muito resultado."""
    idade = r.get("idade_dias")
    n = r.get("n_videos") or 0
    if not n:
        return "sem vídeos longos"
    if idade in (None, ""):
        return "DESCARTAR: canal antigo (muitos vídeos)"
    if idade > max_dias_dificil:
        return f"DESCARTAR: mais de {max_dias_dificil} dias"
    if n > max_videos_poucos:
        return "olhar: recente mas com muitos vídeos"
    if (r.get("mediana_views") or 0) < min_mediana:
        return f"fraco: recente mas mediana < {min_mediana} views"
    if idade <= max_dias_facil:
        return "CANDIDATO: recente e poucos vídeos"
    return "só se o conteúdo for difícil/especializado (1-6 meses)"


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("palavras", nargs="+", help="palavras-chave do nicho")
    ap.add_argument("-o", "--saida", default="canais_minerados.csv")
    ap.add_argument("--periodo", choices=PERIODOS, default="semana",
                    help="filtro 'Data de envio' da busca (padrão: semana)")
    ap.add_argument("--por-busca", type=int, default=25,
                    help="resultados lidos por palavra-chave (padrão 25)")
    ap.add_argument("--max-videos", type=int, default=100,
                    help="máx. de vídeos lidos por canal (padrão 100)")
    ap.add_argument("--min-dur", type=int, default=61,
                    help="ignora resultados mais curtos que N s (shorts)")
    ap.add_argument("--dias-facil", type=int, default=30,
                    help="'recente' p/ conteúdo fácil (curso: ~1 mês)")
    ap.add_argument("--dias-dificil", type=int, default=180,
                    help="teto p/ conteúdo especializado (curso: 6 meses)")
    ap.add_argument("--poucos-videos", type=int, default=30,
                    help="até quantos vídeos conta como 'poucos'")
    ap.add_argument("--min-mediana", type=int, default=1000,
                    help="mediana mínima p/ 'muito resultado' (não é do "
                         "curso; ajuste ao nicho)")
    ap.add_argument("--threads", type=int, default=4)
    a = ap.parse_args()

    canais = {}  # cid -> {"palavras": set, "hits": int}
    for p in a.palavras:
        t = time.time()
        achados = buscar(p, a.periodo, a.por_busca, a.min_dur)
        print(f"[busca] '{p}' ({a.periodo}): {len(achados)} vídeos, "
              f"{len({c for c, _ in achados})} canais em {time.time()-t:.0f}s",
              file=sys.stderr)
        for cid, _nome in achados:
            c = canais.setdefault(cid, {"palavras": set(), "hits": 0})
            c["palavras"].add(p)
            c["hits"] += 1

    linhas = []
    with ThreadPoolExecutor(a.threads) as ex:
        futs = {ex.submit(analisar_canal, cid, a.max_videos): cid
                for cid in canais}
        for f in as_completed(futs):
            cid = futs[f]
            try:
                r = f.result()
            except Exception as e:  # canal sumiu, bloqueio, etc.
                print(f"[erro] {cid}: {e}", file=sys.stderr)
                continue
            r["palavras_chave"] = " | ".join(sorted(canais[cid]["palavras"]))
            r["hits_na_busca"] = canais[cid]["hits"]
            r["veredito"] = veredito(r, a.dias_facil, a.dias_dificil,
                                     a.poucos_videos, a.min_mediana)
            linhas.append(r)
            print(f"[canal] {r['canal']}: {r.get('n_videos')} vídeos, "
                  f"{r.get('idade_dias', '?')} dias", file=sys.stderr)

    ordem = {"CANDIDATO": 0, "só se": 1, "olhar": 2, "fraco": 3}
    linhas.sort(key=lambda r: (
        next((v for k, v in ordem.items() if r["veredito"].startswith(k)), 9),
        -(r.get("mediana_views") or 0)))
    with open(a.saida, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=CAMPOS, extrasaction="ignore")
        w.writeheader()
        w.writerows(linhas)
    print(f"{len(linhas)} canais gravados em {a.saida}", file=sys.stderr)


if __name__ == "__main__":
    main()
