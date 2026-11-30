# 🐾 The Compound — AI Microdrama Production Pipeline

**A serialized 9:16 vertical comedy-drama powered by generative video, synthetic asset consistency, and multi-tool audio engineering.**

📺 **Watch the Series:** [[TikTok (@mercykatini)](https://tiktok.com) ]) 
🛠️ **Tech Stack:** Google Flow (Veo 3.1 + Imagen), ElevenLabs, CapCut

---

## 🎯 Project Overview
*The Compound* translates the real-life dynamics of a 10-cat household—turf wars over sunbeams, midnight zoomies, and aristocratic rivalries—into a high-stakes telenovela microdrama built for TikTok and YouTube Shorts.

Rather than relying on one-off prompts, this repository documents a **repeatable production architecture** designed to maintain character identity, spatial continuity, and comedic pacing across short-form AI video generations.

---

## 🏗️ System Architecture & Asset Management

### 1. Synthetic Cast Bible (`cast-bible/`)
To protect real-world privacy while keeping 10 distinct feline personalities visually consistent across episodes, I generated **10 synthetic Hero Character Portraits** saved as reusable Ingredients:
* **Tchalla** *(Solid Black, Green Eyes)* — The stoic compound alpha / mob boss
* **Maximilian** *(Ginger Tabby, Amber Eyes)* — Chaotic wildcard
* **Louie** *(Tuxedo, Green Eyes)* — Aloof aristocrat
* **Zoya** *(Creamy Caramel Ginger)* — Spoiled telenovela diva
* **Klaus** *(Creamy Ginger, Fluffy Tail)* — Polite, wide-eyed innocent
* **Pepper Jack** *(Brown Mackerel Tabby)* — Stoic beta enforcer
* **Shadow** *(Black w/ White Chest Diamond)* — Suave protector & ladies' man
* **Shinobi** *(Solid Black)* — Plays clueless, secretly the mastermind
* **Miyu** *(Tricolored Calico)* — Theatrical drama queen
* **Chloe** *(Short-Haired Grey)* — Shy, observant sweetheart

### 2. Spatial Continuity & Set Design (`set-design/`)
To prevent generative environments from shifting mid-scene, I created **3 empty architectural Set Ingredients** (`@LivingRoom`, `@Hallway`, `@DiningArea`).
* **Constraint Management:** Because Google Flow caps attachments at **3 Ingredients per generation**, every shot is budgeted as `2 Cats + 1 Set` or `1 Cat + 1 Set` to prevent fur-pattern bleeding between similar coats (e.g., Zoya vs. Klaus; Tchalla vs. Shinobi).

---

## 🧪 Iterative Production Log (Challenges & Engineering Fixes)

| Iteration | Challenge Encountered | Root Cause | Solution Implemented |
| :--- | :--- | :--- | :--- |
| **Ep. 1: *The Velvet Throne*** | Multi-speaker dialogue cut off mid-sentence; accents sounded generic. | 8-second Veo clip limits truncate back-and-forth speech; text-nudged voices default to flat tones. | Decoupled audio from video generation; moved to **1 speaker per clip** and generated distinct character voices externally in ElevenLabs. |
| **Ep. 1 & 2** | Abrupt scene transitions and unfinished physical actions (e.g., jumping/curling). | Packing entrance + action + reaction into a single 6s prompt rushed motion curves. | Introduced **Bridge Clips**, **Match-on-Action** setups, and Flow's **Extend** feature with silent room-tone prompts. |
| **Ep. 2: *The Shoulder Heist*** | Voiceover felt disconnected from closed-mouth feline visuals. | Silent video clips lacked acoustic framing to signal internal thoughts vs. spoken lip-sync. | **Ep. 3 Target Fix:** Framing dialogue explicitly as **Inner Monologue** (subtle vocal reverb + tight eye/ear micro-expression prompts) and testing dedicated lip-sync pass on hero reaction lines. |

---

## 📂 Repository Structure
```text
├── README.md
├── cast-bible/
│   └── characters.md        # Hero portrait prompts & vocal direction
├── set-design/
│   └── environments.md      # Empty architectural set prompts
└── episodes/
    ├── ep01-velvet-throne/  # Script, Veo prompts & Extend logs
    ├── ep02-shoulder-heist/ # Revised script, bridge scenes & timing notes
    └── ep03-aristocats/     # Inner-monologue refined pipeline
```

---

## 🚀 Key Takeaways
* **Treat AI tools like a modular film crew:** Use image models for casting and set design, video models purely for physical cinematography, and dedicated audio tools for voice acting.
* **Prompt for micro-expressions, not scripts:** Directing ear twitches, narrowed eyes, and head tilts sells comedy far better than forcing animals to move their mouths.
