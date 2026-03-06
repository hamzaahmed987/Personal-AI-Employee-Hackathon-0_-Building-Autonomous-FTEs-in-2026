#!/bin/bash
# Qwen Code Orchestrator Runner
# This script invokes Qwen Code to process tasks in the AI Employee vault

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VAULT_PATH="${SCRIPT_DIR}/../AI_Employee_Vault"

echo "========================================"
echo "  AI Employee - Qwen Code Orchestrator"
echo "========================================"
echo ""
echo "Vault: ${VAULT_PATH}"
echo ""

# Run the orchestrator
python3 "${SCRIPT_DIR}/qwen_orchestrator.py" "${VAULT_PATH}"
