#!/usr/bin/env bash
# تشغيل شخّص على ماك أو لينكس.
set -e
python3 -m pip install -r requirements.txt
python3 app.py
