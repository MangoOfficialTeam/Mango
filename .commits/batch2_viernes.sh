#!/bin/bash
# Batch 2 — viernes 11 dic mañana — c24 a c38
set -e
DIR="/home/marcos/proyectos/Mango-PEL/.commits"
LOG="/tmp/mango-batch2.log"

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

echo "=== batch2 inicio $(date) ===" | tee -a "$LOG"

run c24_busqueda_binaria.sh           "2026-12-11T09:08:00+0100"
run c25_tests_algoritmos.sh           "2026-12-11T09:28:00+0100"
run c26_recursivos_duracion.sh        "2026-12-11T09:52:00+0100"
run c27_canciones_de.sh               "2026-12-11T10:12:00+0100"
run c28_invertir.sh                   "2026-12-11T10:35:00+0100"
run c29_busqueda_binaria_rec.sh       "2026-12-11T10:52:00+0100"
run c30_mergesort.sh                  "2026-12-11T11:10:00+0100"
run c31_catalogo.sh                   "2026-12-11T11:28:00+0100"
run c32_reproductor_base.sh           "2026-12-11T11:42:00+0100"
run c33_main.sh                       "2026-12-11T11:55:00+0100"
run c34_tests_reproductor.sh          "2026-12-11T12:05:00+0100"
run c35_tests_recursivos.sh           "2026-12-11T12:12:00+0100"
run c36_tests_mergesort_rec.sh        "2026-12-11T12:18:00+0100"
run c37_anexoB.sh                     "2026-12-11T12:25:00+0100"
run c38_cleanup_local.sh              "2026-12-11T12:32:00+0100"

echo "=== batch2 FIN $(date) ===" | tee -a "$LOG"
