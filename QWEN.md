# Personal AI Employee Hackathon 0

## Project Overview

This is a **hackathon project** for building a "Digital FTE" (Full-Time Equivalent) — an autonomous AI employee that manages personal and business affairs 24/7. The architecture is **local-first** and **agent-driven**, using:

- **The Brain**: Qwen Code as the reasoning engine (adapted from Claude Code)
- **The Memory/GUI**: Obsidian (local Markdown) as the dashboard
- **The Senses**: Python "Watcher" scripts that monitor Gmail, WhatsApp, and filesystems
- **The Hands**: MCP (Model Context Protocol) servers for external actions (email, browser automation, payments)

The project moves beyond "prompt engineering" into "agent engineering" — creating an autonomous agent that proactively manages tasks without waiting for user input.

## ✅ Bronze Tier Status: COMPLETE

All 21 verification checks passed. The Bronze Tier implementation includes:

- Obsidian vault with Dashboard.md, Company_Handbook.md, Business_Goals.md
- File System Watcher script (watchdog-based)
- Qwen Code Orchestrator for task processing
- Complete folder structure: /Inbox, /Needs_Action, /Done, /Plans, /Pending_Approval, /Approved, /Logs
- Start/Stop scripts for easy management
- Verification script for testing completion

## Quick Start

```bash
# 1. Install dependencies
pip install -r scripts/requirements.txt

# 2. Start the AI Employee
bash scripts/start-ai-employee.sh

# 3. Drop a file in the Inbox
echo "Test task" > AI_Employee_Vault/Inbox/my_task.md

# 4. Run the orchestrator
python3 scripts/qwen_orchestrator.py

# 5. Process with Qwen Code using the generated prompt file
```

## Directory Structure

```
hackathon--0/
├── Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md  # Main hackathon blueprint
├── skills-lock.json          # Skill dependencies lock file
├── AI_Employee_Vault/        # Obsidian vault (created)
│   ├── Dashboard.md
│   ├── Company_Handbook.md
│   ├── Business_Goals.md
│   ├── Inbox/
│   ├── Needs_Action/
│   ├── Done/
│   ├── Plans/
│   ├── Pending_Approval/
│   ├── Approved/
│   ├── Logs/
│   └── README.md
├── scripts/                  # Automation scripts (created)
│   ├── filesystem_watcher.py # File System Watcher
│   ├── qwen_orchestrator.py  # Qwen Code Orchestrator
│   ├── verify_bronze_tier.py # Bronze Tier verification
│   ├── start-ai-employee.sh  # Master start script
│   ├── stop-ai-employee.sh   # Stop all components
│   └── requirements.txt      # Python dependencies
├── .qwen/
│   └── skills/
│       └── browsing-with-playwright/  # Browser automation skill
│           ├── SKILL.md               # Playwright MCP usage documentation
│           ├── references/
│           │   └── playwright-tools.md
│           └── scripts/
│               ├── mcp-client.py      # MCP client for tool calls
│               ├── start-server.sh    # Start Playwright MCP server
│               ├── stop-server.sh     # Stop Playwright MCP server
│               └── verify.py          # Server health check
└── QWEN.md                   # This file
```

## Key Concepts

### Architecture Layers

| Layer | Component | Purpose |
|-------|-----------|---------|
| **Perception** | Python Watchers | Monitor Gmail, WhatsApp, filesystems for triggers |
| **Reasoning** | Qwen Code | Read tasks, create plans, make decisions |
| **Action** | MCP Servers | Send emails, automate browser, process payments |
| **Memory** | Obsidian Vault | Dashboard.md, Company_Handbook.md, task tracking |

### Watcher Pattern

Lightweight Python scripts run continuously, monitoring inputs and creating `.md` files in `/Needs_Action` folder for Qwen Code to process.

### Ralph Wiggum Loop

A Stop hook pattern that keeps Qwen Code working autonomously until a task is complete. Intercepts exit and re-injects the prompt if the task isn't done.

### Human-in-the-Loop (HITL)

For sensitive actions (payments, sending messages), Qwen Code writes an approval request file. The user must move it to `/Approved` before the action executes.

## Building and Running

### Prerequisites

| Component | Version | Purpose |
|-----------|---------|---------|
| Qwen Code | Latest | Primary reasoning engine |
| Obsidian | v1.10.6+ | Knowledge base & dashboard |
| Python | 3.10+ | Sentinel scripts & orchestration |
| Node.js | v18+ LTS | MCP servers & automation |
| GitHub Desktop | Latest | Version control for vault |

### Setup Commands

```bash
# 1. Install Python dependencies
pip install -r scripts/requirements.txt

# 2. Start the AI Employee
bash scripts/start-ai-employee.sh

# 3. Drop a file in the Inbox
echo "Test task" > AI_Employee_Vault/Inbox/my_task.md

# 4. Run the orchestrator
python3 scripts/qwen_orchestrator.py

# 5. Process with Qwen Code using the generated prompt file
```

### Obsidian Vault Structure

The vault is already created at `AI_Employee_Vault/` with:

```
Vault/
├── Dashboard.md           # Real-time summary
├── Company_Handbook.md    # Rules of engagement
├── Business_Goals.md      # Q1 objectives & metrics
├── README.md              # Usage instructions
├── Inbox/                 # Raw incoming items
├── Needs_Action/          # Items requiring processing
├── In_Progress/           # Currently being worked on
├── Pending_Approval/      # Awaiting human approval
├── Approved/              # Ready to execute
├── Done/                  # Completed tasks
├── Plans/                 # Multi-step task plans
└── Logs/                  # Action logs
```

## Scripts Reference

### File System Watcher (`filesystem_watcher.py`)

Monitors the Inbox folder for new files and creates action items in Needs_Action.

```bash
# Run continuously in background
python3 scripts/filesystem_watcher.py

# Or with custom vault path
python3 scripts/filesystem_watcher.py /path/to/vault
```

### Qwen Orchestrator (`qwen_orchestrator.py`)

Processes files in Needs_Action and prepares prompts for Qwen Code.

```bash
# Process once
python3 scripts/qwen_orchestrator.py

# Continuous monitoring
python3 scripts/qwen_orchestrator.py --continuous --interval 60
```

### Verification Script (`verify_bronze_tier.py`)

Verifies Bronze Tier completion (21 checks).

```bash
python3 scripts/verify_bronze_tier.py
```

### Master Scripts

```bash
# Start all components
bash scripts/start-ai-employee.sh

# Stop all components
bash scripts/stop-ai-employee.sh
```

## Development Conventions

### Agent Skills

All AI functionality should be implemented as [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview). Use Qwen Code to convert functionality into reusable skills.

### File Naming Conventions

- Action files: `TYPE_Description_YYYY-MM-DD.md`
- Approval requests: `APPROVAL_REQUIRED_Action_Description.md`
- Briefings: `YYYY-MM-DD_Day_Briefing.md`
- Plans: `Plan_ProjectName.md`

### YAML Frontmatter Schema

All markdown files should include structured metadata:

```yaml
---
type: email|whatsapp|payment|task|approval_request
from: Sender Name
subject: Subject Line
received: 2026-01-07T10:30:00Z
priority: high|medium|low
status: pending|in_progress|approved|completed
---
```

### Claim-by-Move Rule

First agent to move an item from `/Needs_Action` to `/In_Progress/<agent>/` owns it. Other agents must ignore it.

## Hackathon Tiers

| Tier | Time | Deliverables |
|------|------|--------------|
| **Bronze** ✅ | 8-12h | Obsidian vault, 1 Watcher, Qwen reading/writing - **COMPLETE** |
| **Silver** | 20-30h | 2+ Watchers, Plan.md generation, 1 MCP server, HITL workflow |
| **Gold** | 40+h | Full integration, Odoo accounting, multiple MCPs, Ralph Wiggum loop |
| **Platinum** | 60+h | Cloud deployment, Cloud/Local split, Odoo on VM, A2A messaging |

## Testing Practices

1. **Watcher Verification**: Each watcher should log its activity and handle errors gracefully
2. **MCP Server Health**: Run `verify.py` before browser automation tasks
3. **Approval Workflow**: Test HITL with non-sensitive actions first
4. **Ralph Loop**: Test with simple multi-step tasks before complex workflows

## Resources

- **Main Blueprint**: `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`
- **Playwright Skill**: `.qwen/skills/browsing-with-playwright/SKILL.md`
- **Ralph Wiggum Pattern**: https://github.com/anthropics/claude-code/tree/main/.claude/plugins/ralph-wiggum
- **Wednesday Research Meeting**: Zoom link in main document (10:00 PM, starting Jan 7th, 2026)

## Security Notes

- **Never commit secrets**: `.env`, tokens, WhatsApp sessions, banking credentials
- **Vault sync**: Only sync markdown/state files, never credentials
- **Cloud/Local split**: Cloud drafts only; Local executes sensitive actions

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Watcher not detecting files | Ensure Inbox folder exists, check file permissions |
| Orchestrator finds no files | Files must be in `Needs_Action/`, not `Inbox/` |
| Dashboard not updating | Check write permissions on Dashboard.md |
| Watcher crashes | Check logs folder, restart with `start-ai-employee.sh` |
