#!/bin/bash
# ═══════════════════════════════════════════════════════════
#  Referans — Restore Script (Linux)
#  İstifadə: bash restore.sh
#  Backup-dan DB və media-nı bərpa edir
# ═══════════════════════════════════════════════════════════

set -e

PROJECT_DIR="/var/www/Referans"
SETTINGS="config.settings.prod"

cd "$PROJECT_DIR"
source venv/bin/activate

echo ""
echo "DIQQET: Bu script mövcud DB-ni silub backup-dan bərpa edəcək!"
read -p "Davam etmek isteyirsen? (yes/no): " CONFIRM
if [ "$CONFIRM" != "yes" ]; then
    echo "Ləğv edildi."
    exit 0
fi

echo ""
echo "[1/3] Migrate edilir..."
python manage.py migrate --settings="$SETTINGS"
echo "      OK"

echo ""
echo "[2/3] DB backup-dan yüklənir..."
python manage.py loaddata fixtures/backup_db.json --settings="$SETTINGS"
echo "      OK"

echo ""
echo "[3/3] Media bərpa edilir..."
if [ -d "fixtures/backup_media" ]; then
    rm -rf media
    cp -r fixtures/backup_media media
    echo "      OK — media/ bərpa edildi"
else
    echo "      SKIP — fixtures/backup_media yoxdur"
fi

echo ""
echo "============================================"
echo " RESTORE TAMAMLANDI!"
echo "============================================"
