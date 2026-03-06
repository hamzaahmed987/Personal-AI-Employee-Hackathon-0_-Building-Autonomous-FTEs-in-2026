#!/usr/bin/env python3
"""
Qwen Code Orchestrator for AI Employee

This script processes files in the Needs_Action folder using Qwen Code.
It reads pending items, invokes Qwen Code for reasoning, and manages task completion.

Usage:
    python qwen_orchestrator.py /path/to/vault
    python qwen_orchestrator.py  # Uses default AI_Employee_Vault
"""

import os
import sys
import subprocess
import logging
import json
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('QwenOrchestrator')


class QwenOrchestrator:
    """Orchestrates Qwen Code to process tasks in the vault."""
    
    def __init__(self, vault_path: Path):
        self.vault_path = vault_path
        self.needs_action = vault_path / 'Needs_Action'
        self.in_progress = vault_path / 'In_Progress'
        self.done = vault_path / 'Done'
        self.plans = vault_path / 'Plans'
        self.pending_approval = vault_path / 'Pending_Approval'
        self.logs = vault_path / 'Logs'
        self.dashboard = vault_path / 'Dashboard.md'
        
        # Ensure all folders exist
        for folder in [self.in_progress, self.done, self.plans, 
                       self.pending_approval, self.logs]:
            folder.mkdir(parents=True, exist_ok=True)
    
    def _get_pending_files(self) -> List[Path]:
        """Get all .md files in Needs_Action folder."""
        if not self.needs_action.exists():
            return []
        
        files = list(self.needs_action.glob('*.md'))
        return sorted(files, key=lambda f: f.stat().st_mtime)
    
    def _move_to_in_progress(self, filepath: Path) -> Path:
        """Move a file to In_Progress folder."""
        dest = self.in_progress / filepath.name
        dest.write_text(filepath.read_text())
        filepath.unlink()
        logger.info(f"Moved {filepath.name} to In_Progress")
        return dest
    
    def _move_to_done(self, filepath: Path) -> None:
        """Move a file to Done folder with completion timestamp."""
        # Add completion metadata
        content = filepath.read_text()
        if '---' in content:
            parts = content.split('---', 2)
            if len(parts) >= 3:
                frontmatter = parts[1]
                body = parts[2]
                # Add completed timestamp
                if 'completed:' not in frontmatter:
                    frontmatter += f"\ncompleted: {datetime.now().isoformat()}"
                content = f"---{frontmatter}---{body}"
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        dest = self.done / f"{timestamp}_{filepath.name}"
        dest.write_text(content)
        filepath.unlink()
        logger.info(f"Moved {filepath.name} to Done")
    
    def _log_action(self, action_type: str, details: Dict) -> None:
        """Log an action to the logs folder."""
        today = datetime.now().strftime('%Y-%m-%d')
        log_file = self.logs / f"{today}.jsonl"
        
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "action_type": action_type,
            "actor": "qwen_orchestrator",
            **details
        }
        
        with open(log_file, 'a') as f:
            f.write(json.dumps(log_entry) + '\n')
    
    def _update_dashboard(self, stats: Dict) -> None:
        """Update the Dashboard.md with current stats."""
        if not self.dashboard.exists():
            return
        
        content = self.dashboard.read_text()
        
        # Count items in each folder
        needs_action_count = len(list(self.needs_action.glob('*.md')))
        in_progress_count = len(list(self.in_progress.glob('*.md')))
        pending_approval_count = len(list(self.pending_approval.glob('*.md')))
        done_today = len([f for f in self.done.glob('*.md') 
                         if datetime.now().strftime('%Y%m%d') in f.name])
        
        # Update stats section (simple replacement)
        new_stats = f"""| Metric | Value |
|--------|-------|
| Pending Tasks | {needs_action_count} |
| In Progress | {in_progress_count} |
| Awaiting Approval | {pending_approval_count} |
| Completed Today | {done_today} |"""
        
        # Find and replace the stats table
        if '| Metric | Value |' in content:
            lines = content.split('\n')
            new_lines = []
            in_stats = False
            stats_ended = False
            
            for line in lines:
                if '| Metric | Value |' in line:
                    in_stats = True
                    new_lines.append(new_stats.split('\n')[0])
                    continue
                elif in_stats and line.startswith('|---'):
                    stats_ended = True
                    # Add rest of new_stats
                    new_lines.extend(new_stats.split('\n')[1:])
                    in_stats = False
                    continue
                elif in_stats and not stats_ended:
                    continue
                else:
                    new_lines.append(line)
            
            content = '\n'.join(new_lines)
        
        # Update system status
        content = content.replace(
            '| Orchestrator | ⚪ Not Running |',
            '| Orchestrator | 🟢 Running |'
        )
        content = content.replace(
            '| Last Run | N/A |',
            f'| Last Run | {datetime.now().strftime("%Y-%m-%d %H:%M")} |'
        )
        
        self.dashboard.write_text(content)
        logger.info("Dashboard updated")
    
    def _build_qwen_prompt(self, action_file: Path, handbook_content: str) -> str:
        """Build the prompt for Qwen Code."""
        action_content = action_file.read_text()
        
        prompt = f"""You are an AI Employee assistant. Your task is to process items in the Obsidian vault.

## Context

You are working with an Obsidian vault that has the following structure:
- /Inbox - Raw incoming items
- /Needs_Action - Items requiring processing (where this file came from)
- /In_Progress - Items currently being worked on
- /Pending_Approval - Items awaiting human approval
- /Approved - Items ready for execution
- /Done - Completed items
- /Plans - Multi-step task plans
- /Logs - Action logs

## Company Handbook Rules

{handbook_content[:2000]}  # Truncate to avoid token limits

## Task

Process the following action file:

---
{action_content}
---

## Your Tasks

1. **Analyze** the action file and understand what needs to be done
2. **Create a plan** if this is a multi-step task (save to /Plans)
3. **Take appropriate actions** based on the Company Handbook rules
4. **Request approval** for sensitive actions (payments > $100, unknown contacts, etc.)
5. **Update the Dashboard.md** with progress
6. **Move the file** to the appropriate folder:
   - /Done if complete
   - /Pending_Approval if human approval needed
   - /In_Progress if more work needed

## Output Format

Provide your response in this format:

### Analysis
[Your understanding of the task]

### Actions Taken
[List of actions you performed]

### Next Steps
[What needs to happen next]

### File Movement
[Where you're moving the file and why]

Remember: Always follow the Company Handbook rules and flag anything requiring human approval."""

        return prompt
    
    def process_file(self, filepath: Path) -> bool:
        """Process a single file using Qwen Code."""
        logger.info(f"Processing file: {filepath.name}")
        
        try:
            # Move to In_Progress
            in_progress_file = self._move_to_in_progress(filepath)
            
            # Load Company Handbook
            handbook_path = self.vault_path / 'Company_Handbook.md'
            handbook_content = ""
            if handbook_path.exists():
                handbook_content = handbook_path.read_text()
            
            # Build prompt
            prompt = self._build_qwen_prompt(in_progress_file, handbook_content)
            
            # Save prompt to a temp file for Qwen
            prompt_file = self.vault_path / 'In_Progress' / f'prompt_{filepath.stem}.txt'
            prompt_file.write_text(prompt)
            
            logger.info(f"Prompt saved to: {prompt_file}")
            
            # Log the action
            self._log_action('process_file', {
                'file': filepath.name,
                'prompt_file': str(prompt_file)
            })
            
            # Update dashboard
            self._update_dashboard({})
            
            print(f"\n{'='*60}")
            print(f"FILE READY FOR PROCESSING: {in_progress_file.name}")
            print(f"{'='*60}")
            print(f"\nPrompt file created: {prompt_file}")
            print("\nTo process this file with Qwen Code, run:")
            print(f"  qwen-code --prompt-file \"{prompt_file}\"")
            print("\nOr manually review and move the file to appropriate folder.")
            print(f"{'='*60}\n")
            
            return True
            
        except Exception as e:
            logger.error(f"Error processing file {filepath.name}: {e}")
            self._log_action('error', {
                'file': filepath.name if filepath else 'unknown',
                'error': str(e)
            })
            return False
    
    def run_once(self) -> int:
        """Process all pending files once. Returns number of files processed."""
        pending_files = self._get_pending_files()
        
        if not pending_files:
            logger.info("No pending files to process")
            return 0
        
        logger.info(f"Found {len(pending_files)} pending file(s)")
        
        processed = 0
        for filepath in pending_files:
            if self.process_file(filepath):
                processed += 1
        
        return processed
    
    def run_continuous(self, interval: int = 60) -> None:
        """Continuously monitor and process files."""
        logger.info(f"Starting continuous monitoring (interval: {interval}s)")
        
        try:
            while True:
                self.run_once()
                time.sleep(interval)
        except KeyboardInterrupt:
            logger.info("Stopping continuous monitoring")


def main():
    """Main entry point."""
    import time  # Import here to avoid issues
    
    if len(sys.argv) < 2:
        # Default to AI_Employee_Vault in current directory
        vault_path = Path(__file__).parent.parent / 'AI_Employee_Vault'
    else:
        vault_path = Path(sys.argv[1])
    
    if not vault_path.exists():
        logger.error(f"Vault path does not exist: {vault_path}")
        sys.exit(1)
    
    orchestrator = QwenOrchestrator(vault_path)
    
    # Check for continuous mode
    if '--continuous' in sys.argv:
        interval = 60
        if '--interval' in sys.argv:
            try:
                idx = sys.argv.index('--interval')
                interval = int(sys.argv[idx + 1])
            except (IndexError, ValueError):
                pass
        orchestrator.run_continuous(interval)
    else:
        # Run once
        processed = orchestrator.run_once()
        logger.info(f"Processed {processed} file(s)")
        
        if processed == 0:
            print("\nNo files to process in Needs_Action folder.")
            print("Drop a file in the Inbox folder or run the filesystem_watcher.py")


if __name__ == '__main__':
    main()
