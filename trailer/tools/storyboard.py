"""THE FALL OF MASTER - Gameplay Reveal Trailer (120 s).

Single source of truth for the trailer: shots, on-screen text, gameplay feature
tags, voice-over (EN) with German subtitles, sound cues and the per-shot AI /
Unreal capture prompts. build.py renders the animatic and the docs from this.

Shot fields
  id      scene.shot
  t0, t1  seconds
  kind    "gameplay"  - must be real in-engine player footage in the final cut
          "cinematic" - in-engine cinematic / sequencer shot
          "title"     - typography / logo card
  plate   crop name from crops.py, "pending:<mood>" (no concept art yet),
          "black", "logo" or "end"
  motion  camera move on the plate: in, out, left, right, up, down, still
  shot    English shot description (prompt-ready)
  tag     gameplay feature callout shown in the trailer (must exist in-game!)
  title   big centred on-screen text
  sfx     sound design notes
"""

SCENES = [
    (1, "THE WORLD", 0, 15),
    (2, "THE KNIGHT", 15, 30),
    (3, "OPEN WORLD EXPLORATION", 30, 45),
    (4, "COMBAT SYSTEM", 45, 60),
    (5, "A LIVING WORLD", 60, 75),
    (6, "VHAROK", 75, 95),
    (7, "THE STORY", 95, 105),
    (8, "FINAL REVEAL", 105, 120),
]

SHOTS = [
    # ---------------- SCENE 1 - THE WORLD (cinematic) ----------------
    dict(id="1.1", t0=0, t1=3, kind="title", plate="black", motion="still",
         shot="Pure black. A single low orchestral note swells out of silence.",
         sfx="Sub-bass drone fades in, distant wind."),
    dict(id="1.2", t0=3, t1=9, kind="cinematic", plate="pending:snow", motion="in",
         shot="Slow aerial fly-over above snow-covered mountain peaks at dawn, volumetric fog in the valleys, "
              "the camera glides down toward endless dark forests and a winding silver river.",
         sfx="Low strings enter, wind gusts, a lone horn far away."),
    dict(id="1.3", t0=9, t1=15, kind="cinematic", plate="pending:dusk", motion="in",
         title="A KINGDOM ON THE EDGE OF DESTRUCTION.",
         shot="The camera crests a ridge and reveals Eldoria: a vast medieval capital with towering castle keeps and "
              "thousands of lit windows at dusk. Far on the horizon a dragon silhouette crosses the clouds.",
         sfx="Choir 'ah' swells, a faint distant roar under the music."),

    # ---------------- SCENE 2 - THE KNIGHT (gameplay) ----------------
    dict(id="2.1", t0=15, t1=17.5, kind="gameplay", plate="equipment", motion="right",
         tag="ARMOR CUSTOMIZATION",
         shot="Macro detail pass over the knight's armor: lion-engraved pauldron, etched breastplate, fur collar, "
              "red lion cape, leather belts. Character-editor lighting, slow lateral slide.",
         sfx="Metal plates clinking, leather creak."),
    dict(id="2.2", t0=17.5, t1=20, kind="gameplay", plate="weapons", motion="left",
         tag="WEAPON SELECTION",
         shot="Weapon selection screen: two longswords, a battle axe, a flanged mace and the lion kite shield "
              "rotate on a dark plinth; the cursor highlights the longsword.",
         sfx="UI tick, blade ring."),
    dict(id="2.3", t0=20, t1=23, kind="gameplay", plate="knight_turn", motion="right",
         tag="CHARACTER CUSTOMIZATION",
         shot="The player knight rotates on the character-creator turntable: front, three-quarter, side and back "
              "view, tattered crimson cape with gold lion embroidery.",
         sfx="Cloth rustle, low choir."),
    dict(id="2.4", t0=23, t1=26, kind="gameplay", plate="editor", motion="left",
         tag="CHARACTER CUSTOMIZATION",
         shot="Fast cuts through the character editor: male/female, face types, hair and beard, skin tones, "
              "scars, eye colours; each slider change updates the 3D model live.",
         sfx="Soft UI clicks on the beat."),
    dict(id="2.5", t0=26, t1=28, kind="gameplay", plate="armor_variants", motion="right",
         tag="ARMOR CUSTOMIZATION",
         shot="Armor progression line-up: Beginner leather, Traveller, Knight, Heavy plate, Royal ceremonial, "
              "Legendary endgame armor.",
         sfx="Six heavy metal hits, one per armor set."),
    dict(id="2.6", t0=28, t1=30, kind="gameplay", plate="pending:forest", motion="in",
         tag="FIRST-PERSON / THIRD-PERSON",
         shot="Third-person: the knight walks through a misty medieval forest, cape moving with physics. "
              "Seamless switch to first-person: gauntlets and sword hilt in view, sunbeams through the canopy.",
         sfx="Footsteps on leaves and grass, birds."),

    # ---------------- SCENE 3 - OPEN WORLD EXPLORATION (gameplay) ----------------
    dict(id="3.1", t0=30, t1=33, kind="gameplay", plate="pending:plains", motion="right",
         tag="OPEN WORLD",
         shot="Third-person gameplay: the knight gallops on horseback across wide golden plains toward distant "
              "mountains, HUD minimal, grass bending in the wind.",
         sfx="Horse hooves, wind, strings in motion."),
    dict(id="3.2", t0=33, t1=35.5, kind="gameplay", plate="pending:city", motion="in",
         shot="The player rides through the city gate into a busy medieval street: market stalls, guards, "
              "children running, smoke from chimneys.",
         sfx="Crowd murmur, cart wheels on cobblestone."),
    dict(id="3.3", t0=35.5, t1=37.5, kind="gameplay", plate="borin", motion="in",
         tag="NPC INTERACTION",
         shot="Over-the-shoulder conversation with Borin the dwarf master smith at his forge, interaction "
              "prompt visible.",
         sfx="Anvil strike in the background, Borin laughs."),
    dict(id="3.4", t0=37.5, t1=40, kind="gameplay", plate="pending:ruin", motion="up",
         shot="The knight climbs the broken stairs of an abandoned castle, ivy, collapsed roof, crows lifting off.",
         sfx="Crows, stone debris, echoing steps."),
    dict(id="3.5", t0=40, t1=42.5, kind="gameplay", plate="pending:cave", motion="in",
         shot="First-person: torch in hand, the player enters a dark cave; flickering firelight reveals ancient "
              "carvings and bones.",
         sfx="Torch crackle, dripping water, low drone."),
    dict(id="3.6", t0=42.5, t1=45, kind="gameplay", plate="pending:rain", motion="out",
         tag="DYNAMIC WEATHER",
         shot="The player discovers a hidden village in a valley; time-lapse weather shift from sunshine to "
              "heavy rain, puddles forming, villagers running for cover.",
         sfx="Rain builds to downpour, first thunder."),

    # ---------------- SCENE 4 - COMBAT SYSTEM (gameplay) ----------------
    dict(id="4.1", t0=45, t1=47, kind="gameplay", plate="pending:duel", motion="in",
         tag="MELEE COMBAT",
         shot="Third-person combat: the knight duels an enemy knight in rain, blades clashing, sparks.",
         sfx="Music tempo doubles, sword clash, grunt."),
    dict(id="4.2", t0=47, t1=48.5, kind="gameplay", plate="shield", motion="in",
         tag="BLOCK & COUNTER",
         shot="Shield block absorbs a heavy blow, followed instantly by a counter-attack that staggers the enemy.",
         sfx="Heavy shield impact, counter slash."),
    dict(id="4.3", t0=48.5, t1=50, kind="gameplay", plate="pending:duel", motion="left",
         tag="DODGE",
         shot="Dodge roll under a sweeping axe attack, camera follows the player.",
         sfx="Whoosh, armor rattle, mud splash."),
    dict(id="4.4", t0=50, t1=51.5, kind="gameplay", plate="pending:forest", motion="in",
         tag="ARCHERY",
         shot="First-person archery: the player draws a bow, slight zoom, releases; the arrow hits a bandit.",
         sfx="Bowstring creak, release, thud."),
    dict(id="4.5", t0=51.5, t1=53, kind="gameplay", plate="pending:magic", motion="out",
         tag="MAGIC ABILITIES",
         shot="The player casts an arcane blast; violet energy throws back three enemies.",
         sfx="Magic charge, energy burst."),
    dict(id="4.6", t0=53, t1=55, kind="gameplay", plate="pending:duel", motion="right",
         tag="MULTI-ENEMY COMBAT",
         shot="Wide gameplay shot: the knight fights four enemies at once, target lock switching between them.",
         sfx="Layered clashes, war cries."),
    dict(id="4.7", t0=55, t1=56.5, kind="gameplay", plate="knight_angry", motion="in",
         tag="HIT REACTIONS",
         shot="Close on the knight taking a hit, realistic flinch and recovery, then a furious return strike.",
         sfx="Impact, roar of effort."),
    dict(id="4.8", t0=56.5, t1=60, kind="gameplay", plate="pending:boss", motion="up",
         tag="BOSS BATTLES",
         shot="A giant troll-like monster rises in a ruined arena, boss health bar appears, the knight raises "
              "his shield.",
         sfx="Ground-shaking stomp, monster bellow, music hit."),

    # ---------------- SCENE 5 - A LIVING WORLD (gameplay) ----------------
    dict(id="5.1", t0=60, t1=62.5, kind="gameplay", plate="pending:market", motion="right",
         tag="NPC DAILY ROUTINES",
         shot="Time-lapse of a market square: merchants open stalls at dawn, craftsmen work, guards change "
              "shifts, lanterns lit at night.",
         sfx="Music calms, market ambience, bells."),
    dict(id="5.2", t0=62.5, t1=65, kind="gameplay", plate="borin", motion="out",
         tag="CRAFTING & SMITHING",
         shot="Crafting gameplay at Borin's forge: glowing steel hammered on the anvil, crafting menu shows "
              "the finished longsword.",
         sfx="Hammer on anvil in rhythm, quench hiss."),
    dict(id="5.3", t0=65, t1=67.5, kind="gameplay", plate="malrec", motion="in",
         tag="DIALOGUE CHOICES",
         shot="Dialogue with Lord Malrec, three dialogue options appear on screen; the player hesitates.",
         sfx="Quiet strings, Malrec's voice murmurs."),
    dict(id="5.4", t0=67.5, t1=70, kind="gameplay", plate="pending:house", motion="in",
         tag="PLAYER HOUSING",
         shot="The player unlocks the door of a purchased townhouse and steps into a candle-lit interior.",
         sfx="Key turns, door creak, fireplace."),
    dict(id="5.5", t0=70, t1=72, kind="gameplay", plate="helmets", motion="left",
         tag="INVENTORY & PROGRESSION",
         shot="Inventory and skill tree UI: helmets, armor pieces, a new skill unlocks with a golden glow.",
         sfx="UI chime, level-up sting."),
    dict(id="5.6", t0=72, t1=75, kind="gameplay", plate="pending:winter", motion="out",
         tag="DYNAMIC SEASONS",
         title="YOUR WORLD. YOUR CHOICES. YOUR LEGEND.",
         shot="Same village seen across the seasons: summer, autumn, snowfall, then a thunderstorm with lightning.",
         sfx="Thunder crack on the title, music drops out."),

    # ---------------- SCENE 6 - VHAROK ----------------
    dict(id="6.1", t0=75, t1=79, kind="gameplay", plate="pending:castle_night", motion="in",
         shot="Player POV on the castle battlements at night: a colossal black silhouette rises above the keep, "
              "two glowing ember eyes open in the darkness.",
         sfx="Silence, then a deep growl and a heartbeat drum."),
    dict(id="6.2", t0=79, t1=82, kind="gameplay", plate="pending:dragon", motion="out",
         title="VHAROK",
         shot="VHAROK, the ancient black dragon, unfolds his enormous wings, blotting out the moon; ash and embers "
              "swirl around him.",
         sfx="Massive wing beat, choir fortissimo."),
    dict(id="6.3", t0=82, t1=85, kind="gameplay", plate="pending:fire", motion="right",
         shot="Vharok flies low over the kingdom; a river of fire lights the sky and the city below, banners burn.",
         sfx="Dragon roar, fire roar, wind blast."),
    dict(id="6.4", t0=85, t1=87.5, kind="gameplay", plate="pending:fire", motion="in",
         tag="DRAGON BREATH",
         shot="Boss fight gameplay: Vharok breathes fire across a courtyard, the player sprints and dives behind "
              "a stone pillar.",
         sfx="Fire breath, stone cracking."),
    dict(id="6.5", t0=87.5, t1=90, kind="gameplay", plate="pending:dragon", motion="up",
         tag="AERIAL & GROUND ATTACKS",
         shot="Vharok dives from the sky and slams onto the ground, tail sweep; the player dodges and strikes "
              "the wing.",
         sfx="Ground impact, tail whoosh, sword on scales."),
    dict(id="6.6", t0=90, t1=92.5, kind="gameplay", plate="pending:fire", motion="out",
         tag="DESTRUCTIBLE ENVIRONMENT",
         shot="A watchtower collapses under the dragon's weight, debris and physics-driven rubble rain down.",
         sfx="Stone collapse, crowd screams."),
    dict(id="6.7", t0=92.5, t1=95, kind="gameplay", plate="pending:dragon", motion="in",
         tag="MULTI-PHASE BOSS FIGHT",
         shot="Phase two: Vharok's scales crack with molten light, boss bar shifts to phase 2, he roars at the "
              "camera.",
         sfx="Ear-splitting roar, music cuts."),

    # ---------------- SCENE 7 - THE STORY (cinematic) ----------------
    dict(id="7.1", t0=95, t1=97.5, kind="cinematic", plate="elira", motion="in",
         shot="Princess Elira stands before the burning ruins of the kingdom, wind in her red hair, tears and "
              "resolve.",
         sfx="Solo cello, embers."),
    dict(id="7.2", t0=97.5, t1=100, kind="gameplay", plate="knight_face", motion="in",
         shot="The knight draws his sword in a slow, deliberate motion, firelight on his scarred face.",
         sfx="Steel slowly drawn from the scabbard."),
    dict(id="7.3", t0=100, t1=102.5, kind="cinematic", plate="aldric", motion="in",
         shot="King Aldric gazes over his assembled army from the castle wall, crown heavy, eyes desperate.",
         sfx="War horns, army chant."),
    dict(id="7.4", t0=102.5, t1=105, kind="cinematic", plate="pending:dragon", motion="out",
         shot="Vharok's silhouette appears again across a blood-red sky above the army.",
         sfx="Distant roar, choir rises."),

    # ---------------- SCENE 8 - FINAL REVEAL ----------------
    dict(id="8.1", t0=105, t1=105.5, kind="gameplay", plate="knight_front", motion="in", shot="Montage: knight hero pose."),
    dict(id="8.2", t0=105.5, t1=106, kind="gameplay", plate="weapons", motion="right", shot="Montage: weapon swing."),
    dict(id="8.3", t0=106, t1=106.5, kind="gameplay", plate="mira", motion="in", shot="Montage: Mira draws her bow."),
    dict(id="8.4", t0=106.5, t1=107, kind="gameplay", plate="selene", motion="in", shot="Montage: Selene casts a spell."),
    dict(id="8.5", t0=107, t1=107.5, kind="gameplay", plate="rowan", motion="in", shot="Montage: Sir Rowan in battle."),
    dict(id="8.6", t0=107.5, t1=108, kind="gameplay", plate="shield", motion="in", shot="Montage: shield bash."),
    dict(id="8.7", t0=108, t1=108.5, kind="gameplay", plate="isolde", motion="in", shot="Montage: Queen Isolde."),
    dict(id="8.8", t0=108.5, t1=109.5, kind="gameplay", plate="knight_eyes", motion="in", shot="Montage: the knight's eyes."),
    dict(id="8.9", t0=109.5, t1=111, kind="title", plate="black", motion="still",
         shot="Sudden hard cut to black. Total silence.", sfx="Silence."),
    dict(id="8.10", t0=111, t1=116, kind="title", plate="logo", motion="in",
         shot="Official logo animates in: gold metallic lettering with the red dragon emblem, embers drifting.",
         sfx="Final orchestral hit, choir sustain."),
    dict(id="8.11", t0=116, t1=120, kind="title", plate="end", motion="still",
         shot="COMING 2027 - PC | PLAYSTATION 5 | XBOX SERIES X|S - CREATED BY A SOLO DEVELOPER.",
         sfx="Music resolves on a low note, fade out."),
]

# Voice-over (narrator, English audio) with German subtitles.
VO = [
    (3.5, 8.5, "NARRATOR", "Every kingdom believes it will stand forever.",
     "Jedes Königreich glaubt, es würde ewig bestehen."),
    (9.5, 13.5, "NARRATOR", "Eldoria believed it too.",
     "Auch Eldoria glaubte daran."),
    (15.5, 19.5, "NARRATOR", "But kingdoms are not saved by walls.",
     "Doch Königreiche werden nicht von Mauern gerettet."),
    (20.0, 24.0, "NARRATOR", "They are saved by those who choose to stand.",
     "Sondern von jenen, die sich entscheiden, standzuhalten."),
    (24.5, 28.5, "NARRATOR", "Who will you become?",
     "Wer wirst du sein?"),
    (31.0, 36.0, "NARRATOR", "Ride beyond the borders of the known world.",
     "Reite über die Grenzen der bekannten Welt hinaus."),
    (37.0, 43.0, "NARRATOR", "Every road hides a story. Every ruin, a secret.",
     "Jeder Weg birgt eine Geschichte. Jede Ruine ein Geheimnis."),
    (45.3, 47.3, "NARRATOR", "Steel.", "Stahl."),
    (48.6, 50.4, "NARRATOR", "Skill.", "Geschick."),
    (51.6, 53.4, "NARRATOR", "Sorcery.", "Zauberei."),
    (56.6, 59.8, "NARRATOR", "Master them all... or fall.",
     "Meistere sie alle ... oder falle."),
    (60.5, 64.5, "NARRATOR", "The world does not wait for you.",
     "Die Welt wartet nicht auf dich."),
    (65.0, 69.5, "NARRATOR", "Every choice leaves a mark.",
     "Jede Entscheidung hinterlässt Spuren."),
    (76.0, 79.5, "NARRATOR", "And then... it returned.",
     "Und dann ... kehrte es zurück."),
    (82.2, 86.5, "NARRATOR", "Vharok. The Black Wing. The End of Kings.",
     "Vharok. Die Schwarze Schwinge. Das Ende der Könige."),
    (95.4, 98.8, "ELIRA", "If Eldoria falls...",
     "Wenn Eldoria fällt ..."),
    (100.0, 104.5, "KING ALDRIC", "...then let it fall with its sword raised.",
     "... dann soll es mit erhobenem Schwert fallen."),
    (111.8, 115.8, "NARRATOR", "A kingdom will fall. A legend will rise.",
     "Ein Königreich wird fallen. Eine Legende wird sich erheben."),
]

LOGO_TAGLINE = "A KINGDOM WILL FALL. A LEGEND WILL RISE."
END_LINES = ["COMING 2027", "PC  |  PLAYSTATION 5  |  XBOX SERIES X|S", "CREATED BY A SOLO DEVELOPER."]

STYLE_PREFIX = (
    "Photorealistic Unreal Engine 5 gameplay capture, dark epic medieval fantasy, ultra-detailed PBR materials, "
    "Lumen global illumination, volumetric fog, realistic shadows, physically plausible motion, cinematic colour "
    "grade with desaturated steel blues and deep crimson, 16:9, 4K, 60 fps. "
)
NEGATIVE = ("cartoon, anime, stylised, toy-like, plastic, deformed hands, extra limbs, morphing faces, "
            "changing costume, changing armor, inconsistent dragon design, text artifacts, watermark, flicker")

CHARACTER_BIBLE = {
    "The Knight (player)": "Male, early 30s, dark wavy shoulder-length hair, short stubble beard, fresh scar on the left "
        "cheekbone, brown eyes. Dark blackened steel plate armor with gold trim, lion head engraved on the breastplate, "
        "fur collar, heavily tattered crimson cape with a gold rampant lion on the back, brown leather belts, longsword "
        "and lion kite shield. Reference: reference/knight_sheet.png (front/3-4/side/back).",
    "Princess Elira": "23, long auburn braided hair, green eyes, fine gold circlet and necklace; ivory-gold court gown or "
        "brown travel/captive outfit. Reference: reference/cast_sheet.png row 1 left.",
    "King Aldric": "58, grey-white beard, ornate gold crown with blue gems, fur-trimmed crimson royal mantle over gilded "
        "ceremonial plate. Reference: cast_sheet row 1 right.",
    "Sir Rowan": "61, mentor, long grey hair and beard, worn veteran plate armor and dark cloak. Reference: cast_sheet row 2 left.",
    "Mira": "26, ranger, dark braided hair, scarred cheek, green hooded leather ranger gear, bow. Reference: cast_sheet row 2 right.",
    "Borin": "112, dwarf master smith, massive braided copper-red beard, bald head, leather forge apron. Reference: cast_sheet row 3 left.",
    "Selene": "34, mage, silver-white hair, violet eye make-up, purple and black arcane robes, staff. Reference: cast_sheet row 3 right.",
    "Lord Malrec": "46, antagonist, slicked black hair, sharp features, dark noble plate with crimson and gold court robes. "
        "Reference: cast_sheet row 4 left.",
    "Queen Isolde": "54, auburn hair in an updo, gold crown, emerald and gold gown. Reference: cast_sheet row 4 right.",
    "VHAROK": "Ancient colossal black dragon, matte obsidian scales with fine cracks, glowing ember-orange eyes, torn "
        "membrane wings with bony fingers, long horned skull, in phase 2 molten orange light inside the scale cracks. "
        "NO concept art yet - lock one design sheet before generating any dragon shot.",
}
