@echo off
REM ═══════════════════════════════════════════════════════════
REM  Referans — Lokal Backup Script (Windows)
REM  İstifadə: backup.bat  (cift klik ve ya cmd-den)
REM ═══════════════════════════════════════════════════════════

echo.
echo [1/4] DB dump edilir...
venv\Scripts\python.exe -c ^
"import os,django; os.environ['DJANGO_SETTINGS_MODULE']='config.settings.dev'; django.setup(); from django.core import management; import io; buf=io.StringIO(); management.call_command('dumpdata','core','home','about','products','team','career','contact',indent=2,exclude=['auth.permission','contenttypes'],stdout=buf); open('fixtures/backup_db.json','w',encoding='utf-8').write(buf.getvalue()); print('DB dump OK -',len(buf.getvalue()),'chars')"

if %errorlevel% neq 0 (
    echo XETA: dumpdata ugursuz oldu!
    pause
    exit /b 1
)

echo.
echo [2/4] Media backup edilir...
if exist fixtures\backup_media rmdir /s /q fixtures\backup_media
xcopy /e /i /q media fixtures\backup_media > nul 2>&1
echo      OK — fixtures/backup_media/ kopyalandi

echo.
echo [3/4] Git-e əlavə edilir...
git add fixtures/backup_db.json
git add -A
git commit -m "backup: %date% %time:~0,8%"

echo.
echo [4/4] GitHub-a push edilir...
git push origin main

echo.
echo ============================================
echo  BACKUP TAMAMLANDI!
echo  - fixtures/backup_db.json  (git-de saxlanir)
echo  - fixtures/backup_media/   (lokal)
echo ============================================
pause
