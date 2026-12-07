# THE FALL OF MASTER – Gameplay Reveal Trailer · Shotliste

> Automatisch erzeugt aus `tools/storyboard.py` – dort ändern, dann `python3 tools/build.py --docs-only`.

## Kennzahlen

| | Sekunden | Anteil |
|---|---:|---:|
| gameplay | 87 | 72.5% |
| cinematic | 19.5 | 16.2% |
| title | 13.5 | 11.2% |
| **gesamt** | **120** | |

Ziel aus dem Briefing: mindestens 70 % Gameplay – erfüllt, **sofern jede `gameplay`-Einstellung im finalen Schnitt echtes, spielbares In-Engine-Material ist.**

## Feature-Freigabe (vor Veröffentlichung abhaken)

Jede Gameplay-Einblendung im Trailer behauptet, dass das Feature im Spiel existiert. Was bis zum Release nicht implementiert ist, wird entfernt oder als *Konzept* gekennzeichnet.

- [ ] **AERIAL & GROUND ATTACKS** – Shots 6.5
- [ ] **ARCHERY** – Shots 4.4
- [ ] **ARMOR CUSTOMIZATION** – Shots 2.1, 2.5
- [ ] **BLOCK & COUNTER** – Shots 4.2
- [ ] **BOSS BATTLES** – Shots 4.8
- [ ] **CHARACTER CUSTOMIZATION** – Shots 2.3, 2.4
- [ ] **CRAFTING & SMITHING** – Shots 5.2
- [ ] **DESTRUCTIBLE ENVIRONMENT** – Shots 6.6
- [ ] **DIALOGUE CHOICES** – Shots 5.3
- [ ] **DODGE** – Shots 4.3
- [ ] **DRAGON BREATH** – Shots 6.4
- [ ] **DYNAMIC SEASONS** – Shots 5.6
- [ ] **DYNAMIC WEATHER** – Shots 3.6
- [ ] **FIRST-PERSON / THIRD-PERSON** – Shots 2.6
- [ ] **HIT REACTIONS** – Shots 4.7
- [ ] **INVENTORY & PROGRESSION** – Shots 5.5
- [ ] **MAGIC ABILITIES** – Shots 4.5
- [ ] **MELEE COMBAT** – Shots 4.1
- [ ] **MULTI-ENEMY COMBAT** – Shots 4.6
- [ ] **MULTI-PHASE BOSS FIGHT** – Shots 6.7
- [ ] **NPC DAILY ROUTINES** – Shots 5.1
- [ ] **NPC INTERACTION** – Shots 3.3
- [ ] **OPEN WORLD** – Shots 3.1
- [ ] **PLAYER HOUSING** – Shots 5.4
- [ ] **WEAPON SELECTION** – Shots 2.2

## Globaler Stil-Prompt (für jede KI-Generierung voranstellen)

```
Photorealistic Unreal Engine 5 gameplay capture, dark epic medieval fantasy, ultra-detailed PBR materials, Lumen global illumination, volumetric fog, realistic shadows, physically plausible motion, cinematic colour grade with desaturated steel blues and deep crimson, 16:9, 4K, 60 fps.
```

**Negativ-Prompt:** `cartoon, anime, stylised, toy-like, plastic, deformed hands, extra limbs, morphing faces, changing costume, changing armor, inconsistent dragon design, text artifacts, watermark, flicker`

## Charakter-Bibel (Konsistenz)

- **The Knight (player):** Male, early 30s, dark wavy shoulder-length hair, short stubble beard, fresh scar on the left cheekbone, brown eyes. Dark blackened steel plate armor with gold trim, lion head engraved on the breastplate, fur collar, heavily tattered crimson cape with a gold rampant lion on the back, brown leather belts, longsword and lion kite shield. Reference: reference/knight_sheet.png (front/3-4/side/back).
- **Princess Elira:** 23, long auburn braided hair, green eyes, fine gold circlet and necklace; ivory-gold court gown or brown travel/captive outfit. Reference: reference/cast_sheet.png row 1 left.
- **King Aldric:** 58, grey-white beard, ornate gold crown with blue gems, fur-trimmed crimson royal mantle over gilded ceremonial plate. Reference: cast_sheet row 1 right.
- **Sir Rowan:** 61, mentor, long grey hair and beard, worn veteran plate armor and dark cloak. Reference: cast_sheet row 2 left.
- **Mira:** 26, ranger, dark braided hair, scarred cheek, green hooded leather ranger gear, bow. Reference: cast_sheet row 2 right.
- **Borin:** 112, dwarf master smith, massive braided copper-red beard, bald head, leather forge apron. Reference: cast_sheet row 3 left.
- **Selene:** 34, mage, silver-white hair, violet eye make-up, purple and black arcane robes, staff. Reference: cast_sheet row 3 right.
- **Lord Malrec:** 46, antagonist, slicked black hair, sharp features, dark noble plate with crimson and gold court robes. Reference: cast_sheet row 4 left.
- **Queen Isolde:** 54, auburn hair in an updo, gold crown, emerald and gold gown. Reference: cast_sheet row 4 right.
- **VHAROK:** Ancient colossal black dragon, matte obsidian scales with fine cracks, glowing ember-orange eyes, torn membrane wings with bony fingers, long horned skull, in phase 2 molten orange light inside the scale cracks. NO concept art yet - lock one design sheet before generating any dragon shot.

## Szene 1 – THE WORLD (00:00–00:15)

| Shot | Zeit | Typ | Kamera | Einblendung | Sound |
|---|---|---|---|---|---|
| 1.1 | 00:00–00:03 | title | still | – | Sub-bass drone fades in, distant wind. |
| 1.2 | 00:03–00:09 | cinematic | in | – | Low strings enter, wind gusts, a lone horn far away. |
| 1.3 | 00:09–00:15 | cinematic | in | A KINGDOM ON THE EDGE OF DESTRUCTION. | Choir 'ah' swells, a faint distant roar under the music. |

**Voice-over / Untertitel**

- `00:03` **NARRATOR:** “Every kingdom believes it will stand forever.” — *UT: Jedes Königreich glaubt, es würde ewig bestehen.*
- `00:09` **NARRATOR:** “Eldoria believed it too.” — *UT: Auch Eldoria glaubte daran.*

**Shot-Prompts (Unreal-Capture-Vorgabe bzw. KI-Konzeptvideo)**

- **1.1** (3 s, title): Pure black. A single low orchestral note swells out of silence.
- **1.2** (6 s, cinematic): Slow aerial fly-over above snow-covered mountain peaks at dawn, volumetric fog in the valleys, the camera glides down toward endless dark forests and a winding silver river.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **1.3** (6 s, cinematic): The camera crests a ridge and reveals Eldoria: a vast medieval capital with towering castle keeps and thousands of lit windows at dusk. Far on the horizon a dragon silhouette crosses the clouds.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.

## Szene 2 – THE KNIGHT (00:15–00:30)

| Shot | Zeit | Typ | Kamera | Einblendung | Sound |
|---|---|---|---|---|---|
| 2.1 | 00:15–00:17 | gameplay | right | ARMOR CUSTOMIZATION | Metal plates clinking, leather creak. |
| 2.2 | 00:17–00:20 | gameplay | left | WEAPON SELECTION | UI tick, blade ring. |
| 2.3 | 00:20–00:23 | gameplay | right | CHARACTER CUSTOMIZATION | Cloth rustle, low choir. |
| 2.4 | 00:23–00:26 | gameplay | left | CHARACTER CUSTOMIZATION | Soft UI clicks on the beat. |
| 2.5 | 00:26–00:28 | gameplay | right | ARMOR CUSTOMIZATION | Six heavy metal hits, one per armor set. |
| 2.6 | 00:28–00:30 | gameplay | in | FIRST-PERSON / THIRD-PERSON | Footsteps on leaves and grass, birds. |

**Voice-over / Untertitel**

- `00:15` **NARRATOR:** “But kingdoms are not saved by walls.” — *UT: Doch Königreiche werden nicht von Mauern gerettet.*
- `00:20` **NARRATOR:** “They are saved by those who choose to stand.” — *UT: Sondern von jenen, die sich entscheiden, standzuhalten.*
- `00:24` **NARRATOR:** “Who will you become?” — *UT: Wer wirst du sein?*

**Shot-Prompts (Unreal-Capture-Vorgabe bzw. KI-Konzeptvideo)**

- **2.1** (2.5 s, gameplay): Macro detail pass over the knight's armor: lion-engraved pauldron, etched breastplate, fur collar, red lion cape, leather belts. Character-editor lighting, slow lateral slide.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `equipment`
- **2.2** (2.5 s, gameplay): Weapon selection screen: two longswords, a battle axe, a flanged mace and the lion kite shield rotate on a dark plinth; the cursor highlights the longsword.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `weapons`
- **2.3** (3 s, gameplay): The player knight rotates on the character-creator turntable: front, three-quarter, side and back view, tattered crimson cape with gold lion embroidery.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `knight_turn`
- **2.4** (3 s, gameplay): Fast cuts through the character editor: male/female, face types, hair and beard, skin tones, scars, eye colours; each slider change updates the 3D model live.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `editor`
- **2.5** (2 s, gameplay): Armor progression line-up: Beginner leather, Traveller, Knight, Heavy plate, Royal ceremonial, Legendary endgame armor.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `armor_variants`
- **2.6** (2 s, gameplay): Third-person: the knight walks through a misty medieval forest, cape moving with physics. Seamless switch to first-person: gauntlets and sword hilt in view, sunbeams through the canopy.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.

## Szene 3 – OPEN WORLD EXPLORATION (00:30–00:45)

| Shot | Zeit | Typ | Kamera | Einblendung | Sound |
|---|---|---|---|---|---|
| 3.1 | 00:30–00:33 | gameplay | right | OPEN WORLD | Horse hooves, wind, strings in motion. |
| 3.2 | 00:33–00:35 | gameplay | in | – | Crowd murmur, cart wheels on cobblestone. |
| 3.3 | 00:35–00:37 | gameplay | in | NPC INTERACTION | Anvil strike in the background, Borin laughs. |
| 3.4 | 00:37–00:40 | gameplay | up | – | Crows, stone debris, echoing steps. |
| 3.5 | 00:40–00:42 | gameplay | in | – | Torch crackle, dripping water, low drone. |
| 3.6 | 00:42–00:45 | gameplay | out | DYNAMIC WEATHER | Rain builds to downpour, first thunder. |

**Voice-over / Untertitel**

- `00:31` **NARRATOR:** “Ride beyond the borders of the known world.” — *UT: Reite über die Grenzen der bekannten Welt hinaus.*
- `00:37` **NARRATOR:** “Every road hides a story. Every ruin, a secret.” — *UT: Jeder Weg birgt eine Geschichte. Jede Ruine ein Geheimnis.*

**Shot-Prompts (Unreal-Capture-Vorgabe bzw. KI-Konzeptvideo)**

- **3.1** (3 s, gameplay): Third-person gameplay: the knight gallops on horseback across wide golden plains toward distant mountains, HUD minimal, grass bending in the wind.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **3.2** (2.5 s, gameplay): The player rides through the city gate into a busy medieval street: market stalls, guards, children running, smoke from chimneys.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **3.3** (2 s, gameplay): Over-the-shoulder conversation with Borin the dwarf master smith at his forge, interaction prompt visible.  
  Referenzbild: `reference/cast_sheet.png` · Ausschnitt `borin`
- **3.4** (2.5 s, gameplay): The knight climbs the broken stairs of an abandoned castle, ivy, collapsed roof, crows lifting off.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **3.5** (2.5 s, gameplay): First-person: torch in hand, the player enters a dark cave; flickering firelight reveals ancient carvings and bones.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **3.6** (2.5 s, gameplay): The player discovers a hidden village in a valley; time-lapse weather shift from sunshine to heavy rain, puddles forming, villagers running for cover.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.

## Szene 4 – COMBAT SYSTEM (00:45–01:00)

| Shot | Zeit | Typ | Kamera | Einblendung | Sound |
|---|---|---|---|---|---|
| 4.1 | 00:45–00:47 | gameplay | in | MELEE COMBAT | Music tempo doubles, sword clash, grunt. |
| 4.2 | 00:47–00:48 | gameplay | in | BLOCK & COUNTER | Heavy shield impact, counter slash. |
| 4.3 | 00:48–00:50 | gameplay | left | DODGE | Whoosh, armor rattle, mud splash. |
| 4.4 | 00:50–00:51 | gameplay | in | ARCHERY | Bowstring creak, release, thud. |
| 4.5 | 00:51–00:53 | gameplay | out | MAGIC ABILITIES | Magic charge, energy burst. |
| 4.6 | 00:53–00:55 | gameplay | right | MULTI-ENEMY COMBAT | Layered clashes, war cries. |
| 4.7 | 00:55–00:56 | gameplay | in | HIT REACTIONS | Impact, roar of effort. |
| 4.8 | 00:56–01:00 | gameplay | up | BOSS BATTLES | Ground-shaking stomp, monster bellow, music hit. |

**Voice-over / Untertitel**

- `00:45` **NARRATOR:** “Steel.” — *UT: Stahl.*
- `00:48` **NARRATOR:** “Skill.” — *UT: Geschick.*
- `00:51` **NARRATOR:** “Sorcery.” — *UT: Zauberei.*
- `00:56` **NARRATOR:** “Master them all... or fall.” — *UT: Meistere sie alle ... oder falle.*

**Shot-Prompts (Unreal-Capture-Vorgabe bzw. KI-Konzeptvideo)**

- **4.1** (2 s, gameplay): Third-person combat: the knight duels an enemy knight in rain, blades clashing, sparks.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **4.2** (1.5 s, gameplay): Shield block absorbs a heavy blow, followed instantly by a counter-attack that staggers the enemy.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `shield`
- **4.3** (1.5 s, gameplay): Dodge roll under a sweeping axe attack, camera follows the player.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **4.4** (1.5 s, gameplay): First-person archery: the player draws a bow, slight zoom, releases; the arrow hits a bandit.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **4.5** (1.5 s, gameplay): The player casts an arcane blast; violet energy throws back three enemies.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **4.6** (2 s, gameplay): Wide gameplay shot: the knight fights four enemies at once, target lock switching between them.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **4.7** (1.5 s, gameplay): Close on the knight taking a hit, realistic flinch and recovery, then a furious return strike.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `knight_angry`
- **4.8** (3.5 s, gameplay): A giant troll-like monster rises in a ruined arena, boss health bar appears, the knight raises his shield.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.

## Szene 5 – A LIVING WORLD (01:00–01:15)

| Shot | Zeit | Typ | Kamera | Einblendung | Sound |
|---|---|---|---|---|---|
| 5.1 | 01:00–01:02 | gameplay | right | NPC DAILY ROUTINES | Music calms, market ambience, bells. |
| 5.2 | 01:02–01:05 | gameplay | out | CRAFTING & SMITHING | Hammer on anvil in rhythm, quench hiss. |
| 5.3 | 01:05–01:07 | gameplay | in | DIALOGUE CHOICES | Quiet strings, Malrec's voice murmurs. |
| 5.4 | 01:07–01:10 | gameplay | in | PLAYER HOUSING | Key turns, door creak, fireplace. |
| 5.5 | 01:10–01:12 | gameplay | left | INVENTORY & PROGRESSION | UI chime, level-up sting. |
| 5.6 | 01:12–01:15 | gameplay | out | YOUR WORLD. YOUR CHOICES. YOUR LEGEND. / DYNAMIC SEASONS | Thunder crack on the title, music drops out. |

**Voice-over / Untertitel**

- `01:00` **NARRATOR:** “The world does not wait for you.” — *UT: Die Welt wartet nicht auf dich.*
- `01:05` **NARRATOR:** “Every choice leaves a mark.” — *UT: Jede Entscheidung hinterlässt Spuren.*

**Shot-Prompts (Unreal-Capture-Vorgabe bzw. KI-Konzeptvideo)**

- **5.1** (2.5 s, gameplay): Time-lapse of a market square: merchants open stalls at dawn, craftsmen work, guards change shifts, lanterns lit at night.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **5.2** (2.5 s, gameplay): Crafting gameplay at Borin's forge: glowing steel hammered on the anvil, crafting menu shows the finished longsword.  
  Referenzbild: `reference/cast_sheet.png` · Ausschnitt `borin`
- **5.3** (2.5 s, gameplay): Dialogue with Lord Malrec, three dialogue options appear on screen; the player hesitates.  
  Referenzbild: `reference/cast_sheet.png` · Ausschnitt `malrec`
- **5.4** (2.5 s, gameplay): The player unlocks the door of a purchased townhouse and steps into a candle-lit interior.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **5.5** (2 s, gameplay): Inventory and skill tree UI: helmets, armor pieces, a new skill unlocks with a golden glow.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `helmets`
- **5.6** (3 s, gameplay): Same village seen across the seasons: summer, autumn, snowfall, then a thunderstorm with lightning.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.

## Szene 6 – VHAROK (01:15–01:35)

| Shot | Zeit | Typ | Kamera | Einblendung | Sound |
|---|---|---|---|---|---|
| 6.1 | 01:15–01:19 | gameplay | in | – | Silence, then a deep growl and a heartbeat drum. |
| 6.2 | 01:19–01:22 | gameplay | out | VHAROK | Massive wing beat, choir fortissimo. |
| 6.3 | 01:22–01:25 | gameplay | right | – | Dragon roar, fire roar, wind blast. |
| 6.4 | 01:25–01:27 | gameplay | in | DRAGON BREATH | Fire breath, stone cracking. |
| 6.5 | 01:27–01:30 | gameplay | up | AERIAL & GROUND ATTACKS | Ground impact, tail whoosh, sword on scales. |
| 6.6 | 01:30–01:32 | gameplay | out | DESTRUCTIBLE ENVIRONMENT | Stone collapse, crowd screams. |
| 6.7 | 01:32–01:35 | gameplay | in | MULTI-PHASE BOSS FIGHT | Ear-splitting roar, music cuts. |

**Voice-over / Untertitel**

- `01:16` **NARRATOR:** “And then... it returned.” — *UT: Und dann ... kehrte es zurück.*
- `01:22` **NARRATOR:** “Vharok. The Black Wing. The End of Kings.” — *UT: Vharok. Die Schwarze Schwinge. Das Ende der Könige.*

**Shot-Prompts (Unreal-Capture-Vorgabe bzw. KI-Konzeptvideo)**

- **6.1** (4 s, gameplay): Player POV on the castle battlements at night: a colossal black silhouette rises above the keep, two glowing ember eyes open in the darkness.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **6.2** (3 s, gameplay): VHAROK, the ancient black dragon, unfolds his enormous wings, blotting out the moon; ash and embers swirl around him.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **6.3** (3 s, gameplay): Vharok flies low over the kingdom; a river of fire lights the sky and the city below, banners burn.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **6.4** (2.5 s, gameplay): Boss fight gameplay: Vharok breathes fire across a courtyard, the player sprints and dives behind a stone pillar.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **6.5** (2.5 s, gameplay): Vharok dives from the sky and slams onto the ground, tail sweep; the player dodges and strikes the wing.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **6.6** (2.5 s, gameplay): A watchtower collapses under the dragon's weight, debris and physics-driven rubble rain down.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.
- **6.7** (2.5 s, gameplay): Phase two: Vharok's scales crack with molten light, boss bar shifts to phase 2, he roars at the camera.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.

## Szene 7 – THE STORY (01:35–01:45)

| Shot | Zeit | Typ | Kamera | Einblendung | Sound |
|---|---|---|---|---|---|
| 7.1 | 01:35–01:37 | cinematic | in | – | Solo cello, embers. |
| 7.2 | 01:37–01:40 | gameplay | in | – | Steel slowly drawn from the scabbard. |
| 7.3 | 01:40–01:42 | cinematic | in | – | War horns, army chant. |
| 7.4 | 01:42–01:45 | cinematic | out | – | Distant roar, choir rises. |

**Voice-over / Untertitel**

- `01:35` **ELIRA:** “If Eldoria falls...” — *UT: Wenn Eldoria fällt ...*
- `01:40` **KING ALDRIC:** “...then let it fall with its sword raised.” — *UT: ... dann soll es mit erhobenem Schwert fallen.*

**Shot-Prompts (Unreal-Capture-Vorgabe bzw. KI-Konzeptvideo)**

- **7.1** (2.5 s, cinematic): Princess Elira stands before the burning ruins of the kingdom, wind in her red hair, tears and resolve.  
  Referenzbild: `reference/cast_sheet.png` · Ausschnitt `elira`
- **7.2** (2.5 s, gameplay): The knight draws his sword in a slow, deliberate motion, firelight on his scarred face.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `knight_face`
- **7.3** (2.5 s, cinematic): King Aldric gazes over his assembled army from the castle wall, crown heavy, eyes desperate.  
  Referenzbild: `reference/cast_sheet.png` · Ausschnitt `aldric`
- **7.4** (2.5 s, cinematic): Vharok's silhouette appears again across a blood-red sky above the army.  
  ⚠ Noch keine Konzeptkunst – Look vorher festlegen.

## Szene 8 – FINAL REVEAL (01:45–02:00)

| Shot | Zeit | Typ | Kamera | Einblendung | Sound |
|---|---|---|---|---|---|
| 8.1 | 01:45–01:45 | gameplay | in | – | – |
| 8.2 | 01:45–01:46 | gameplay | right | – | – |
| 8.3 | 01:46–01:46 | gameplay | in | – | – |
| 8.4 | 01:46–01:47 | gameplay | in | – | – |
| 8.5 | 01:47–01:47 | gameplay | in | – | – |
| 8.6 | 01:47–01:48 | gameplay | in | – | – |
| 8.7 | 01:48–01:48 | gameplay | in | – | – |
| 8.8 | 01:48–01:49 | gameplay | in | – | – |
| 8.9 | 01:49–01:51 | title | still | – | Silence. |
| 8.10 | 01:51–01:56 | title | in | – | Final orchestral hit, choir sustain. |
| 8.11 | 01:56–02:00 | title | still | – | Music resolves on a low note, fade out. |

**Voice-over / Untertitel**

- `01:51` **NARRATOR:** “A kingdom will fall. A legend will rise.” — *UT: Ein Königreich wird fallen. Eine Legende wird sich erheben.*

**Shot-Prompts (Unreal-Capture-Vorgabe bzw. KI-Konzeptvideo)**

- **8.1** (0.5 s, gameplay): Montage: knight hero pose.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `knight_front`
- **8.2** (0.5 s, gameplay): Montage: weapon swing.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `weapons`
- **8.3** (0.5 s, gameplay): Montage: Mira draws her bow.  
  Referenzbild: `reference/cast_sheet.png` · Ausschnitt `mira`
- **8.4** (0.5 s, gameplay): Montage: Selene casts a spell.  
  Referenzbild: `reference/cast_sheet.png` · Ausschnitt `selene`
- **8.5** (0.5 s, gameplay): Montage: Sir Rowan in battle.  
  Referenzbild: `reference/cast_sheet.png` · Ausschnitt `rowan`
- **8.6** (0.5 s, gameplay): Montage: shield bash.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `shield`
- **8.7** (0.5 s, gameplay): Montage: Queen Isolde.  
  Referenzbild: `reference/cast_sheet.png` · Ausschnitt `isolde`
- **8.8** (1 s, gameplay): Montage: the knight's eyes.  
  Referenzbild: `reference/knight_sheet.png` · Ausschnitt `knight_eyes`
- **8.9** (1.5 s, title): Sudden hard cut to black. Total silence.
- **8.10** (5 s, title): Official logo animates in: gold metallic lettering with the red dragon emblem, embers drifting.
- **8.11** (4 s, title): COMING 2027 - PC | PLAYSTATION 5 | XBOX SERIES X|S - CREATED BY A SOLO DEVELOPER.
