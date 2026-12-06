#!/bin/bash
# ═══════════════════════════════════════════════════════════
#  Referans — Server Backup Script (Linux)
#  İstifadə: bash backup.sh
#  Server: /var/www/Referans
# ═══════════════════════════════════════════════════════════

set -e  # Xəta olarsa dayan

PROJECT_DIR="/var/www/Referans"
SETTINGS="config.settings.prod"
DATE=$(date +"%Y-%m-%d_%H-%M")

cd "$PROJECT_DIR"
source venv/bin/activate

echo ""
echo "[1/3] DB dump edilir..."
python manage.py dumpdata core home about products team career contact \
  --indent 2 \
  --exclude auth.permission \
  --exclude contenttypes \
  --settings="$SETTINGS" \
  -o fixtures/backup_db.json
echo "      OK — fixtures/backup_db.json"

echo ""
echo "[2/3] Media backup edilir..."
rm -rf fixtures/backup_media
cp -r media fixtures/backup_media
echo "      OK — fixtures/backup_media/"

echo ""
echo "[3/3] Tarixli arxiv yaradılır..."
mkdir -p fixtures/archive
cp fixtures/backup_db.json "fixtures/archive/db_$DATE.json"
echo "      OK — fixtures/archive/db_$DATE.json"

echo ""
echo "============================================"
echo " BACKUP TAMAMLANDI: $DATE"
echo "============================================"
