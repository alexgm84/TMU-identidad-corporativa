#!/usr/bin/env bash
# Genera mucino_kit.zip a partir del contenido del repositorio.
# La versión se toma de mucino_kit/VERSION.
set -euo pipefail
cd "$(dirname "$0")"

VERSION=$(tr -d ' \n' < mucino_kit/VERSION)
MODULO=$(grep -oP '__version__ = "\K[^"]+' mucino_kit/mucino_brand.py)

if [[ "$VERSION" != "$MODULO" ]]; then
  echo "ERROR: VERSION dice $VERSION pero mucino_brand.py dice $MODULO" >&2
  exit 1
fi

rm -f mucino_kit.zip
zip -rq mucino_kit.zip mucino_kit -x "*/__pycache__/*" "*.pyc"
echo "mucino_kit.zip generado — versión $VERSION ($(du -h mucino_kit.zip | cut -f1))"
