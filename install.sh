#!/usr/bin/env bash
# Link every skill in this repo to where the harnesses look for it. Safe to re-run.
#   <category>/<skill>/  -> ~/.claude/skills/<skill> and ~/.codex/skills/<skill>
#   pipeline/<skill>/    -> ~/projects/.claude/skills/<skill> (project-scoped, Claude only)
#   which-skill/         -> ~/.claude/skills/which-skill (a Claude slash command)
# An existing path that is not already a link into this repo is left alone and reported.
set -euo pipefail
repo="$(cd "$(dirname "$0")" && pwd)"

link() {  # link <source dir> <target dir>
  local src="$1" dest="$2/$(basename "$1")"
  mkdir -p "$2"
  if [ -L "$dest" ]; then
    [ "$(readlink -f "$dest")" = "$(readlink -f "$src")" ] && return
    echo "skip $dest: links elsewhere ($(readlink "$dest"))"; return
  fi
  if [ -e "$dest" ]; then echo "skip $dest: exists and is not a link"; return; fi
  ln -s "$src" "$dest" && echo "link $dest"
}

for skill in "$repo"/*/*/SKILL.md; do
  dir="$(dirname "$skill")"
  case "$dir" in
    "$repo"/legacy/*) ;;
    "$repo"/pipeline/*) link "$dir" "$HOME/projects/.claude/skills" ;;
    *) link "$dir" "$HOME/.claude/skills"; link "$dir" "$HOME/.codex/skills" ;;
  esac
done
link "$repo/which-skill" "$HOME/.claude/skills"
