#!/usr/bin/env bash
# Builds claude-alexa.zip for AWS Lambda (Python 3.13, x86_64).
set -euo pipefail
cd "$(dirname "$0")"
rm -rf build claude-alexa.zip
python3 -m pip install -q -r requirements.txt -t build \
  --platform manylinux2014_x86_64 --python-version 3.13 --only-binary=:all:
cp lambda_function.py build/
python3 - <<'PY'
import pathlib, zipfile
root = pathlib.Path("build")
with zipfile.ZipFile("claude-alexa.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(root.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            z.write(p, p.relative_to(root))
PY
ls -lh claude-alexa.zip
