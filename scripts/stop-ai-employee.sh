#!/bin/bash
# AI Employee - Stop Script
# Stops all running components

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="${SCRIPT_DIR}/../logs"

echo "========================================"
echo "  Stopping AI Employee"
echo "========================================"
echo ""

# Stop watcher
if [ -f "${LOG_DIR}/watcher.pid" ]; then
    WATCHER_PID=$(cat "${LOG_DIR}/watcher.pid")
    if kill -0 "${WATCHER_PID}" 2>/dev/null; then
        echo "Stopping File Watcher (PID: ${WATCHER_PID})..."
        kill "${WATCHER_PID}"
        sleep 1
        if kill -0 "${WATCHER_PID}" 2>/dev/null; then
            kill -9 "${WATCHER_PID}"
        fi
        echo "✓ File Watcher stopped"
    else
        echo "⚠ File Watcher not running"
    fi
    rm -f "${LOG_DIR}/watcher.pid"
else
    echo "⚠ No watcher PID file found"
fi

# Kill any remaining watcher processes
pkill -f "filesystem_watcher.py" 2>/dev/null && echo "✓ Cleaned up watcher processes"
pkill -f "qwen_orchestrator.py" 2>/dev/null && echo "✓ Cleaned up orchestrator processes"

echo ""
echo "========================================"
echo "  AI Employee stopped"
echo "========================================"
