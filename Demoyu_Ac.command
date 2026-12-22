#!/bin/bash
cd "$(dirname "$0")"
if [ ! -x .venv/bin/jupyter ]; then
  echo "Sanal ortam bulunamadı, kuruluyor..."
  python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt
fi
.venv/bin/jupyter notebook Apriori_Canli_Demo.ipynb
