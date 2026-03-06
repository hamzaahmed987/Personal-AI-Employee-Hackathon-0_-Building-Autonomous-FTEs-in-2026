#!/bin/bash
# AI Employee - Master Start Script
# Starts all components of the AI Employee system

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VAULT_PATH="${SCRIPT_DIR}/../AI_Employee_Vault"
LOG_DIR="${SCRIPT_DIR}/../logs"

# Create log directory
mkdir -p "$LOG_DIR"

echo "========================================"
echo "  AI Employee - Bronze Tier"
echo "========================================"
echo ""
echo "Vault: ${VAULT_PATH}"
echo "Logs:  ${LOG_DIR}"
echo ""

# Check if watchdog is installed
if ! python3 -c "import watchdog" 2>/dev/null; then
    echo "⚠ Warning: watchdog not installed."
    echo "  Attempting to install..."
    
    # Try different installation methods
    if pip install --break-system-packages -q watchdog 2>/dev/null; then
        echo "  ✓ Installed with --break-system-packages"
    elif pip install --user watchdog 2>/dev/null; then
        echo "  ✓ Installed with --user flag"
    else
        echo ""
        echo "  Please run one of these commands:"
        echo "    pip install --break-system-packages watchdog"
        echo "    pip install --user watchdog"
        echo "    sudo apt install python3-watchdog"
        echo ""
        exit 1
    fi
fi

echo ""
echo "### Starting File System Watcher ###"
echo ""

# Start watcher in background
python3 "${SCRIPT_DIR}/filesystem_watcher.py" "${VAULT_PATH}" > "${LOG_DIR}/watcher.log" 2>&1 &
WATCHER_PID=$!

echo "✓ File Watcher started (PID: ${WATCHER_PID})"
echo "  Log file: ${LOG_DIR}/watcher.log"
echo ""

# Save PID for later stopping
echo "${WATCHER_PID}" > "${LOG_DIR}/watcher.pid"

echo "### Usage Instructions ###"
echo ""
echo "1. Drop files in: ${VAULT_PATH}/Inbox/"
echo "2. Watcher will create action items in: ${VAULT_PATH}/Needs_Action/"
echo "3. Run orchestrator to process:"
echo "   python3 ${SCRIPT_DIR}/qwen_orchestrator.py"
echo ""
echo "4. Process with Qwen Code using the generated prompt files"
echo ""
echo "### Commands ###"
echo ""
echo "  Check status:  ps aux | grep -E 'filesystem_watcher|qwen_orchestrator'"
echo "  Stop watcher:  bash ${SCRIPT_DIR}/stop-ai-employee.sh"
echo "  View logs:     tail -f ${LOG_DIR}/watcher.log"
echo ""
echo "========================================"
echo "  AI Employee is now running!"
echo "========================================"
