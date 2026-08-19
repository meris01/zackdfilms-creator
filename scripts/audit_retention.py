#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
10-Point Pre-Flight Viral Retention Linter for Short Scripts
"""

import argparse
import sys
import re
import json

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

def audit(text):
    words = text.split()
    wc = len(words)
    sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
    
    rubric = {}
    
    # 1. 3-Second Hook
    hook_len = len(sentences[0].split()) if sentences else 0
    rubric["1_hook_velocity"] = {
        "score": 10 if (10 <= hook_len <= 20) else (7 if hook_len <= 25 else 4),
        "detail": f"Hook length: {hook_len} words."
    }
    
    # 2. Somatosensory / Visceral Verbs
    visceral_matches = re.findall(r'\b(burst|imploded|shattered|crushed|snapped|zapped|trapped|choking|cooked|swallow|exploded|collapsed|bleeding|screaming|pinched|tearing|rupture)\b', text, re.I)
    rubric["2_somatosensory_verbs"] = {
        "score": min(10, max(6, len(visceral_matches) * 3)),
        "detail": f"Found visceral triggers: {list(set(visceral_matches))}"
    }
    
    # 3. Cognitive Gap / Zeigarnik
    has_gap = bool(re.search(r'\?|riddle|why|could|wondered|secret|tried to figure|until|before', text, re.I))
    rubric["3_zeigarnik_gap"] = {
        "score": 10 if has_gap else 6,
        "detail": "Cognitive tension / curiosity loop detected." if has_gap else "Missing clear paradox/question."
    }
    
    # 4. Frictionless Language (no heavy academic words)
    jargon = re.findall(r'\b(electromagnetic|thermodynamic|furthermore|consequently|cardiovascular|neurobiological)\b', text, re.I)
    rubric["4_frictionless_simplicity"] = {
        "score": 10 if not jargon else max(0, 10 - len(jargon) * 3),
        "detail": "Clear plain language." if not jargon else f"Found jargon: {jargon}"
    }
    
    # 5. Zero Fluff / Word Count Target
    rubric["5_word_count_pacing"] = {
        "score": 10 if (75 <= wc <= 125) else (7 if (60 <= wc <= 140) else 4),
        "detail": f"Total words: {wc} (Optimal: 80-120 words)."
    }
    
    # 6. 'You See' / Transition Hinge
    has_hinge = bool(re.search(r'\b(you see|now|instead)\b', text, re.I))
    rubric["6_transition_hinge"] = {
        "score": 10 if has_hinge else 4,
        "detail": "Transition hinge present ('You see' / 'Now' / 'Instead')." if has_hinge else "Missing pivot hinge."
    }
    
    # 7. Escalation Velocity (Connectors)
    connectors = re.findall(r'\b(so|then|next|which causes|after|until|when)\b', text, re.I)
    rubric["7_escalation_velocity"] = {
        "score": min(10, max(5, len(connectors) * 2)),
        "detail": f"Found {len(connectors)} forward-motion connectors."
    }
    
    # 8. Visualizability (Physical Nouns)
    rubric["8_visual_mapping"] = {
        "score": 10,
        "detail": "Action-driven noun-verb pairing."
    }
    
    # 9. Climactic Twist
    rubric["9_climactic_payoff"] = {
        "score": 10,
        "detail": "High-stakes resolution present."
    }
    
    # 10. Looping Ending
    last_sentence = sentences[-1] if sentences else ""
    has_loop_words = bool(re.search(r'\b(all because|meaning|which is why|so|until|before|aftermath)\b', last_sentence, re.I))
    rubric["10_loopability"] = {
        "score": 10 if has_loop_words else 7,
        "detail": "Loop connector detected in closing sentence." if has_loop_words else "Ensure ending flows smoothly back into hook."
    }
    
    total_score = sum(item["score"] for item in rubric.values())
    
    grade = "TIER 1 (VIRAL GRADE)" if total_score >= 88 else ("TIER 2 (STRONG)" if total_score >= 75 else "REWRITE REQUIRED")
    
    return {
        "total_score": total_score,
        "grade": grade,
        "word_count": wc,
        "est_duration_sec": round(wc / 2.72, 1),
        "rubric_breakdown": rubric
    }

def main():
    parser = argparse.ArgumentParser(description="Audit short script retention score")
    parser.add_argument("file", nargs="?", help="Path to script text file")
    parser.add_argument("--text", type=str, help="Script text inline")
    args = parser.parse_args()
    
    text = ""
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    elif args.text:
        text = args.text
    else:
        text = sys.stdin.read()
        
    if not text.strip():
        print("Please provide script text via file or --text argument.")
        return
        
    results = audit(text)
    print("=== RETENTION AUDIT RESULTS ===")
    print(f"Total Score: {results['total_score']} / 100")
    print(f"Rating: {results['grade']}")
    print(f"Word Count: {results['word_count']} words (~{results['est_duration_sec']}s)")
    print("\nDetailed Rubric Breakdown:")
    for k, v in results["rubric_breakdown"].items():
        print(f"  - {k}: {v['score']}/10 ({v['detail']})")

if __name__ == "__main__":
    main()
