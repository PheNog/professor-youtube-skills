#!/usr/bin/env bash
# Mac e Linux: bash instalar.sh [pasta de destino]
set -euo pipefail
cd "$(dirname "$0")"
destino="${1:-$HOME/.claude/skills}"
if [ -d "$destino/professor-youtube/references/transcricoes" ]; then
  echo "Este computador já tem a versão original das skills. Não mudei nada."; exit 2
fi
falta=""
for p in python3 yt-dlp deno ffmpeg; do command -v "$p" >/dev/null && echo "ok     $p" || { echo "falta  $p"; falta="$falta $p"; }; done
[ -z "$falta" ] || echo "Instale o que falta. No Mac, com o Homebrew: brew install python yt-dlp deno ffmpeg"
if command -v python3 >/dev/null; then
  python3 -m pip install -q -U -r requirements.txt || python3 -m pip install -q -U --user --break-system-packages -r requirements.txt \
    || echo "Os complementos do Python não instalaram; rode: python3 -m pip install -r requirements.txt"
fi
mkdir -p "$destino"
cp -R skills/. "$destino/"
echo "Pronto: $(ls skills | wc -l | tr -d ' ') skills em $destino"
echo 'Abra uma conversa nova no Claude (aba Code) e peça, por exemplo: "acha um nicho de YouTube para mim".'
