#!/bin/bash
# Ejecuta un script de commit con fecha falsa, skipping si ya existe
# Uso: run_one.sh <script.sh> <fecha ISO>
set -e
SCRIPT="$1"
FECHA="$2"
DIR="/home/marcos/proyectos/Mango-PEL/.commits"
LOG="/tmp/mango-${SCRIPT%.sh}.log"

msg=$(grep 'git commit -m' "$DIR/$SCRIPT" | sed 's/.*git commit -m "//;s/"//')
if git -C /home/marcos/proyectos/Mango-PEL log --format="%s" | grep -qxF "$msg"; then
    echo "[SKIP] Ya existe: $msg" | tee -a "$LOG"
    exit 0
fi
echo "[RUN]  $(date) — $SCRIPT @ $FECHA" | tee -a "$LOG"
export GIT_AUTHOR_DATE="$FECHA"
export GIT_COMMITTER_DATE="$FECHA"
bash "$DIR/$SCRIPT" >> "$LOG" 2>&1
echo "[OK]   $(date) — $SCRIPT" | tee -a "$LOG"
