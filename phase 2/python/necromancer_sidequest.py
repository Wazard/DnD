from docx import Document

doc = Document()

doc.add_heading('Phase 2 – Day 11 Secondary Quest: The Quiet Dead', 0)

doc.add_paragraph(
"This quest appears on Day 11 during Phase 2.\n"
"It is a self-contained investigation centered around the Abandoned Chapel.\n"
"It is NOT connected to the main cult, but may appear to be.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- QUEST BOARD ----------------
add_block(
"QUEST BOARD POST",
"""
"Reliable help needed – merchants behaving strangely"

I run grain deliveries through the outer routes near the old chapel.
Lately, some traders have been… wrong.

They don’t speak, don’t bargain, don’t eat.
One of them stood in the rain for hours without moving.

I don’t care about superstition, but this is bad for business and worse for nerves.

Check the route near the abandoned chapel. Something isn’t right there.

Payment on return.
— Elena Varsi
"""
)


# ---------------- NPC ----------------
add_block(
"QUEST GIVER – ELENA VARSI",
"""
Role: Grain Merchant Widow

Personality:
- Practical
- Observant
- Not superstitious, but uneasy

Dialogue:
- "They don’t blink enough… you notice these things in trade."
- "I tried speaking to one. He just… stared."
- "If they’re sick, fine. If they’re not human, that’s different."

She does NOT suspect necromancy.
"""
)


# ---------------- FLOW ----------------
add_block(
"QUEST FLOW OVERVIEW",
"""
TAVERN → TRADE ROADS → ABANDONED CHAPEL → CRYPT

Players investigate strange merchants and uncover a necromancer operation.
"""
)


# ---------------- TRAVEL ----------------
add_block(
"TRAVEL – TRADE ROADS",
"""
Encounters:

1) Abandoned Cart
- Perfectly arranged goods
- No signs of struggle

2) Silent Merchant
- Walks fixed route repeatedly
- Delayed reactions
- Speaks only if forced

Line:
"Delivery acknowledged."

If attacked:
- Slow, no fear
- Clearly unnatural
"""
)


# ---------------- CHAPEL ----------------
add_block(
"LOCATION – ABANDONED CHAPEL",
"""
Atmosphere:
- Collapsed roof
- Overgrown interior
- Smell of rot and incense

Details:
- Old religious symbols defaced
- Crates stacked with unnatural precision

Findings:
- Multiple inactive "merchants"
- Standing motionless
- No breathing or idle behavior

Hidden:
- Entrance to crypt below
"""
)


# ---------------- ENCOUNTERS ----------------
add_block(
"ENCOUNTERS",
"""
Inside Chapel:

- 2–4 inactive undead (non-hostile unless disturbed)
- 1 active carrier moving goods

Combat Style:
- Slow
- Relentless
- No tactics

Important:
These are tools, not guards
"""
)


# ---------------- CRYPT ----------------
add_block(
"CRYPT – RITUAL CHAMBER",
"""
Players discover:

- Necromantic circle
- Body prepared in center (Lucan’s wife)
- Supplies from crates

Visual:
- Weak pulsing energy
- Improvised ritual setup

Important:
This mirrors the cult visually, but is unrelated
"""
)


# ---------------- NECROMANCER ----------------
add_block(
"NECROMANCER – LUCAN",
"""
Personality:
- Calm
- Exhausted
- Not hostile initially

Goal:
Revive his dead wife

Dialogue:
- "I am not your enemy."
- "I just need more time."
- "She deserves to live again."

Important:
He does NOT know about the cult or larger events
"""
)


# ---------------- REVEAL ----------------
add_block(
"REVEAL – THE TRUTH",
"""
The "merchants" are undead used for transport.

They:
- Follow routes perfectly
- Do not eat or sleep
- Deliver goods without error

Twist:
Some of these goods have reached rebel supply lines

Meaning:
Rebels unknowingly benefited from undead logistics
"""
)


# ---------------- PLAYER CHOICES ----------------
add_block(
"PLAYER CHOICES",
"""
1) STOP LUCAN
- Kill or capture him
- Destroy ritual
→ Undead collapse

2) LET HIM CONTINUE
- Ritual progresses off-screen
→ Unknown consequences

3) NEGOTIATE
- He may delay
- Shares limited info

Important:
No connection to main plot is revealed
"""
)


# ---------------- CONSEQUENCES ----------------
add_block(
"CONSEQUENCES",
"""
If Ignored:
- Undead merchants continue operating
- Minor world flavor change only

If Stopped:
- Slight improvement to stability
- Rebels lose some supply flow

If Completed:
- Lucan disappears
- Rumors of something unnatural wandering

No major impact on main storyline
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
Purpose of this quest:

- Misdirect players
- Add moral complexity
- Show smaller-scale horror

Key Idea:
Not all horrors are connected

Let players believe it ties into the main plot—then reveal it doesn’t

Tone:
Quiet, tragic, unsettling
"""
)


# SAVE FILE
doc.save("Day11_Necromancer_Quest.docx")

print("Document created successfully!")