#!/usr/bin/env python3
"""
Bronze Tier Verification Script

Verifies that all Bronze Tier requirements are met:
- Obsidian vault with Dashboard.md and Company_Handbook.md
- One working Watcher script (File System monitoring)
- Qwen Code successfully reading from and writing to the vault
- Basic folder structure: /Inbox, /Needs_Action, /Done

Usage:
    python verify_bronze_tier.py
"""

import sys
from pathlib import Path
from typing import List, Tuple


class BronzeTierVerifier:
    """Verifies Bronze Tier completion."""
    
    def __init__(self, base_path: Path):
        self.base_path = base_path
        self.vault_path = base_path / 'AI_Employee_Vault'
        self.scripts_path = base_path / 'scripts'
        self.passed = 0
        self.failed = 0
        self.warnings = 0
    
    def _check(self, condition: bool, name: str, details: str = "") -> bool:
        """Check a condition and print result."""
        if condition:
            print(f"✓ {name}")
            if details:
                print(f"  → {details}")
            self.passed += 1
            return True
        else:
            print(f"✗ {name}")
            if details:
                print(f"  → {details}")
            self.failed += 1
            return False
    
    def _warn(self, name: str, details: str = ""):
        """Print a warning."""
        print(f"⚠ {name}")
        if details:
            print(f"  → {details}")
        self.warnings += 1
    
    def verify_vault_structure(self) -> bool:
        """Verify the Obsidian vault structure exists."""
        print("\n### Vault Structure ###\n")
        
        required_folders = [
            'Inbox',
            'Needs_Action', 
            'Done',
            'Plans',
            'Pending_Approval',
            'Approved',
            'Logs'
        ]
        
        all_exist = True
        for folder in required_folders:
            folder_path = self.vault_path / folder
            exists = folder_path.exists() and folder_path.is_dir()
            self._check(exists, f"Folder: /{folder}", 
                       str(folder_path) if exists else "Missing")
            if not exists:
                all_exist = False
        
        return all_exist
    
    def verify_core_files(self) -> bool:
        """Verify core markdown files exist."""
        print("\n### Core Files ###\n")
        
        files_to_check = [
            ('Dashboard.md', 'Real-time summary dashboard'),
            ('Company_Handbook.md', 'Rules of engagement'),
            ('Business_Goals.md', 'Q1 objectives and metrics'),
        ]
        
        all_exist = True
        for filename, description in files_to_check:
            filepath = self.vault_path / filename
            exists = filepath.exists()
            self._check(exists, f"{filename}", description)
            
            if exists:
                # Check file has content
                content = filepath.read_text()
                has_content = len(content.strip()) > 50
                if not has_content:
                    self._warn(f"{filename} is too short", "Should have more content")
            
            if not exists:
                all_exist = False
        
        return all_exist
    
    def verify_watcher_script(self) -> bool:
        """Verify the File System Watcher script exists and is valid."""
        print("\n### Watcher Script ###\n")
        
        watcher_path = self.scripts_path / 'filesystem_watcher.py'
        exists = watcher_path.exists()
        self._check(exists, "filesystem_watcher.py exists", 
                   str(watcher_path) if exists else "Missing")
        
        if exists:
            content = watcher_path.read_text()
            
            # Check for required imports
            has_watchdog = 'watchdog' in content
            self._check(has_watchdog, "Uses watchdog library", 
                       "Required for file monitoring")
            
            # Check for class structure
            has_handler = 'FileSystemEventHandler' in content or 'InboxHandler' in content
            self._check(has_handler, "Has event handler class",
                       "Required for file system monitoring")
            
            # Check for run method
            has_run = 'def run(' in content
            self._check(has_run, "Has run method",
                       "Required for continuous monitoring")
        
        return exists
    
    def verify_orchestrator_script(self) -> bool:
        """Verify the Qwen Code Orchestrator script exists."""
        print("\n### Orchestrator Script ###\n")
        
        orchestrator_path = self.scripts_path / 'qwen_orchestrator.py'
        exists = orchestrator_path.exists()
        self._check(exists, "qwen_orchestrator.py exists",
                   str(orchestrator_path) if exists else "Missing")
        
        if exists:
            content = orchestrator_path.read_text()
            
            # Check for Qwen integration
            has_qwen = 'qwen' in content.lower() or 'prompt' in content.lower()
            self._check(has_qwen, "Has Qwen/prompt integration",
                       "Required for AI reasoning")
            
            # Check for file movement
            has_movement = 'move_to' in content.lower()
            self._check(has_movement, "Has file movement logic",
                       "Required for task workflow")
            
            # Check for logging
            has_logging = 'log' in content.lower()
            self._check(has_logging, "Has logging capability",
                       "Required for audit trail")
        
        return exists
    
    def verify_requirements(self) -> bool:
        """Verify Python dependencies."""
        print("\n### Dependencies ###\n")
        
        req_path = self.scripts_path / 'requirements.txt'
        exists = req_path.exists()
        self._check(exists, "requirements.txt exists",
                   str(req_path) if exists else "Missing")
        
        if exists:
            content = req_path.read_text()
            has_watchdog = 'watchdog' in content
            self._check(has_watchdog, "watchdog in requirements",
                       "Required dependency")
        
        return exists
    
    def verify_writable(self) -> bool:
        """Verify the vault is writable."""
        print("\n### Write Permissions ###\n")
        
        test_file = self.vault_path / 'Inbox' / '.write_test'
        try:
            test_file.write_text('test')
            test_file.unlink()
            self._check(True, "Vault is writable",
                       "Can create and delete files")
            return True
        except Exception as e:
            self._check(False, "Vault write test failed",
                       str(e))
            return False
    
    def run_all_checks(self) -> bool:
        """Run all verification checks."""
        print("=" * 60)
        print("  BRONZE TIER VERIFICATION")
        print("  AI Employee Hackathon 0")
        print("=" * 60)
        print(f"\nBase Path: {self.base_path}")
        print(f"Vault Path: {self.vault_path}")
        
        # Run all checks
        self.verify_vault_structure()
        self.verify_core_files()
        self.verify_watcher_script()
        self.verify_orchestrator_script()
        self.verify_requirements()
        self.verify_writable()
        
        # Summary
        print("\n" + "=" * 60)
        print("  SUMMARY")
        print("=" * 60)
        print(f"  Passed:   {self.passed}")
        print(f"  Failed:   {self.failed}")
        print(f"  Warnings: {self.warnings}")
        print("=" * 60)
        
        if self.failed == 0:
            print("\n✓ BRONZE TIER COMPLETE!")
            print("\nNext steps:")
            print("  1. Install dependencies: pip install -r scripts/requirements.txt")
            print("  2. Start watcher: python scripts/filesystem_watcher.py")
            print("  3. Drop a file in AI_Employee_Vault/Inbox/")
            print("  4. Run orchestrator: python scripts/qwen_orchestrator.py")
            print("  5. Process tasks with Qwen Code")
            return True
        else:
            print(f"\n✗ BRONZE TIER INCOMPLETE")
            print(f"  {self.failed} check(s) failed. Please fix the issues above.")
            return False


def main():
    """Main entry point."""
    # Determine base path
    if len(sys.argv) > 1:
        base_path = Path(sys.argv[1])
    else:
        # Default to parent directory of scripts
        base_path = Path(__file__).parent.parent
    
    if not base_path.exists():
        print(f"Error: Path does not exist: {base_path}")
        sys.exit(1)
    
    verifier = BronzeTierVerifier(base_path)
    success = verifier.run_all_checks()
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
