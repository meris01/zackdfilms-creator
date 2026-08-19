#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
One-Click Installer for Zack D. Films Creator Skill
Installs the skill into Antigravity, Claude, Cursor, or local workspace.
"""

import os
import shutil
import sys

def install():
    print("==================================================")
    print("   Zack D. Films Creator Skill - Installer")
    print("==================================================")
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    home_dir = os.path.expanduser("~")
    
    targets = [
        os.path.join(os.getcwd(), ".agents", "skills", "zackdfilms-creator"),
        os.path.join(home_dir, ".gemini", "antigravity", "skills", "zackdfilms-creator"),
        os.path.join(home_dir, ".agents", "skills", "zackdfilms-creator")
    ]
    
    installed_any = False
    for target in targets:
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            if os.path.exists(target):
                shutil.rmtree(target)
            shutil.copytree(current_dir, target, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
            print(f"[SUCCESS] Installed skill to: {target}")
            installed_any = True
        except Exception as e:
            print(f"[NOTE] Skipped target {target}: {e}")
            
    if installed_any:
        print("\nSkill successfully installed! AI agents can now automatically discover and use 'zackdfilms-creator'.")
        print("Test CLI: python scripts/generate_script.py --archetype medical")
    else:
        print("\nFailed to install to default paths. Please manually copy this folder into your .agents/skills/ directory.")

if __name__ == "__main__":
    install()
