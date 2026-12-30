@echo off
REM تشغيل شخّص على ويندوز: يثبّت المتطلبات مرة واحدة وبعدها يفتح التطبيق.
python -m pip install -r requirements.txt
python app.py
pause
