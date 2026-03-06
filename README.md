# AI Employee - Personal AI FTE

A local-first, autonomous AI employee built with Qwen Code and Obsidian. This project implements a "Digital FTE" (Full-Time Equivalent) that proactively manages personal and business affairs 24/7.

## 🏆 Status: Bronze Tier Complete

✅ All 21 verification checks passed

## 🚀 Quick Start

### Install Dependencies

```bash
# Ubuntu/Debian (recommended)
sudo apt install python3-watchdog

# Or with pip
pip install --break-system-packages watchdog
```

### Run

```bash
# Start the AI Employee
bash scripts/start-ai-employee.sh

# Drop a file in the Inbox
echo "My task" > AI_Employee_Vault/Inbox/task.md

# Process with orchestrator
python3 scripts/qwen_orchestrator.py
```

## 📁 Project Structure

```
├── AI_Employee_Vault/       # Obsidian vault
│   ├── Dashboard.md         # Real-time summary
│   ├── Company_Handbook.md  # Rules of engagement
│   ├── Business_Goals.md    # Objectives
│   ├── Inbox/               # Drop files here
│   ├── Needs_Action/        # Pending tasks
│   ├── Done/                # Completed tasks
│   └── Logs/                # Action logs
├── scripts/
│   ├── filesystem_watcher.py  # File monitor
│   ├── qwen_orchestrator.py   # Task processor
│   ├── verify_bronze_tier.py  # Verification
│   └── start-ai-employee.sh   # Start script
└── QWEN.md                    # Full documentation
```

## 🎯 Hackathon Tiers

| Tier | Status | Description |
|------|--------|-------------|
| Bronze | ✅ Complete | Vault, File Watcher, Qwen integration |
| Silver | ⏳ Pending | Gmail/WhatsApp watchers, MCP servers |
| Gold | ⏳ Pending | Odoo integration, full automation |
| Platinum | ⏳ Pending | Cloud deployment, A2A messaging |

## 📖 Documentation

- **Full Guide:** See `QWEN.md`
- **Vault Usage:** See `AI_Employee_Vault/README.md`
- **Hackathon Blueprint:** See `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`

## 🛡️ Security

- Local-first architecture (data stays on your machine)
- Human-in-the-loop for sensitive actions
- No credentials stored in vault
- Full audit logging

## 📄 License

MIT License - Built for Panaversity Hackathon 0
