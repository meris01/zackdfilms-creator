# 🎬 Zack D. Films Creator Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![AI Agent Skill](https://img.shields.io/badge/AI%20Agent-Skill-blue.svg)](https://github.com/meris01/zackdfilms-creator)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Retention Grade](https://img.shields.io/badge/APV%20Target->100%25-brightgreen.svg)](#)

A comprehensive AI Agent Skill, scriptwriting engine, and 3D visual directing framework reverse-engineered from **50+ viral short videos (50M+ views)** on [@zackdfilms](https://youtube.com/@zackdfilms).

Designed for **Google Antigravity, Claude, Cursor, ChatGPT, and autonomous coding/creative agents** to generate hyper-retention 30–45s short-form video scripts and scene-by-scene 3D generative AI animation prompts.

---

## ⚡ Key Statistical Benchmarks (50+ Corpus Analysis)

```text
┌────────────────────────────────────────────────────────────────────────┐
│                   ZACK D. FILMS CORPUS METRICS                        │
├────────────────────────────────────────────────────────────────────────┤
│ • Total Videos Analyzed:     57 shorts                                 │
│ • Average Word Count:        98.3 words (Median: 100w, Min: 64, Max: 135)│
│ • Average Video Duration:    36.2 seconds                              │
│ • Speaking Velocity:         2.72 words / second (~163 WPM)            │
│ • Sentences per Script:      6.2 sentences                             │
│ • Average Sentence Length:   15.8 words                                │
│ • Hook Sentence Length:      17.9 words (< 5.5 seconds)                │
│ • Visual Synchronization:    1:1 Word-to-3D-Action                     │
│ • Target Retention (APV):    >100% Average Percentage Viewed           │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Installation

### Option 1: One-Click Installer (Recommended)
Clone the repository and run the installer:
```bash
git clone https://github.com/meris01/zackdfilms-creator.git
cd zackdfilms-creator
python install.py
```
This automatically links the skill into your local workspace (`.agents/skills/zackdfilms-creator`) and global agent directories.

### Option 2: Add Directly to Any AI Workspace
Copy the repository folder into your project's `.agents/skills/` directory:
```bash
mkdir -p .agents/skills
cp -r zackdfilms-creator .agents/skills/zackdfilms-creator
```

---

## 🏗️ The 5-Phase Narrative Architecture

Every Zack D. Films script is engineered through five strict, clockwork phases:

```mermaid
graph LR
    P1["Phase 1: In-Media-Res Visceral Hook<br/>(0-5s / 1-18w)"] --> P2["Phase 2: Contextual Pivot<br/>(5-15s / 19-45w)"]
    P2 --> P3["Phase 3: Mechanical Escalation<br/>(15-28s / 46-75w)"]
    P3 --> P4["Phase 4: Climax / Twist<br/>(28-36s / 76-95w)"]
    P4 --> P5["Phase 5: Closing Loop<br/>(36-42s / 96-115w)"]
    P5 -.->|"Seamless Loopback"| P1
```

1. **Phase 1: In-Media-Res Visceral Hook (0–5s | 1–18 words)**: Drops the viewer directly at the peak of action, bodily failure, or an impossible paradox (*"He was pooping so hard that a blood vessel suddenly burst inside his brain..."*).
2. **Phase 2: Contextual Pivot / Origin (5–15s | 19–45 words)**: Pauses the chaos to anchor the premise with key transition hinges (*"You see..."*, *"Now, before..."*).
3. **Phase 3: Mechanical / Biological Escalation (15–28s | 46–75 words)**: Cause-and-effect chain explaining the hidden mechanics step-by-step with zero jargon.
4. **Phase 4: Climax / Complication (28–36s | 76–95 words)**: The tension peak, physical failure, or shocking realization (*"This sucked glass back into the prosthetic eyeball..."*).
5. **Phase 5: Punchline / Closing Loop (36–42s | 96–115 words)**: Ironic closure or moral takeaway engineered to feed smoothly back into the opening hook (*"Meaning for one brief moment, our Earth was a sandwich."*).

---

## 🧠 The 5 Core Content Archetypes

| Archetype | Core Formula | Production Example |
| :--- | :--- | :--- |
| **1. Medical / Biological Oddity** | Bodily Failure $\rightarrow$ Anatomical Why $\rightarrow$ Physical Escalation $\rightarrow$ Insane Aftermath | [Medical Oddity Example](examples/archetype_1_medical_oddity.md) |
| **2. Mechanical / Engineering Lifehack** | Common Problem $\rightarrow$ 'Instead' Step $\rightarrow$ Hidden Mechanic $\rightarrow$ Satisfying Result | [Mechanical Lifehack Example](examples/archetype_2_mechanical_lifehack.md) |
| **3. True Crime / Survival** | Horrifying Situation $\rightarrow$ Motive/Origin $\rightarrow$ Flawed Execution $\rightarrow$ Ironic Downfall | [True Crime & Survival Example](examples/archetype_3_true_crime_survival.md) |
| **4. Psychological Paradox** | Hypothetical Scenario $\rightarrow$ Natural Instinct $\rightarrow$ Dark Escalation $\rightarrow$ Perspective Shift | [Thought Experiment Example](examples/archetype_4_thought_experiment.md) |
| **5. Counter-Intuitive Science** | Common Belief $\rightarrow$ Shocking Contradiction $\rightarrow$ Scientific Mechanism $\rightarrow$ Real Truth | [Counter-Intuitive Science Example](examples/archetype_5_counter_intuitive.md) |

---

## 🎨 3D Visual Directing & AI Video Prompting

The signature Zack D. Films visual aesthetic relies on:
- **Stylized Semi-Realistic 3D Humanoids**: Matte clay/silicone textures, expressive faces, avoiding uncanny valley.
- **Anatomical Cutaways & X-Ray Vision**: Translucent skin, internal organs, transparent gearboxes, cross-section slicing.
- **Lighting & Color**: Clean studio softbox, vibrant blue/purple rim light, solid pastel/dark gradient backgrounds.
- **Camera Dynamics**: Continuous rapid macro zooms, orbital pans, tracking shots.

### AI Prompt Formula (Midjourney, Runway Gen-3, Sora, Kling AI, Luma):
```text
3D animation, [Macro cross-section / X-ray cutaway / Character action] of [Subject] doing [Action], 
[Matte clay / Translucent fleshy / Metallic sheen] materials, subsurface scattering, medical visualization style, 
studio softbox lighting with vibrant rim light, [rapid forward zoom / slow orbital pan] camera motion, 4k resolution, clean background --ar 9:16
```

---

## 🛠️ CLI Tools & Automation

### 1. Generate Script & Storyboard
```bash
python scripts/generate_script.py --archetype medical --topic "What happens when you hold your sneeze"
```

### 2. Pre-Flight 10-Point Retention Linter
Audit any script against the 100-point viral retention rubric:
```bash
python scripts/audit_retention.py --text "He pinched his nose and closed his mouth, trying to hold back a powerful sneeze. But the explosive pressure had nowhere to go, so it tore a hole directly through the back of his throat. He felt a terrifying popping sensation and immediately lost his ability to speak or swallow. You see, a sneeze can shoot air at over 100 miles per hour. When you block it, that violent pressure gets forced backward into your neck, tearing soft tissues and trapping air bubbles inside your chest. Doctors rushed him into surgery to repair the rupture before bacteria could spread into his bloodstream."
```

**Output:**
```text
=== RETENTION AUDIT RESULTS ===
Total Score: 95 / 100
Rating: TIER 1 (VIRAL GRADE)
Word Count: 102 words (~37.5s)
```

---

## 📚 Deep Reference Manuals

- [01. Linguistic & Word Psychology](references/01_linguistic_word_psychology.md): Somatic micro-verbs, concrete noun substitution, 7 transition hinges.
- [02. Narrative Architecture & Script Blueprints](references/02_narrative_architecture.md): Fill-in-the-blank script generators for all 5 archetypes.
- [03. Visual Direction & 3D AI Prompts](references/03_visual_direction_ai_prompts.md): Camera choreography, x-ray rendering, and AI prompt presets.
- [04. Viral Retention Psychology](references/04_viral_retention_psychology.md): Somatosensory mirror neurons, Zeigarnik effect, and 100-pt rubric.
- [05. Annotated 50+ Corpus Transcripts](references/05_corpus_transcripts_annotated.md): Complete transcripts with line-by-line annotations.

---

## 🤝 Connecting with AI Agents

When loaded into an AI Agent (like Google Antigravity), trigger the skill with prompts such as:
> *"Use the `zackdfilms-creator` skill to write a 35-second script and 3D visual storyboard about [topic]."*

---

## 📄 License
MIT License. Created by [meris01](https://github.com/meris01). Free to use for content creators, animators, and AI agents.
