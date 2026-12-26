"""Baixa a capa original de vídeos do YouTube; com link de canal, baixa as dos mais vistos e monta uma folha.

Uso:
  python baixar_capa.py <link do vídeo> [outro link...] [--saida capas]
  python baixar_capa.py <link do canal> [--top 12] [--saida capas]

Saída: <saida>/<id>.jpg e, para canal, <saida>/folha.jpg (com as views) e <saida>/lista.txt.
Precisa de yt-dlp (só para canal) e Pillow. Não usa login nem cookies.
"""
import argparse
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ID = re.compile(r"(?:v=|youtu\.be/|/shorts/|/live/|/embed/)([\w-]{11})")


def baixa(vid, pasta):
    for nome in ("maxresdefault", "sddefault", "hqdefault"):
        try:
            with urllib.request.urlopen(f"https://i.ytimg.com/vi/{vid}/{nome}.jpg", timeout=30) as r:
                arq = pasta / f"{vid}.jpg"
                arq.write_bytes(r.read())
                return arq, nome
        except urllib.error.HTTPError:
            continue
    return None, None


def mais_vistos(url, top):
    try:
        import yt_dlp
    except ImportError:
        sys.exit("Falta o yt-dlp: python -m pip install -U yt-dlp")
    base = re.sub(r"/(videos|shorts|streams|featured|playlists)/?$", "", url.split("?")[0].rstrip("/"))
    with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "extract_flat": "in_playlist", "playlistend": 100, "ignoreerrors": True}) as y:
        info = y.extract_info(base + "/videos", download=False) or {}
    vs = [v for v in info.get("entries") or [] if v]
    return sorted(vs, key=lambda v: -(v.get("view_count") or 0))[:top]


def folha(itens, destino):
    from PIL import Image, ImageDraw, ImageFont
    larg, alt, col = 480, 270, 4
    im = Image.new("RGB", (col * larg, -(-len(itens) // col) * (alt + 34)), "black")
    d, fonte = ImageDraw.Draw(im), ImageFont.load_default(size=22)
    for k, (arq, texto) in enumerate(itens):
        x, y = k % col * larg, k // col * (alt + 34)
        with Image.open(arq) as c:
            im.paste(c.convert("RGB").resize((larg, alt)), (x, y))
        d.text((x + 8, y + alt + 4), texto, fill="yellow", font=fonte)
    im.save(destino, quality=88)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("links", nargs="+")
    ap.add_argument("--top", type=int, default=12, help="quantas capas do canal (padrão 12)")
    ap.add_argument("--saida", default="capas")
    a = ap.parse_args()
    pasta = Path(a.saida)
    pasta.mkdir(parents=True, exist_ok=True)
    falhou = False
    for link in a.links:
        m = ID.search(link)
        if m:
            arq, nome = baixa(m[1], pasta)
            falhou |= arq is None
            print(f"{arq.resolve()} ({nome})" if arq else f"Sem capa para {link}: o vídeo saiu do ar ou é privado.")
            continue
        itens, linhas = [], []
        for v in mais_vistos(link, a.top):
            arq, _ = baixa(v["id"], pasta)
            if arq:
                views = v.get("view_count") or 0
                itens.append((arq, f"{len(itens) + 1}. {views:,} views".replace(",", ".")))
                linhas.append(f"{len(itens)}. {views} views | https://www.youtube.com/watch?v={v['id']} | {v.get('title')}")
        if not itens:
            falhou = True
            print(f"Nenhum vídeo lido em {link}: confira se é o link do canal.")
            continue
        folha(itens, pasta / "folha.jpg")
        (pasta / "lista.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
        print("\n".join(linhas), f"\nFolha: {(pasta / 'folha.jpg').resolve()}")
    sys.exit(1 if falhou else 0)


if __name__ == "__main__":
    main()
