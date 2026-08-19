import json
import os
import re
from collections import Counter
import statistics

SCRATCH_DIR = r"C:\Users\meris\.gemini\antigravity\scratch\zackdfilms_analysis"
DATA_FILE = os.path.join(SCRATCH_DIR, "all_50_shorts_data.json")

def analyze():
    if not os.path.exists(DATA_FILE):
        print("Data file not found.")
        return

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Filter videos with valid transcripts
    valid_videos = [v for v in data if v.get("word_count", 0) > 20][:50]
    print(f"Total valid videos analyzed: {len(valid_videos)}")

    word_counts = [v["word_count"] for v in valid_videos]
    durations = [v["duration"] for v in valid_videos if v.get("duration")]
    wps = [v["word_count"] / v["duration"] for v in valid_videos if v.get("duration") and v["duration"] > 0]

    # Hook analysis (first sentence)
    hooks = []
    openers = []
    all_sentences = []
    all_words = []
    
    # Sensory / Psychological word categories
    sensory_words = Counter()
    transition_words = Counter()
    anatomical_words = Counter()
    danger_intensity_words = Counter()

    TRANSITIONS = {"but", "so", "then", "now", "however", "instead", "suddenly", "because", "after", "while", "until", "eventually"}
    ANATOMY = {"brain", "eye", "eyes", "head", "skin", "blood", "hand", "hands", "finger", "fingers", "body", "nose", "throat", "heart", "bone", "bones", "muscle", "stomach", "teeth", "tooth", "ear", "ears", "lung", "lungs", "vessel"}
    INTENSITY = {"exploded", "burst", "collapsed", "trapped", "pain", "shock", "danger", "crushed", "poisoned", "imploded", "dying", "killed", "shattered", "cooked", "burning", "screaming", "paralyzed", "bleeding", "starving"}

    for v in valid_videos:
        text = v["transcript"]
        # Split sentences
        sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
        all_sentences.extend(sentences)
        
        if sentences:
            hook = sentences[0]
            hooks.append({
                "id": v["id"],
                "title": v["title"],
                "hook": hook,
                "hook_words": len(hook.split()),
                "duration": v["duration"]
            })
            first_2_words = " ".join(hook.split()[:2]).lower()
            openers.append(first_2_words)

        words = [w.lower() for w in re.findall(r'\b[a-zA-Z]+\b', text)]
        all_words.extend(words)

        for w in words:
            if w in TRANSITIONS:
                transition_words[w] += 1
            if w in ANATOMY:
                anatomical_words[w] += 1
            if w in INTENSITY:
                danger_intensity_words[w] += 1

    # Sentence lengths
    sentence_lengths = [len(s.split()) for s in all_sentences]

    results = {
        "total_analyzed": len(valid_videos),
        "metrics": {
            "avg_word_count": round(statistics.mean(word_counts), 1),
            "median_word_count": statistics.median(word_counts),
            "min_word_count": min(word_counts),
            "max_word_count": max(word_counts),
            "avg_duration_sec": round(statistics.mean(durations), 1) if durations else 0,
            "avg_words_per_sec": round(statistics.mean(wps), 2) if wps else 0,
            "avg_sentence_length": round(statistics.mean(sentence_lengths), 1),
            "avg_sentences_per_short": round(len(all_sentences) / len(valid_videos), 1),
            "avg_hook_word_count": round(statistics.mean([h["hook_words"] for h in hooks]), 1)
        },
        "top_transitions": transition_words.most_common(15),
        "top_anatomy_references": anatomical_words.most_common(15),
        "top_intensity_words": danger_intensity_words.most_common(15),
        "common_openers": Counter(openers).most_common(15),
        "hooks_sample": hooks[:15]
    }

    out_file = os.path.join(SCRATCH_DIR, "corpus_metrics.json")
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("Corpus analysis complete. Summary:")
    print(json.dumps(results["metrics"], indent=2))

if __name__ == "__main__":
    analyze()
