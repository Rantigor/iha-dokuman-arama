#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

OMP_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false .venv/bin/python -m src.evaluate \
  --docs-dir data/docs \
  --questions data/eval_questions.json \
  --out-dir results \
  --top-k 5
