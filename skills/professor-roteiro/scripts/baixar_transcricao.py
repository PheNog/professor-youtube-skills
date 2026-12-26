"""Baixa a legenda de um vídeo do YouTube e salva como texto limpo.

Substitui o passo "descrição > Mostrar transcrição > copiar tudo" da aula 03-02 [19:39].
O curso diz que pode colar "com a minutagem mesmo, não tem problema" [19:56];
por isso o padrão mantém [mm:ss] em cada linha. Use --sem-tempo para tirar.

Uso:
    python baixar_transcricao.py URL [--saida pasta] [--sem-tempo] [--idioma en]

Padrão: português. Vídeo gringo: passe a língua dele (en, es, fr...).

Saída: <pasta>/<id>.txt (e imprime o caminho e o total de caracteres).
"""
import argparse
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile


# Ordem de tentativa. NÃO use "pt.*" numa chamada só: casa também pt-PT e
# outras traduções automáticas, gera vários downloads e o YouTube devolve 429.
# "pt-orig" = legenda automática no idioma original (o que o narrador falou).
IDIOMAS = ["pt-orig", "pt", "pt-BR"]


def baixar_vtt(url: str, pasta_tmp: str, idiomas: list) -> str:
    base = [sys.executable, "-m", "yt_dlp", "--no-update"]
    # Sem runtime JS o YouTube pede "Sign in to confirm you're not a bot".
    if shutil.which("node"):
        base += ["--js-runtimes", "node"]
    for lang in idiomas:
        cmd = base + [
            "--write-auto-subs", "--write-subs",
            "--sub-langs", lang, "--sub-format", "vtt",
            "--skip-download",
            "-o", os.path.join(pasta_tmp, "%(id)s.%(ext)s"),
            url,
        ]
        subprocess.run(cmd)
        arquivos = glob.glob(os.path.join(pasta_tmp, "*.vtt"))
        if arquivos:
            return arquivos[0]
    sys.exit("Nenhuma legenda baixada (sem legenda nessa língua, bloqueio ou 429). "
             "Vídeo em outra língua? Use --idioma en, es, fr... "
             "Plano B do curso: descrição > 'Mostrar transcrição' > copiar tudo.")


TEMPO = re.compile(r"^(\d{2}):(\d{2}):(\d{2})\.\d{3} -->")
TAG = re.compile(r"<[^>]+>")
# marcações do auto-sub que não são fala: [música], [aplausos], [risadas]...
RUIDO = re.compile(r"\[[^\]]{1,20}\]")


def vtt_para_linhas(caminho: str):
    """Converte VTT do YouTube em [(segundos, texto)], sem as repetições do auto-sub."""
    linhas, ultimo, t = [], "", 0
    with open(caminho, encoding="utf-8") as f:
        for bruta in f:
            bruta = bruta.strip()
            m = TEMPO.match(bruta)
            if m:
                h, mi, s = map(int, m.groups())
                t = h * 3600 + mi * 60 + s
                continue
            if not bruta or bruta.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")) or "-->" in bruta:
                continue
            texto = TAG.sub("", bruta)
            texto = RUIDO.sub("", texto)
            texto = re.sub(r"\s{2,}", " ", texto).strip()
            if texto and texto != ultimo:
                linhas.append((t, texto))
                ultimo = texto
    return linhas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--saida", default=".")
    ap.add_argument("--sem-tempo", action="store_true")
    ap.add_argument("--idioma", default="pt", help="língua falada no vídeo (padrão pt)")
    a = ap.parse_args()
    idiomas = IDIOMAS if a.idioma == "pt" else [f"{a.idioma}-orig", a.idioma]

    with tempfile.TemporaryDirectory() as tmp:
        vtt = baixar_vtt(a.url, tmp, idiomas)
        vid = os.path.basename(vtt).split(".")[0]
        linhas = vtt_para_linhas(vtt)

    os.makedirs(a.saida, exist_ok=True)
    destino = os.path.join(a.saida, f"{vid}.txt")
    with open(destino, "w", encoding="utf-8") as f:
        if a.sem_tempo:
            f.write(" ".join(t for _, t in linhas) + "\n")
        else:
            for s, t in linhas:
                f.write(f"[{s // 60:02d}:{s % 60:02d}] {t}\n")
    total = sum(len(t) + 1 for _, t in linhas)
    print(f"{destino}  ({len(linhas)} linhas, ~{total} caracteres)")


if __name__ == "__main__":
    main()
