from docx import Document

doc = Document()

doc.add_heading('Day 16 – Diego Kidnapping Scene (Playable Sequence)', 0)

doc.add_paragraph(
"This is a real-time playable event.\n"
"Players can interfere, fight, and track Diego.\n"
"They should feel like they ALMOST saved him.\n"
"He is NOT salvageable.\n"
)


def add_block(title, location, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(f"Location: {location}\n")
    doc.add_paragraph(content)


# ---------------- TRIGGER ----------------
add_block(
"TRIGGER – STARTING THE SCENE",
"TAVERN / CITY",
"""
Trigger this when:

- Players ask about Diego
- OR visit docks/cliffs
- OR enough time has passed in the day

NPC INFO:
- "He hasn’t been seen since yesterday"
- "He was heading to the coast again"

OPTIONAL HOOK:
A fisherman says:
"He was arguing with someone… but I didn’t see anyone."

DM NOTE:
Create urgency but no certainty.
"""
)


# ---------------- TRACKING ----------------
add_block(
"MORNING – TRACKING DIEGO",
"DOCKS",
"""
Players can investigate:

CLUES:
- Diego’s footprints (erratic, pacing)
- Symbols scratched repeatedly
- One dropped note: "Too late?"

ENCOUNTER:
2 Dock Thugs

DIALOGUE:
- "You shouldn’t be asking questions"

COMBAT:
Easy fight

IMPORTANT:
One thug tries to ESCAPE toward cliffs

DM NOTE:
If players stop him → gain time advantage later
If he escapes → cult is alerted early
"""
)


# ---------------- TRANSITION ----------------
add_block(
"AFTERNOON – MOVEMENT TO CLIFFS",
"TRADE ROADS → COASTAL CLIFFS",
"""
Atmosphere:

- Wind stronger than usual
- Fewer civilians
- Tension rising

ENCOUNTER:
Cult Scout (1)

BEHAVIOR:
- Observes from distance
- Runs if spotted

IF CAUGHT:
- "You are already seen."

DM NOTE:
This determines how prepared the cult is later.
"""
)


# ---------------- ARRIVAL ----------------
add_block(
"LATE AFTERNOON – CLIFFS",
"COASTAL CLIFFS",
"""
Players find:

- Clear struggle signs
- Blood drops (not lethal)
- Drag marks downward

IMPORTANT DETAIL:
Diego resisted HARD

AUDIO:
Faint chanting below

DM NOTE:
Give players a moment to realize they are close.
"""
)


# ---------------- DESCENT ----------------
add_block(
"DESCENT – THE RACE",
"CLIFF PATH → SEA CAVES",
"""
This is a TIME-SENSITIVE sequence.

Players descend while:

- Hearing movement ahead
- Seeing flickering light

OBSTACLES:
- Narrow path (DEX checks optional)
- Falling rocks
- Slippery ground

FAILURES:
- Slow players down

SUCCESS:
- They arrive earlier (but still too late)

DM NOTE:
Make them feel like speed matters.
"""
)


# ---------------- FIRST CONTACT ----------------
add_block(
"FIRST CONTACT",
"SEA CAVE ENTRANCE",
"""
Players see:

- 3 cultists dragging Diego
- Diego is conscious but weak

DIEGO:
- "NO—NO—DON’T COME DOWN!"

COMBAT STARTS

ENEMIES:
- 3 Cultists (light)
- 1 Enforcer (stronger)

GOAL:
Cultists delay, NOT win

IMPORTANT:
After 2 rounds → reinforcements approaching

DM NOTE:
Players should win this fight.
"""
)


# ---------------- MID SCENE TWIST ----------------
add_block(
"MID SCENE – FALSE HOPE",
"CAVE MIDWAY",
"""
If players win quickly:

They can reach Diego.

INTERACTION:

Diego grabs a player:
- "Non dovevate venire… è troppo tardi…"

He is TERRIFIED.

THEN:

Chanting intensifies deeper inside.

NEW ENEMIES ARRIVE:
- 4 cultists
- 1 marked cultist (symbol carved into skin)

DM NOTE:
This creates the illusion they can still save him.
"""
)


# ---------------- FINAL MOMENT ----------------
add_block(
"FINAL MOMENT – THE LOSS",
"DEEP CAVE EDGE",
"""
As players push forward:

They reach a ritual chamber edge.

THEY SEE:

- Diego being pulled into circle
- Aelius present (at distance, not fully engaged)

IMPORTANT:

Players can:
- Dash
- Attack
- Interrupt

BUT:

RITUAL TRIGGERS ANYWAY

EVENT:

- Light distortion
- Sound collapse
- Diego disappears / is taken / transformed out of reach

NO BODY LEFT

DM DESCRIPTION:
"You're just a moment too late."

Make it feel like:
- One more turn could have changed it
"""
)


# ---------------- FINAL ENCOUNTER ----------------
add_block(
"FINAL ENCOUNTER",
"CAVE EXIT",
"""
After ritual:

Enemies panic / withdraw

OR

Fight defensively

ENEMIES:
- Remaining cultists
- Possibly unstable magic effects

OPTION:
Players can pursue → leads nowhere

DM NOTE:
Do NOT allow reaching Diego
"""
)


# ---------------- AFTERMATH ----------------
add_block(
"AFTERMATH",
"CLIFFS / RETURN",
"""
Silence.

No Diego.

Only:

- Marks on ground
- Residual symbol
- Echo of chanting

PLAYER FEELING:
"I almost had him"

IMPORTANT:
If they performed well:

Reward with:
- Extra clues
- More knowledge

BUT NEVER:
Success in saving Diego
"""
)


# ---------------- HIDDEN DESIGN ----------------
add_block(
"DM DESIGN NOTES",
"DM ONLY",
"""
WHY THIS WORKS:

- Players win fights → feel capable
- They track correctly → feel smart
- They move fast → feel efficient

BUT:

Outcome is locked by timing illusion

KEY TECHNIQUE:

Always let them be:
"One step behind, not blocked"

Never:
"You can't do this"

Always:
"You almost did"
"""
)


# SAVE
doc.save("Diego_Kidnapping_Scene_Day16.docx")

print("Diego kidnapping scene created!")