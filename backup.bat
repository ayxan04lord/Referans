@echo off
REM ═══════════════════════════════════════════════════════════
REM  Referans — Lokal Backup Script (Windows)
REM  İstifadə: backup.bat
REM  Nə edir: DB + media-nı fixtures/ qovluğuna yedekləyir
REM           sonra GitHub-a push edir
REM ═══════════════════════════════════════════════════════════

echo.
echo [1/4] DB dump edilir...
call venv\Scripts\activate
python manage.py dumpdata core home about products team career contact ^
  --indent 2 ^
  --exclude auth.permission ^
  --exclude contenttypes ^
  -o fixtures/backup_db.json
if %errorlevel% neq 0 (
    echo XETA: dumpdata ugursuz oldu!
    pause
    exit /b 1
)
echo      OK — fixtures/backup_db.json yaradildi

echo.
echo [2/4] Media backup edilir...
if exist fixtures\backup_media rmdir /s /q fixtures\backup_media
xcopy /e /i /q media fixtures\backup_media > nul
echo      OK — fixtures/backup_media/ kopyalandi

echo.
echo [3/4] Git-e əlavə edilir...
git add fixtures/backup_db.json
git add fixtures/backup_media
git add -A
git commit -m "backup: %date% %time%"

echo.
echo [4/4] GitHub-a push edilir...
git push origin main

echo.
echo ============================================
echo  BACKUP TAMAMLANDI!
echo  fixtures/backup_db.json
echo  fixtures/backup_media/
echo ============================================
pause
