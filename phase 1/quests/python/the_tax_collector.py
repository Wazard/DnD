from docx import Document

doc = Document()

doc.add_heading('Phase 1 – Day 7 Secondary Quest: The Tax Collector', 0)

doc.add_paragraph(
"This quest introduces Varro’s indirect control over the city.\n"
"It presents a moral choice: support order or expose corruption.\n"
"Nothing supernatural is involved.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- HOOK ----------------
add_block(
"HOOK – QUEST BOARD",
"""
"Assistance Required – Tax Enforcement"

A government tax agent requires assistance collecting overdue payments
in the Market District and surrounding areas.

Some citizens have resisted.

Payment guaranteed upon completion.
"""
)


# ---------------- NPC ----------------
add_block(
"KEY NPC – TAX COLLECTOR",
"""
Name: Cassian Rulfo

Role:
Official tax agent

Personality:
- Calm
- Polite but firm
- Never raises voice

Dialogue:
- "I am only doing my duty."
- "The system must function."
- "Without order, there is nothing."

IMPORTANT:
He believes he is justified
"""
)


# ---------------- SECRET ----------------
add_block(
"HIDDEN TRUTH",
"""
Cassian is secretly working under Varro’s influence.

Taxes are:
- Increased unfairly
- Targeting specific individuals
- Used to consolidate control

He may not fully realize the extent of corruption
"""
)


# ---------------- FLOW ----------------
add_block(
"QUEST FLOW",
"""
TAVERN → MARKET DISTRICT → MULTIPLE COLLECTION POINTS

Players accompany Cassian while he collects payments.

They witness:
- Fear
- Resentment
- Quiet resistance
"""
)


# ---------------- COLLECTION 1 ----------------
add_block(
"COLLECTION POINT 1 – SMALL SHOP",
"""
Owner:
Elderly shopkeeper

Situation:
Cannot pay full tax

Dialogue:
- "I already paid last month…"
- "This isn’t right"

CASSIAN:
- Calmly insists on payment

PLAYER OPTIONS:
- Force payment
- Cover cost
- Let it go

CLUE:
Receipt shows altered numbers
"""
)


# ---------------- COLLECTION 2 ----------------
add_block(
"COLLECTION POINT 2 – FAMILY HOME",
"""
Situation:
Family hiding valuables

TENSION:
- Emotional scene
- Children present

CASSIAN:
- Still calm
- Applies pressure

OPTIONAL EVENT:
Neighbor intervenes

CLUE:
Tax targets seem selective, not random
"""
)


# ---------------- COLLECTION 3 ----------------
add_block(
"COLLECTION POINT 3 – MERCHANT",
"""
Merchant reacts aggressively

DIALOGUE:
- "This isn’t tax—it’s theft!"

ESCALATION:
- Possible fight (non-lethal)

IMPORTANT:
Merchant mentions Varro indirectly:
"Funny how all this started when HE got involved"

CLUE:
Direct link to Varro influence
"""
)


# ---------------- INVESTIGATION ----------------
add_block(
"INVESTIGATION OPTIONS",
"""
Players may:

- Examine records
- Question Cassian
- Compare tax demands

DISCOVER:

- Inconsistent taxation
- Targeted individuals
- Increased rates without explanation

IMPORTANT:
Corruption is systemic, not chaotic
"""
)


# ---------------- PLAYER CHOICES ----------------
add_block(
"PLAYER CHOICES",
"""
1) SUPPORT CASSIAN
- Help enforce collections
- Maintain order

RESULT:
- Citizens suffer
- Varro influence grows

2) OPPOSE CASSIAN
- Refuse to collect
- Protect citizens

RESULT:
- Conflict with authorities
- Reduced trust in system

3) EXPOSE CORRUPTION
- Present evidence
- Turn people against system

RESULT:
- Cassian shaken
- Seeds rebellion support
"""
)


# ---------------- ENCOUNTERS ----------------
add_block(
"ENCOUNTERS",
"""
- Angry civilians (social conflict)
- Merchant confrontation (possible combat)
- Guards arriving if situation escalates

COMBAT STYLE:
- Short
- Chaotic
- Avoid lethal outcomes if possible
"""
)


# ---------------- OUTCOME ----------------
add_block(
"OUTCOMES",
"""
If players SUPPORT:
- Varro gains strength
- Citizens grow resentful

If players OPPOSE:
- Public support increases
- Authorities take notice

If players EXPOSE:
- Cassian questions his role
- Rumors spread quickly

IMPACT:
Affects merchant power variable in ending
"""
)


# ---------------- ATMOSPHERE ----------------
add_block(
"ATMOSPHERE",
"""
Tone:
- Grounded
- Tense
- Uncomfortable

No horror here—only human pressure

Players should feel:
"This is wrong… but legal"
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
Purpose:

- Show Varro’s control without showing Varro
- Create moral ambiguity
- Ground the campaign before escalation

IMPORTANT:

Do NOT make Cassian evil

He is part of the system

FINAL LINE OPTION:

Cassian, quietly:
"If this is wrong… then everything is."
"""
)


# SAVE
doc.save("Day7_Tax_Collector_Quest.docx")

print("Tax Collector document created!")