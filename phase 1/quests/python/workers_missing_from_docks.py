from docx import Document

doc = Document()

doc.add_heading('Day 3 Quest – Workers Missing from the Docks', 0)

doc.add_paragraph(
"This quest investigates the disappearance of dock workers.\n"
"It should feel grounded, uncertain, and slightly unsettling.\n"
"The supernatural element is optional and only occurs if players linger too long.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- HOOK ----------------
add_block(
"HOOK – QUEST BOARD",
"""
"Workers missing from the docks."

Several dock workers have failed to report for duty.
Last seen near late-night unloading operations.

Pay: 11 silver
Duration: ~5 hours
"""
)


# ---------------- START ----------------
add_block(
"START – TAVERN / DOCKS",
"""
Workers and sailors are already talking about it.

NPC (Dock Foreman):
"They don’t just vanish. Not like this."

Tone:
Concerned, not panicked
"""
)


# ---------------- LOCATION FLOW ----------------
add_block(
"LOCATION FLOW",
"""
DOCKS → STORAGE AREAS → BACK ALLEYS → WATER EDGE

Optional extension:
COASTAL PATH (if players track further)
"""
)


# ---------------- DOCKS INVESTIGATION ----------------
add_block(
"DOCKS INVESTIGATION",
"""
Players can:

- Question workers
- Check last known shifts
- Inspect unloading zones

CLUES:

- Workers last seen handling specific cargo
- Same merchant seal as previous quest
- One worker mentioned "strange crates"

DIALOGUE:
"They were working late. Didn’t finish unloading."
"""
)


# ---------------- STORAGE AREA ----------------
add_block(
"STORAGE AREA",
"""
Signs of disturbance:

- Crates slightly moved
- One broken open

INSIDE:

- Salt residue
- Black wax traces (symbol partially visible)

CLUES:

- Same material as missing cargo quest
- Workers likely interacted with this cargo
"""
)


# ---------------- TRACKING ----------------
add_block(
"TRACKING THE MISSING WORKERS",
"""
Players find:

- Drag marks
- Footprints (multiple directions)

Important:

Some tracks lead toward:
- Water edge
Others:
- Into narrow alleys

INTERPRETATION OPTIONS:

- Abduction
- Escape
- Conflict
"""
)


# ---------------- WATER EDGE ----------------
add_block(
"WATER EDGE",
"""
Evidence:

- Scuffed ground
- Rope fibers
- Blood traces (small amounts)

SEA DETAIL:

Water unnaturally still

If observed closely:
Ripples behave slightly delayed

CLUE:

Something was taken… or something entered the water
"""
)


# ---------------- OPTIONAL SOCIAL ENCOUNTER ----------------
add_block(
"OPTIONAL ENCOUNTER – REBEL CONTACT",
"""
Players may encounter a rebel sympathizer.

DIALOGUE:
"They weren’t taken by us."

"They were messing with things they shouldn’t have touched."

Ambiguous:
Rebels deny involvement
"""
)


# ---------------- OPTIONAL CULT HINT ----------------
add_block(
"OPTIONAL CULT HINT",
"""
If players inspect symbols:

They notice:

- Same recurring mark
- Carved, not painted

CLUE:

This is intentional marking, not random graffiti
"""
)


# ---------------- TIME EXTENSION EVENT ----------------
add_block(
"TIME TRIGGER – IF PLAYERS STAY +3 HOURS",
"""
Late night.

The docks grow silent.

EVENT:

The missing workers return.

But:

- Slow movement
- Unresponsive
- Eyes unfocused

They begin walking…

Direction:
Toward the coastal path → abandoned chapel

IMPORTANT:

They do NOT attack unless provoked
"""
)


# ---------------- UNDEAD ENCOUNTER ----------------
add_block(
"UNDEAD ENCOUNTER (OPTIONAL)",
"""
If players intervene:

Enemies:

- 2–4 reanimated workers (reskinned zombies, CR 1/4)

Behavior:

- Ignore players initially
- Continue moving toward chapel
- Attack only if blocked or harmed

GOAL:

Create unease, not combat focus
"""
)


# ---------------- PLAYER CHOICES ----------------
add_block(
"PLAYER CHOICES (UNDEAD EVENT)",
"""
Players may:

- Follow them
- Stop them
- Ignore them

IMPORTANT:

Stopping them reveals nothing immediate

Following them leads toward:
Future location (chapel)
"""
)


# ---------------- CLUES SUMMARY ----------------
add_block(
"CLUE SUMMARY",
"""
Players may uncover:

- Workers tied to specific cargo
- Same merchant seal recurring
- Strange residue (salt + wax)
- Tracks toward water and inland
- Optional: unnatural behavior (if event triggers)

INTERPRETATIONS:

- Rebel involvement
- Smuggling gone wrong
- Something worse (unclear)
"""
)


# ---------------- DIEGO INTERACTION ----------------
add_block(
"DIEGO INTERACTION",
"""
If told about missing workers:

DIEGO:
"Yeah, they disappear. Then what? Nobody asks?"

If told about them returning:

(long pause)

"...No. That’s not normal. That’s really not normal."
"""
)


# ---------------- OUTCOMES ----------------
add_block(
"OUTCOMES & FFS IMPACT",
"""
IGNORE / FAIL:
+1 Cult Progress

INVESTIGATE THOROUGHLY:
No immediate shift, but unlocks pattern recognition

FOLLOW UNDEAD:
Early access to chapel clue chain
"""
)


# ---------------- MICRO FEEDBACK ----------------
add_block(
"NEXT DAY EFFECTS",
"""
- More missing person rumors
- Dock workers uneasy
- Fewer people working night shifts

If undead event triggered:

- Rumors of "people walking at night"
- Dismissed by most NPCs
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
This is a transition quest.

DO:
- Keep main focus grounded
- Make undead event optional and eerie

DO NOT:
- Turn this into a combat-heavy quest
- Confirm supernatural explanation

GOAL FEELING:

"Something is very wrong… but we don’t understand it yet."
"""
)


# SAVE
doc.save("Day3_Workers_Missing_Quest.docx")

print("Workers missing quest document created!")