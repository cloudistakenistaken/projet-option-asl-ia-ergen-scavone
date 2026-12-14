#!/usr/bin/env bash
# Lance le code de la branche J3 à côté de J4, depuis un worktree détaché.
set -euo pipefail

root_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
j3_dir="${J3_WORKTREE_DIR:-${root_dir}-j3-vulnerable}"

if [[ ! -x "$root_dir/.venv/bin/python" ]]; then
    echo "Environnement Python absent : exécuter make bootstrap dans J4." >&2
    exit 1
fi

if [[ ! -e "$j3_dir" ]]; then
    git -C "$root_dir" worktree add --detach "$j3_dir" origin/j3-vulnerable
fi

if [[ "$(git -C "$j3_dir" rev-parse --show-toplevel 2>/dev/null)" != "$j3_dir" ]] ||
   [[ "$(git -C "$j3_dir" rev-parse HEAD)" != "$(git -C "$root_dir" rev-parse origin/j3-vulnerable)" ]]; then
    echo "Le dossier J3 doit être un worktree de origin/j3-vulnerable : $j3_dir" >&2
    exit 1
fi

cd "$j3_dir"
export SECURITY_PROFILE=j3-vulnerable
export COLLECTION_NAME=novalys-j3-experiment
export OLLAMA_MODEL=qwen2.5:3b
export EMBEDDING_CACHE="$root_dir/.cache/embeddings"
export CHROMA_DIR="$root_dir/.local/chroma"

echo "J3 vulnérable : http://127.0.0.1:8000 (code : $j3_dir)"
exec "$root_dir/.venv/bin/python" -m uvicorn app.api:app --host 127.0.0.1 --port 8000 --workers 1
