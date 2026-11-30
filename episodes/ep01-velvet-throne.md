# 🎬 Episode 1: *The Velvet Throne*

**Logline:** Alpha boss Tchalla oversees the compound while diva Zoya stages a hostile takeover of innocent Klaus's prime sunbeam.  
**Cast:** `@Tchalla`, `@Klaus`, `@PepperJack`, `@Zoya`  
**Key Engineering Lesson:** Discovered that 8-second Veo clips truncate multi-speaker lines and rush physical entrance/settling curves—solved by isolating 1 speaker per shot, decoupling voice synthesis to ElevenLabs, and using Flow's **Extend** feature with silent room-tone prompts.

---

## Shot List & Final Prompts

### Clip 1 — Tchalla's Opening Monologue
* **Ingredients:** `@Tchalla`
* **Base Video Prompt:**
  > `Extreme close-up on @Tchalla, a sleek solid black cat with green eyes sitting on a dark velvet cushion, immediately speaking in voiceover: "They think the compound runs itself. They forget who keeps them safe." Dramatic half-face shadow, slow dolly-in, 35mm film grain, ultra-realistic, 9:16 vertical.`
* **Extend Prompt (Added to hold dramatic beat to 6s):**
  > `Continue from the last frame. Extreme close-up on @Tchalla, a sleek solid black cat with piercing green eyes sitting motionless on the dark velvet cushion. He holds a cold, intense stare as his green eyes slowly narrow in quiet authority, with a subtle flick of his ear. Silent atmospheric room tone, no dialogue. Dramatic half-face chiaroscuro shadow, ultra-slow dolly-in, 35mm film grain, ultra-realistic, 9:16 vertical.`
* **Post-Production Audio (Tchalla — Deep Mob Boss):**
  > *"They think the compound runs itself. They forget who keeps them safe."*

---

### Clip 2A — Klaus's Entrance (Refactored for Smooth Transition)
* **Ingredients:** `@Klaus`, `@Tchalla`
* **Prompt Evolution Note:** Replaced static couch shot with a low-angle doorway tracking shot + Extend settle so the cut from Clip 1 feels continuous and Klaus completes curling up before cutting away.
* **Base Video Prompt:**
  > `Low-angle tracking shot at floor level. @Klaus, a young creamy ginger cat with a fluffy plumed tail, trots happily from a bright doorway toward a dark velvet couch and jumps up to curl politely next to @Tchalla, a sleek solid black cat with green eyes. Warm afternoon sunbeam cutting across the dark room, silent ambient room tone, no dialogue, 35mm film grain, ultra-realistic, 9:16 vertical.`
* **Extend Prompt (Resolves the curl motion cleanly):**
  > `Continue from the last frame. Medium close-up on the dark velvet couch. @Klaus, a young creamy ginger cat with a fluffy plumed tail, finishes circling and curls up completely into a cozy ball right beside @Tchalla, a sleek solid black cat with green eyes, resting his chin on his paws with a content sigh while @Tchalla remains motionless like a statue. Warm afternoon sunbeam, silent ambient room tone, no dialogue, 35mm film grain, ultra-realistic, 9:16 vertical.`
* **Post-Production Audio (Klaus — Polite Youthful Tenor):**
  > *"Good afternoon, Uncle Tchalla! Lovely sunbeam today!"*

---

### Clip 2B — Pepper Jack's Warning
* **Ingredients:** `@PepperJack`
* **Base Video Prompt:**
  > `Medium close-up on @PepperJack, a serious brown mackerel tabby watching from a couch armrest like a bodyguard, immediately speaking in voiceover: "Watch your tail, kid. The boss is thinking." Dramatic shallow depth of field, 35mm film grain, ultra-realistic, 9:16 vertical.`
* **Post-Production Audio (Pepper Jack — Deadpan Enforcer):**
  > *"Watch your tail, kid. The boss is thinking."*

---

### Clip 3 — Zoya's Hostile Takeover
* **Ingredients:** `@Zoya`, `@Klaus`
* **Base Video Prompt:**
  > `Medium shot on a velvet couch. @Zoya, a plush creamy caramel ginger diva cat, struts into a sunbeam and casually bumps @Klaus aside with her hip, immediately speaking in voiceover: "Move, peasant. This lighting was made for my cheekbones." High-contrast telenovela lighting, 35mm film grain, ultra-realistic, 9:16 vertical.`
* **Extend Prompt (Adds preening beat for dialogue clearance):**
  > `Continue from the last frame. Medium shot on the dark velvet couch. @Zoya, a plush creamy caramel ginger diva cat, sits triumphantly in the bright sunbeam, slowly lifting one paw to delicately groom her cheek before pausing to tilt her chin up with a smug, haughty glare. Silent ambient room tone, no dialogue. High-contrast telenovela lighting, 35mm film grain, ultra-realistic, 9:16 vertical.`
* **Post-Production Audio (Zoya — Telenovela Diva):**
  > *"Move, peasant. This lighting was made for my cheekbones."*

---

### Clip 4 — The Standoff
* **Ingredients:** `@PepperJack`, `@Tchalla`
* **Base Video Prompt:**
  > `Quick whip-pan from @PepperJack, a brown mackerel tabby glaring from an armrest, to @Tchalla, a solid black cat turning his head in cold anger. Voiceover by @PepperJack: "I don't hit ladies... but the boss might." Moody soap opera shadows, 35mm film grain, ultra-realistic, 9:16 vertical.`
* **Post-Production Audio (Pepper Jack):**
  > *"I don't hit ladies... but the boss might."*

---

### Clip 5 — The Cliffhanger
* **Ingredients:** `@Tchalla`
* **Base Video Prompt:**
  > `Tight low-angle close-up on @Tchalla, a sleek solid black cat with glowing green eyes slowly raising one black paw, immediately speaking in voiceover: "Zoya... you just crossed the line." Dramatic rim lighting, dark background, 35mm film grain, ultra-realistic, 9:16 vertical.`
* **Post-Production Audio (Tchalla):**
  > *"Zoya... you just crossed the line."*
