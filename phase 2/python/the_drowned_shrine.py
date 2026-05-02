from docx import Document

doc = Document()

doc.add_heading('Phase 2 – Day 13 Secondary Quest: The Drowned Shrine', 0)

doc.add_paragraph(
"This quest foreshadows the cult’s ritual site.\n"
"It should feel dangerous, incomplete, and not meant to be fully explored yet.\n"
"Players can investigate, but not resolve it.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- HOOK ----------------
add_block(
"HOOK – QUEST BOARD / RUMOR",
"""
"Something appears at low tide."

Fishermen report:
- A structure visible only when the water recedes
- Strange lights at night
- No one willing to approach closely

Optional NPC:
"I've sailed these waters for years… that wasn't there before."
"""
)


# ---------------- LOCATION ----------------
add_block(
"LOCATION – COASTAL CLIFFS (LOW TIDE)",
"""
The shrine becomes visible only briefly.

Appearance:
- Stone structure partially submerged
- Covered in algae and salt
- Unnaturally intact

IMPORTANT:
Water level feels wrong, not natural tide behavior
"""
)


# ---------------- ARRIVAL ----------------
add_block(
"ARRIVAL",
"""
Atmosphere:

- Wind inconsistent
- Sound dampened
- Sea unnaturally still

DETAILS:

- No wildlife nearby
- Footprints rarely present
- Air feels heavy

DM NOTE:
Players should feel uneasy immediately
"""
)


# ---------------- STRUCTURE ----------------
add_block(
"SHRINE STRUCTURE",
"""
Players can explore:

1) OUTER PLATFORM
- Slippery stone
- Carved symbols (large scale)

2) ENTRY HALL
- Narrow, partially flooded
- Walls covered in markings

3) LOWER CHAMBER (LIMITED ACCESS)
- Mostly submerged
- Too dangerous to fully explore

IMPORTANT:
Do not allow full exploration safely
"""
)


# ---------------- CLUES ----------------
add_block(
"CLUES",
"""
- Symbols identical to earlier ones (larger, deliberate)
- Black wax residue
- Carvings depicting figures facing the sea

NEW DETAIL:
Symbols form patterns (not random)

IMPLICATION:
This is a designed ritual space
"""
)


# ---------------- EVENT ----------------
add_block(
"CORE EVENTS",
"""
Choose 1–2:

1) WATER MOVEMENT
- Water shifts without wind

2) SHADOW BELOW
- Something large moves under surface

3) SOUND
- Low, rhythmic “breathing”

4) LIGHT FLICKER
- Faint glow from deeper chamber

DM NOTE:
Never reveal the source
"""
)


# ---------------- ENCOUNTERS ----------------
add_block(
"ENCOUNTERS",
"""
OPTIONAL:

- 1–2 Drowned Entities
- Slow, unnatural movement
- Retreat into water if pressured

ENVIRONMENTAL DANGER:

- Rising water
- Slippery footing
- Sudden waves (unnatural)

GOAL:
Pressure players to leave
"""
)


# ---------------- LIMITATION ----------------
add_block(
"LIMITATION – WHY THEY CAN’T FINISH IT",
"""
The shrine becomes inaccessible due to:

- Rising water
- Structural collapse risk
- Increasing danger

IMPORTANT:

Players must feel:
"We could come back later"

DM NOTE:
This is intentional foreshadowing
"""
)


# ---------------- REVELATION ----------------
add_block(
"WHAT PLAYERS LEARN",
"""
- The sea is part of something bigger
- Symbols are not random
- There is a deeper structure below

MISLEADING CONCLUSIONS:

- Ancient ruin
- Lost temple
- Natural phenomenon

TRUE MEANING:

This is tied to the final ritual site
"""
)


# ---------------- AFTERMATH ----------------
add_block(
"AFTERMATH",
"""
When players return later:

- Shrine is gone (submerged)
OR
- Less visible than before

FINAL DETAIL:

Water returns to unnatural stillness

DM LINE:
"It’s like it was never meant to be seen for long."
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
Purpose:

- Foreshadow final dungeon (Sea Caves)
- Reinforce sea horror
- Build anticipation

DO NOT:

- Allow full exploration
- Reveal cult directly
- Resolve mystery

KEY FEELING:

"We are not ready for this place."
"""
)


# SAVE
doc.save("Day13_Drowned_Shrine_Quest.docx")

print("Drowned Shrine document created!")