#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zack D. Films Script & 3D Storyboard Prompt Generator CLI
"""

import argparse
import sys
import json
import re

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ARCHETYPES = {
    "medical": {
        "name": "Medical & Biological Oddity",
        "target_words": 105,
        "target_duration": 38,
        "structure": [
            "Phase 1 (Hook): Extreme biological failure or bodily event mid-action.",
            "Phase 2 (Pivot): 'You see...' context on anatomy or internal condition.",
            "Phase 3 (Escalation): Mechanical cause-and-effect chain inside the body.",
            "Phase 4 (Climax): Breaking point, surgery, or rare medical consequence.",
            "Phase 5 (Loop): Ironic or fascinating aftermath looping back to start."
        ]
    },
    "lifehack": {
        "name": "Mechanical & Engineering Lifehack",
        "target_words": 85,
        "target_duration": 32,
        "structure": [
            "Phase 1 (Hook): Common frustrating problem & failure of standard method.",
            "Phase 2 (Pivot): 'Instead...' introduce unexpected tool/action.",
            "Phase 3 (Escalation): 'You see...' reveal hidden internal notch/mechanism.",
            "Phase 4 (Climax): Step-by-step physical motion causing mechanical reaction.",
            "Phase 5 (Loop): Perfect satisfying result solving the problem."
        ]
    },
    "crime": {
        "name": "True Crime & Survival Story",
        "target_words": 115,
        "target_duration": 42,
        "structure": [
            "Phase 1 (Hook): Subject trapped in extreme high-stakes setting.",
            "Phase 2 (Pivot): 'You see...' historical grudge or motive.",
            "Phase 3 (Escalation): Step-by-step execution of scheme or survival trick.",
            "Phase 4 (Climax): Critical fatal oversight or dramatic reveal.",
            "Phase 5 (Loop): Ironic arrest, death, or chilling closing realization."
        ]
    },
    "psychology": {
        "name": "Psychological Paradox & Thought Experiment",
        "target_words": 110,
        "target_duration": 40,
        "structure": [
            "Phase 1 (Hook): 'Imagine...' bizarre riddle or impossible choice.",
            "Phase 2 (Pivot): Natural human reaction leading to failure/paralysis.",
            "Phase 3 (Escalation): 'You see...' psychological mechanism explaining the trap.",
            "Phase 4 (Climax): Counter-intuitive catastrophe or eye-opening contrast.",
            "Phase 5 (Loop): Mind-shifting moral punchline inviting re-examination."
        ]
    },
    "myth": {
        "name": "Counter-Intuitive Science & Everyday Myth",
        "target_words": 80,
        "target_duration": 30,
        "structure": [
            "Phase 1 (Hook): Product/Action introduced with big expectation.",
            "Phase 2 (Pivot): Immediate failure and unexpected rejection.",
            "Phase 3 (Escalation): 'You see...' reveal the bizarre reason or science.",
            "Phase 4 (Climax): The hidden truth in plain English.",
            "Phase 5 (Loop): Ironic final outcome."
        ]
    }
}

def analyze_script(text):
    words = text.split()
    word_count = len(words)
    estimated_duration = round(word_count / 2.72, 1)
    sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
    
    has_you_see = bool(re.search(r'\b(you see|now|instead)\b', text, re.IGNORECASE))
    has_visceral = bool(re.search(r'\b(burst|implod|shatter|crush|snap|zapped|bleed|chok|trap|collapse|cooked)\b', text, re.IGNORECASE))
    
    score = 50
    if 80 <= word_count <= 120:
        score += 20
    elif 65 <= word_count <= 135:
        score += 10
        
    if has_you_see:
        score += 15
    if has_visceral:
        score += 15
        
    return {
        "word_count": word_count,
        "estimated_duration_sec": estimated_duration,
        "sentences_count": len(sentences),
        "estimated_retention_score": min(score, 100),
        "sentences": sentences
    }

def main():
    parser = argparse.ArgumentParser(description="Zack D. Films Script Generator & Linter")
    parser.add_argument("--archetype", choices=list(ARCHETYPES.keys()), default="medical", help="Content archetype")
    parser.add_argument("--topic", type=str, help="Script topic or premise")
    parser.add_argument("--audit-text", type=str, help="Raw script text to audit")
    
    args = parser.parse_args()
    
    if args.audit_text:
        res = analyze_script(args.audit_text)
        print("=== SCRIPT AUDIT REPORT ===")
        print(json.dumps(res, indent=2))
        return
        
    arch = ARCHETYPES[args.archetype]
    print(f"=== ZACK D. FILMS SCRIPT BLUEPRINT: {arch['name']} ===")
    print(f"Target Word Count: ~{arch['target_words']} words")
    print(f"Target Speaking Time: ~{arch['target_duration']} seconds")
    print("\nPhase Structure:")
    for step in arch["structure"]:
        print(f"  - {step}")
        
if __name__ == "__main__":
    main()
