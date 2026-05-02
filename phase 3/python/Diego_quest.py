from docx import Document

doc = Document()

doc.add_heading('Diego Quest 3 – "NON SCENDETE DA SOLI"', 0)

doc.add_paragraph(
"This is Diego’s final quest.\n"
"It should feel wrong immediately.\n"
"Players should sense something is off before leaving the tavern.\n"
)


def add_block(title, location, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(f"Location: {location}\n")
    doc.add_paragraph(content)


# ---------------- QUEST BOARD ----------------
add_block(
"QUEST BOARD POST",
"TAVERN",
"""
Il foglio è scritto male, strappato, macchiato.

NON scendete da soli

Non è il mare
Non è il vento
Non sono loro

È sotto

I simboli NON segnano i posti
Segnano NOI

Se leggete questo io NON sono dove dovrei essere

Non scendete
Non scendete
Non scendete

— D
"""
)


# ---------------- EVENING ----------------
add_block(
"EVENING – SOMETHING IS WRONG",
"TAVERN",
"""
Diego is NOT present.

TAVERNKEEPER:
- "Era qui prima… agitato… poi è uscito di corsa"

OTHER NPCS:
- "Stava parlando da solo"
- "Diceva che lo stavano guardando"

STRANGE DETAIL:
- The note was not on the board earlier
- No one saw him post it

OPTIONAL CLUE:
- Ink still slightly wet

DM NOTE:
Let players feel unease BEFORE action.
"""
)


# ---------------- INVESTIGATION IN TAVERN ----------------
add_block(
"EVENING – INVESTIGATING THE NOTE",
"TAVERN",
"""
PLAYERS CAN:

1) STUDY NOTE
- Writing deteriorates toward the end
- Repeated phrases: "NON SCENDETE"

2) ASK AROUND
- Diego mentioned "they see through the marks"

3) CHECK HIS ROOM (if exists)
- Signs of rushed exit
- Symbols drawn repeatedly on paper

CRITICAL CLUE:
"Symbols mark people, not places"

This is HUGE. Do not emphasize it too much.
"""
)


# ---------------- TRAVEL ----------------
add_block(
"NIGHT – URGENT TRAVEL",
"TAVERN → DOCKS → COASTAL CLIFFS",
"""
Atmosphere:

- Fewer people than before
- Some areas completely empty
- Wind inconsistent

OPTIONAL EVENT:
- A figure watching the party, then gone

DIALOGUE MEMORY (players recall Diego):
- "Mi hanno quasi visto…"
- "Non dovevo venire da solo…"
"""
)


# ---------------- DOCKS PASS ----------------
add_block(
"NIGHT – PASSING THE DOCKS",
"DOCKS",
"""
Things have changed:

- Less activity than before
- Some crates abandoned
- Symbols more visible

IMPORTANT:
One symbol is marked over another (layered)

IMPLICATION:
Something escalated quickly
"""
)


# ---------------- CLIFFS ----------------
add_block(
"NIGHT – CLIFFS RETURN",
"COASTAL CLIFFS",
"""
Atmosphere worse than before:

- Breathing sound louder
- Sea still completely motionless
- No wildlife

NEW DETAIL:
- Footprints: Diego’s (erratic path)

DIEGO TRACE:
- He slipped multiple times
- He was running
"""
)


# ---------------- DESCENT ----------------
add_block(
"NIGHT – DESCENT PATH",
"CLIFFS → SEA CAVES",
"""
Players find:

- Scratches in rock (human, frantic)
- Broken lantern
- Blood (small amount)

CHOICE:
- Turn back
- Continue down

DM NOTE:
Let them hesitate here.
"""
)


# ---------------- CORE EVENT ----------------
add_block(
"NIGHT – CORE EVENT",
"SEA CAVE ENTRANCE",
"""
WHAT THEY FIND:

- Signs of struggle
- Drag marks deeper inside
- One of Diego’s belongings (cloak, note, etc.)

OPTIONAL:
Faint voice deeper inside (not clearly Diego)

OR:

They hear chanting

OR:

Silence… then breathing

DO NOT SHOW DIEGO
"""
)


# ---------------- ENCOUNTER ----------------
add_block(
"NIGHT – ENCOUNTER",
"CAVE EDGE",
"""
- 3–5 cultists
- More organized than before
- Defensive but aggressive if pushed

SPECIAL:
One cultist has a symbol carved into skin

IF CAPTURED:
- Speaks in fragments
- "Too late"
- "Marked already"

DM NOTE:
This is the first time cult feels real
"""
)


# ---------------- REVELATION ----------------
add_block(
"LATE NIGHT – REALIZATION",
"CAVE / EXIT",
"""
PLAYERS SHOULD REALIZE:

- Diego was right
- Symbols are not just locations
- People are being tracked / chosen

IMPORTANT:
This connects EVERYTHING retroactively

DIEGO FINAL IMPACT:
He is gone because he understood
"""
)


# ---------------- AFTERMATH ----------------
add_block(
"AFTERMATH",
"RETURN / SILENCE",
"""
No resolution.

No body.

No confirmation.

ONLY absence.

FINAL IMAGE:
The sea is still.

The breathing continues.

DM LINE:
"You feel like something noticed you… and chose not to act."
"""
)


# ---------------- HIDDEN MECHANICS ----------------
add_block(
"HIDDEN MECHANICS",
"DM ONLY",
"""
Players gain:

MARKED AWARENESS

Effects:
- They suspect they may be watched
- Increased paranoia
- Cult may begin reacting to them

FLAG:
Players are now part of the system
"""
)


# SAVE
doc.save("Diego_Quest_3_COMPLETE.docx")

print("Diego Quest 3 document created!")