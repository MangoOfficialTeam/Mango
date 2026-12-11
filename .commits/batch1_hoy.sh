#!/bin/bash
# Batch 1 — jueves 10 dic tarde — c13 a c23
set -e
DIR="/home/marcos/proyectos/Mango-PEL/.commits"
LOG="/tmp/mango-batch1.log"

run() {
    local script="$1" fecha="$2"
    local msg
    msg=$(grep "^# Commit" "$DIR/$script" | sed 's/# Commit [0-9]* — [0-9:]* — //')
    if git -C /home/marcos/proyectos/Mango-PEL log --format="%s" | grep -qxF "$msg"; then
        echo "[SKIP] Ya existe: $msg" | tee -a "$LOG"
        return 0
    fi
    echo "[RUN]  $script @ $fecha" | tee -a "$LOG"
    GIT_AUTHOR_DATE="$fecha" GIT_COMMITTER_DATE="$fecha" bash "$DIR/$script" >> "$LOG" 2>&1
    echo "[OK]   $script" | tee -a "$LOG"
}

echo "=== batch1 inicio $(date) ===" | tee -a "$LOG"

run c13_tests_despues.sh      "2026-12-10T15:22:00+0100"
run c14_eliminar_basico.sh    "2026-12-10T15:50:00+0100"
run c15_eliminar_completo.sh  "2026-12-10T16:18:00+0100"
run c16_tests_eliminar.sh     "2026-12-10T16:48:00+0100"
run c17_insertar_en.sh        "2026-12-10T17:18:00+0100"
run c18_indice_buscar.sh      "2026-12-10T17:50:00+0100"
run c19_tests_insertar_indice.sh "2026-12-10T18:22:00+0100"
run c20_pila.sh               "2026-12-10T18:55:00+0100"
run c21_cola.sh               "2026-12-10T19:18:00+0100"
run c22_tests_pila_cola.sh    "2026-12-10T19:40:00+0100"
run c23_algoritmos_insercion.sh "2026-12-10T20:05:00+0100"

echo "=== batch1 FIN $(date) ===" | tee -a "$LOG"
