# 🐾 The Compound — AI Microdrama Production Pipeline

**A serialized 9:16 vertical comedy-drama powered by generative video, synthetic asset consistency, and multi-tool audio engineering.**

📺 **Watch the Full 4-Episode Arc:** [TikTok (@mercykatini)](https://tiktok.com)  
🛠️ **Tech Stack:** Google Flow (Veo 3.1 + Imagen), ElevenLabs, CapCut Desktop

---

## 🎯 Project Overview
*The Compound* translates the real-life dynamics of a 10-cat household—turf wars over sunbeams, midnight zoomies, and aristocratic hallway standoffs—into a high-stakes telenovela microdrama built for TikTok and YouTube Shorts.

Rather than relying on one-off prompts, this repository documents an **end-to-end creative engineering workflow** designed to maintain character identity, architectural scale, spatial continuity, and comedic timing across short-form AI video generations.

---

## 🎬 Episode Index

1. **Episode 1: *The Velvet Throne*** — Alpha boss Tchalla oversees the compound while diva Zoya stages a hostile takeover of innocent Klaus's sunbeam.
2. **Episode 2: *The Shoulder Heist*** — Shinobi drops his "clueless" act and uses chaotic Maximilian and dramatic Miyu as a distraction to claim the human's shoulder.
3. **Episode 3: *Honor Among Aristocats*** — Aloof tuxedo Louie faces off against enforcer Pepper Jack in the hallway until suave protector Shadow intervenes.
4. **Episode 4: *The Edge of the Mattress*** — All 10 cats hijack a king-size bed at night, leaving their exhausted owner balanced on two inches of mattress while Zoya delivers a midnight paw nudge.


---

## 🏗️ System Architecture & Asset Management

### 1. Synthetic Cast Bible (`cast-bible/characters.md`)
To protect real-world privacy while keeping 10 distinct feline personalities visually consistent across episodes, I generated **10 synthetic Hero Character Portraits** saved as reusable Ingredients:
* **Tchalla** *(Solid Black, Green Eyes)* — Stoic compound alpha / mob boss
* **Maximilian** *(Ginger Tabby, Amber Eyes)* — Chaotic wildcard
* **Louie** *(Tuxedo, Green Eyes)* — Aloof aristocrat
* **Zoya** *(Creamy Caramel Ginger)* — Spoiled telenovela diva
* **Klaus** *(Creamy Ginger, Fluffy Tail)* — Polite, wide-eyed innocent
* **Pepper Jack** *(Brown Mackerel Tabby)* — Stoic beta enforcer
* **Shadow** *(Black w/ White Chest Diamond)* — Suave protector & ladies' man
* **Shinobi** *(Solid Black)* — Plays clueless, secretly the mastermind
* **Miyu** *(Tricolored Calico)* — Theatrical drama queen
* **Chloe** *(Short-Haired Grey)* — Shy, observant sweetheart

### 🎭 The Cast (Synthetic Hero Portraits)

| Tchalla | Maximilian | Louie | Zoya | Klaus |
| :---: | :---: | :---: | :---: | :---: |
| <img src="cast-bible/portraits/tchalla.jpg" width="140"/> | <img src="cast-bible/portraits/maximilian.jpg" width="140"/> | <img src="cast-bible/portraits/louie.jpg" width="140"/> | <img src="cast-bible/portraits/zoya.jpg" width="140"/> | <img src="cast-bible/portraits/klaus.jpg" width="140"/> |
| *The Compound Alpha* | *Chaotic Ginger Baby* | *Aloof Aristocrat* | *Spoiled Diva Bully* | *Innocent Gentleman* |

| Pepper Jack | Shadow | Shinobi | Miyu | Chloe |
| :---: | :---: | :---: | :---: | :---: |
| <img src="cast-bible/portraits/pepperjack.jpg" width="140"/> | <img src="cast-bible/portraits/shadow.jpg" width="140"/> | <img src="cast-bible/portraits/shinobi.jpg" width="140"/> | <img src="cast-bible/portraits/miyu.jpg" width="140"/> | <img src="cast-bible/portraits/chloe.jpg" width="140"/> |
| *Stoic Beta Enforcer* | *Suave Protector* | *Secret Mastermind* | *Theatrical Drama Queen* | *Shy Sweetheart* |

### 2. Spatial Continuity & Set Design (`set-design/environments.md`)
To prevent generative backgrounds from shifting mid-scene, I generated **3 empty architectural Set Ingredients** (`@LivingRoom`, `@Hallway`, `@DiningArea`).
* **Ingredient Budgeting:** Because Google Flow caps attachments at **3 Ingredients per generation**, every clip is budgeted as `2 Cats + 1 Set` or `1 Cat + 1 Set` to prevent fur-pattern bleeding between similar coats (e.g., Zoya vs. Klaus; Tchalla vs. Shinobi).

---

### 🏛️ The Sets (`@Set` Ingredients)

| `@LivingRoom` | `@Hallway` | `@DiningArea` | `@Bedroom` |
| :---: | :---: | :---: | :---: |
| <img src="set-design/sets/livingroom.jpg" width="160"/> | <img src="set-design/sets/hallway.jpg" width="160"/> | <img src="set-design/sets/diningroom.jpg" width="160"/> | <img src="set-design/sets/bedroom.png.jpg" width="160"/> |
| *Main Stage (Ep. 1 & 2)* | *Standoffs (Ep. 2 & 3)* | *Chaos Zone (Ep. 2)* | *10-Cat Takeover (Ep. 4)* |


## 🧪 Iterative Production Log (Challenges & Engineering Fixes)

| Episode | Challenge Encountered | Root Cause | Engineering Solution |
| :--- | :--- | :--- | :--- |
| **Ep. 1: *The Velvet Throne*** | Multi-speaker dialogue cut off mid-sentence; accents sounded generic. | 8-second Veo limits truncate back-and-forth speech; text-nudged voices default to flat tones. | Decoupled audio from video generation; moved to **silent physical performance prompts** (`1 speaker per clip`) and generated distinct accents in ElevenLabs. |
| **Ep. 1 & 2** | Abrupt cuts and unfinished animal actions (jumping/curling mid-frame). | Cramming entrance + action + reaction into a single 6s prompt rushed motion curves. | Introduced **Bridge Clips** (e.g., hallway-to-sofa tracking), **Match-on-Action** setups, and Flow's **Extend** tool with silent room-tone prompts. |
| **Ep. 2: *The Shoulder Heist*** | Voiceover felt disconnected from closed-mouth feline visuals. | Silent video clips lacked acoustic framing to signal internal thoughts vs. spoken lip-sync. | Upgraded Ep. 3 prompts to emphasize **eye/ear micro-expressions** (slow blinks, flattened ears, narrowed glares) paired with subtle **10–15% vocal reverb** in CapCut to frame lines as **telepathic inner monologue**. |
| **Ep. 3: *Honor Among Aristocats*** | Cats initially rendered at human-scale proportions inside hallway shots. | Human cinema terms (`"over-the-shoulder"`) biased Veo's spatial scaling upward. | Replaced human framing terms with **floor-level camera cues** (`"inches above wooden floorboards"`) and **architectural scale anchors** (`"baseboards"`, `"bottom of doorway"`, `"small domestic cat"`). |
| **Ep. 4: *The Edge of the Mattress*** | Rendering all 10 cats + 1 human on a single bed within Flow's 3-Ingredient cap; trailing audio outlasting final clip. | Ingredient cap allows max 2 cat refs + 1 set; voiceover line extended ~1.5s past action end. | Anchored `@Tchalla` + `@Zoya` + `@Bedroom` while enumerating the remaining 8 cats by coat pattern; used **Extend** for sleep settle and CapCut Desktop **Freeze Frame** to align final audio tail. |


---

## 📂 Repository Structure
```text
├── README.md
├── cast-bible/
│   └── characters.md        # All 10 Hero Portrait prompts & vocal direction
├── set-design/
│   └── environments.md      # Empty architectural set prompts (@LivingRoom, @Hallway, @DiningArea)
└── episodes/
    ├── ep01-velvet-throne/  # Script, Veo prompts & Extend logs
    ├── ep02-shoulder-heist/ # Revised script, bridge scenes & timing notes
    └── ep03-aristocats/     # Scale-anchored & inner-monologue refined pipeline
```

---

## 🚀 Key Takeaways
* **Modular AI Pipeline:** Separating casting/set design (Imagen), physical cinematography (Veo 3.1), and voice acting (ElevenLabs + CapCut) produces far higher consistency than relying on a single prompt-to-video pass.
* **Prompt for Physical Scale & Micro-Expressions:** Animals in generative video require explicit environmental rulers (baseboards, floorboards) and subtle eye/ear acting cues rather than human framing terms.
