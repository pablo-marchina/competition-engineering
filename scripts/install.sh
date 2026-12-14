#!/usr/bin/env sh
# Instala as skills e os agentes deste repositório por link simbólico, para
# que um "git pull" aqui atualize tudo. Uso:
#   scripts/install.sh            -> ~/.claude (vale para todos os projetos)
#   scripts/install.sh /projeto   -> /projeto/.claude (só aquele projeto)
# Nunca sobrescreve arquivo ou pasta que não seja um link deste repositório.
set -eu

REPO=$(cd "$(dirname "$0")/.." && pwd)
if [ $# -ge 1 ]; then TARGET="$1/.claude"; else TARGET="$HOME/.claude"; fi
mkdir -p "$TARGET/skills" "$TARGET/agents"

link() {
  src="$1"; dest="$2"
  if [ -L "$dest" ]; then
    case "$(readlink "$dest")" in
      "$REPO"/*) rm "$dest" ;;
      *) echo "pulado (link de outra origem): $dest"; return ;;
    esac
  elif [ -e "$dest" ]; then
    echo "pulado (já existe): $dest"; return
  fi
  ln -s "$src" "$dest"
  echo "instalado: $dest"
}

for dir in "$REPO"/skills/*/; do
  name=$(basename "$dir")
  link "$REPO/skills/$name" "$TARGET/skills/$name"
done
for file in "$REPO"/agents/*.md; do
  link "$file" "$TARGET/agents/$(basename "$file")"
done
