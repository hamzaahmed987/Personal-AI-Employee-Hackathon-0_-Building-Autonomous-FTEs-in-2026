#!/usr/bin/env python3
"""
File System Watcher for AI Employee

Monitors the Inbox folder for new files and creates action items in Needs_Action.
This is the "Perception Layer" of the AI Employee architecture.

Usage:
    python filesystem_watcher.py /path/to/vault
"""

import os
import sys
import time
import logging
import hashlib
from pathlib import Path
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileCreatedEvent

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('FileSystemWatcher')


class InboxHandler(FileSystemEventHandler):
    """Handles file creation events in the Inbox folder."""
    
    def __init__(self, vault_path: Path):
        self.vault_path = vault_path
        self.needs_action = vault_path / 'Needs_Action'
        self.processed_files = set()
        
        # Ensure Needs_Action folder exists
        self.needs_action.mkdir(parents=True, exist_ok=True)
        
    def _get_file_hash(self, filepath: Path) -> str:
        """Generate a unique hash for a file."""
        try:
            content = filepath.read_bytes()
            return hashlib.md5(content).hexdigest()[:8]
        except Exception:
            return datetime.now().strftime('%Y%m%d%H%M%S')
    
    def _create_action_file(self, source: Path) -> Path:
        """Create a markdown action file in Needs_Action folder and move original."""
        file_hash = self._get_file_hash(source)
        timestamp = datetime.now().strftime('%Y-%m-%d_%H%M%S')

        # Create unique filename
        action_filename = f"FILE_{source.stem}_{timestamp}.md"
        action_path = self.needs_action / action_filename

        # Get file metadata
        try:
            stat = source.stat()
            file_size = stat.st_size
        except Exception:
            file_size = 0

        # Read original content if it's a markdown file
        original_content = ""
        is_markdown = source.suffix.lower() in ['.md', '.markdown', '.txt']
        if is_markdown:
            try:
                original_content = source.read_text()
            except Exception:
                pass

        # Create action file content
        if is_markdown and original_content:
            # Merge original content with action metadata
            content = f"""---
type: file_drop
original_name: {source.name}
source_path: {source.absolute()}
size: {file_size}
received: {datetime.now().isoformat()}
priority: medium
status: pending
---

# File Dropped for Processing

**Original File:** `{source.name}`

**Description:**
A new file was dropped in the Inbox. Please process this file according to the Company Handbook rules.

## Original Content

{original_content}

## Suggested Actions
- [ ] Review file contents
- [ ] Categorize the file
- [ ] Take appropriate action
- [ ] Move to /Done when complete

## Notes
*Add your analysis and actions here*

"""
        else:
            content = f"""---
type: file_drop
original_name: {source.name}
source_path: {source.absolute()}
size: {file_size}
received: {datetime.now().isoformat()}
priority: medium
status: pending
---

# File Dropped for Processing

**Original File:** `{source.name}`

**Description:**
A new file was dropped in the Inbox. Please process this file according to the Company Handbook rules.

## Suggested Actions
- [ ] Review file contents
- [ ] Categorize the file
- [ ] Take appropriate action
- [ ] Move to /Done when complete

## Notes
*Add your analysis and actions here*

"""

        action_path.write_text(content)
        logger.info(f"Created action file: {action_path}")

        # Move original file to Needs_Action (with backup prefix)
        if source.exists():
            backup_name = f"ORIGINAL_{source.name}"
            backup_path = self.needs_action / backup_name
            try:
                source.rename(backup_path)
                logger.info(f"Moved original file to: {backup_path}")
            except Exception as e:
                logger.warning(f"Could not move original file: {e}")

        return action_path
    
    def on_created(self, event):
        """Handle file creation events."""
        if event.is_directory:
            return
        
        source = Path(event.src_path)
        
        # Skip hidden files and already processed files
        if source.name.startswith('.'):
            return
        
        # Generate unique ID for this file
        file_id = f"{source.name}_{source.stat().st_mtime}"
        if file_id in self.processed_files:
            return
        
        logger.info(f"New file detected: {source.name}")
        
        try:
            # Small delay to ensure file is fully written
            time.sleep(0.5)
            
            # Create action file
            self._create_action_file(source)
            
            # Mark as processed
            self.processed_files.add(file_id)
            
        except Exception as e:
            logger.error(f"Error processing file {source.name}: {e}")


class FileSystemWatcher:
    """Main watcher class that runs the observer."""
    
    def __init__(self, vault_path: str, check_interval: int = 60):
        self.vault_path = Path(vault_path).absolute()
        self.inbox_path = self.vault_path / 'Inbox'
        self.check_interval = check_interval
        
        # Ensure Inbox folder exists
        self.inbox_path.mkdir(parents=True, exist_ok=True)
        
    def run(self):
        """Start the file system watcher."""
        logger.info(f"Starting FileSystemWatcher for: {self.vault_path}")
        logger.info(f"Monitoring Inbox: {self.inbox_path}")
        
        event_handler = InboxHandler(self.vault_path)
        observer = Observer()
        observer.schedule(event_handler, str(self.inbox_path), recursive=False)
        observer.start()
        
        logger.info("Watcher is now running. Press Ctrl+C to stop.")
        
        try:
            while True:
                time.sleep(self.check_interval)
        except KeyboardInterrupt:
            logger.info("Stopping watcher...")
            observer.stop()
        
        observer.join()
        logger.info("Watcher stopped.")


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        # Default to AI_Employee_Vault in current directory
        vault_path = Path(__file__).parent.parent / 'AI_Employee_Vault'
    else:
        vault_path = Path(sys.argv[1])
    
    if not vault_path.exists():
        logger.error(f"Vault path does not exist: {vault_path}")
        sys.exit(1)
    
    watcher = FileSystemWatcher(str(vault_path))
    watcher.run()


if __name__ == '__main__':
    main()
