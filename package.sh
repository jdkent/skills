#!/usr/bin/env bash
# Build dist/<skill>.zip for each general skill, laid out as claude.ai expects (<skill>/SKILL.md plus its
# reference files). Skips the pipeline skills (local paths and hooks) and which-skill (a Claude Code
# slash command), and leaves out the Codex-only agents/ metadata.
set -euo pipefail
repo="$(cd "$(dirname "$0")" && pwd)"
rm -rf "$repo/dist" && mkdir -p "$repo/dist"
for skill in "$repo"/*/*/SKILL.md; do
  dir="$(dirname "$skill")"; name="$(basename "$dir")"
  case "$dir" in "$repo"/pipeline/*|"$repo"/dist/*) continue ;; esac
  (cd "$(dirname "$dir")" && zip -qr "$repo/dist/$name.zip" "$name" -x "$name/agents/*")
  echo "dist/$name.zip"
done
