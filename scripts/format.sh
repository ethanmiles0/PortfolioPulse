#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
import pathlib
for p in pathlib.Path('portfolio_pulse').rglob('*.py'):
    text = p.read_text()
    p.write_text(text.rstrip() + '\n')
print('formatted')
PY

