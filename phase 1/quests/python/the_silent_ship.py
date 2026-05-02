from docx import Document

doc = Document()

doc.add_heading('Day 3 – Secondary Quest: The Silent Ship', 0)

doc.add_paragraph(
"This quest introduces maritime horror and early cult foreshadowing.\n"
"It should feel isolated, unexplained, and deeply unsettling.\n"
"It does NOT confirm the cult yet.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- HOOK ----------------
add_block(
"HOOK – QUEST BOARD / RUMOR",
"""
"Ship arrived at dawn. No crew."

A merchant vessel drifted into harbor overnight.

Dock workers report:
- No signs of struggle
- Cargo intact
- No crew present

Optional NPC (Dock Worker):
"That ship shouldn't have made it here on its own."
"""
)


# ---------------- ARRIVAL ----------------
add_block(
"MORNING – DOCKS INVESTIGATION",
"""
Players arrive at the docks.

Atmosphere:
- Workers keeping distance
- Guards unsure what to do

DETAILS:
- Ship perfectly docked (unnatural)
- No damage
- No blood

PASSIVE CLUES:
- Ropes tied correctly… but no one did it
- Water around ship unusually still

DM NOTE:
Start normal → slowly introduce unease
"""
)


# ---------------- BOARDING ----------------
add_block(
"BOARDING THE SHIP",
"""
Everything appears normal at first.

INSIDE:
- Cargo untouched
- Personal belongings left behind
- Meals partially eaten

STRANGE DETAILS:
- No signs of panic
- No escape attempts

IMPORTANT:
This is wrong in a subtle way
"""
)


# ---------------- LOGBOOK ----------------
add_block(
"THE LOGBOOK",
"""
Located in captain’s quarters.

Last entries:

- Weather calm
- Crew uneasy
- Reports of "something below"

FINAL ENTRY (cut mid-sentence):
"It’s in the—"

No ink spill, no struggle.

DM NOTE:
Do NOT explain this
"""
)


# ---------------- LOWER DECK ----------------
add_block(
"LOWER DECK / HOLD",
"""
Atmosphere shifts:

- Colder air
- Damp surfaces
- Faint smell of salt and rot

CLUES:

- Strange residue (black, wax-like)
- Faint symbol carved into wood
- Crates slightly moved… but no one present

OPTIONAL:

Sound from below (very faint)
"""
)


# ---------------- EVENT ----------------
add_block(
"CORE EVENT",
"""
Choose one or combine:

1) SOUND IN THE HULL
- Knocking from below waterline
- Stops when investigated

2) SHADOW IN WATER
- Something moves under the ship
- Never fully visible

3) OBJECT FALLS
- No one touched it

DM NOTE:
Keep subtle. No full reveal.
"""
)


# ---------------- ENCOUNTER ----------------
add_block(
"OPTIONAL ENCOUNTER",
"""
1–2 Drowned Crew (undead-like but not fully)

BEHAVIOR:
- Slow
- Silent
- Do not pursue far

IMPORTANT:
They are NOT typical undead
Do not explain what they are
"""
)


# ---------------- REVELATION ----------------
add_block(
"WHAT PLAYERS LEARN",
"""
- Crew vanished suddenly
- Something was below the ship
- Symbol matches previous clues (if noticed)

MISLEADING CONCLUSIONS:
- Sea monster
- Curse
- Smuggling gone wrong

TRUE CONNECTION:
Early cult / sea influence
"""
)


# ---------------- AFTERMATH ----------------
add_block(
"AFTERMATH",
"""
Authorities response:
- Ship quarantined or quietly removed

Dock workers:
- Refuse to talk about it

FINAL DETAIL:

Water around the ship remains still…

even when disturbed

DM LINE:
"It should ripple. It doesn’t."
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
Purpose:
- Introduce sea horror early
- Reinforce symbol pattern
- Create unease without answers

DO NOT:
- Confirm cult
- Show clear enemy
- Resolve mystery

Players should leave with:
"What the hell was that?"
"""
)


# SAVE
doc.save("Day3_Silent_Ship_Quest.docx")

print("Silent Ship document created!")