# AI Employee - Bronze Tier

A local-first, agent-driven personal AI employee built with Qwen Code and Obsidian.

## Quick Start

### 1. Install Dependencies

**Option A: System-wide (Ubuntu/Debian)**
```bash
# Use apt (recommended for your system)
sudo apt install python3-watchdog

# Or use pip with --break-system-packages flag
pip install --break-system-packages -r scripts/requirements.txt
```

**Option B: User-only (no sudo required)**
```bash
pip install --user -r scripts/requirements.txt
```

**Option C: Virtual Environment (isolated)**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements.txt
```

### 2. Start the File Watcher

```bash
# Easy way - use the start script
bash scripts/start-ai-employee.sh

# Or run directly
python3 scripts/filesystem_watcher.py
```

### 3. Drop Files in Inbox

Simply drop any file into `AI_Employee_Vault/Inbox/` and the watcher will automatically create an action item.

### 4. Run the Orchestrator

```bash
python3 scripts/qwen_orchestrator.py
```

### 5. Process with Qwen Code

The orchestrator creates a prompt file. Use it with Qwen Code:

```bash
qwen-code --prompt-file "AI_Employee_Vault/In_Progress/prompt_*.txt"
```

## Directory Structure

```
AI_Employee_Vault/
├── Dashboard.md           # Real-time summary
├── Company_Handbook.md    # Rules of engagement
├── Business_Goals.md      # Objectives and metrics
├── Inbox/                 # Raw incoming items
├── Needs_Action/          # Items requiring processing
├── In_Progress/           # Currently being worked on
├── Pending_Approval/      # Awaiting human approval
├── Approved/              # Ready for execution
├── Done/                  # Completed items
├── Plans/                 # Multi-step task plans
└── Logs/                  # Action logs
```

## Components

### File System Watcher (`scripts/filesystem_watcher.py`)

Monitors the Inbox folder for new files and creates action items in Needs_Action.

```bash
# Run continuously
python scripts/filesystem_watcher.py

# Or with custom vault path
python scripts/filesystem_watcher.py /path/to/vault
```

### Qwen Orchestrator (`scripts/qwen_orchestrator.py`)

Processes files in Needs_Action and prepares prompts for Qwen Code.

```bash
# Process once
python scripts/qwen_orchestrator.py

# Continuous monitoring
python scripts/qwen_orchestrator.py --continuous --interval 60
```

### Verification Script (`scripts/verify_bronze_tier.py`)

Verifies Bronze Tier completion.

```bash
python scripts/verify_bronze_tier.py
```

## Workflow

1. **Perception**: File Watcher detects new files in Inbox
2. **Reasoning**: Orchestrator creates prompts for Qwen Code
3. **Action**: Qwen Code processes tasks and updates vault
4. **Memory**: All actions logged in Obsidian markdown files

## Bronze Tier Deliverables

- [x] Obsidian vault with Dashboard.md and Company_Handbook.md
- [x] One working Watcher script (File System monitoring)
- [x] Qwen Code integration for reading/writing to vault
- [x] Basic folder structure: /Inbox, /Needs_Action, /Done
- [x] All AI functionality implemented as Agent Skills

## Next Steps (Silver Tier)

- Add Gmail Watcher
- Add WhatsApp Watcher
- Create MCP server for email sending
- Implement human-in-the-loop approval workflow
- Add scheduling via cron

## Troubleshooting

### Watcher not detecting files

- Ensure the Inbox folder exists
- Check file permissions
- Verify watchdog is installed: `pip install watchdog`

### Orchestrator finds no files

- Files must be in `Needs_Action/`, not `Inbox/`
- The watcher automatically moves files from Inbox to Needs_Action

### Dashboard not updating

- Check write permissions on Dashboard.md
- Verify the vault path is correct

## License

MIT License - Built for Panaversity Hackathon 0
