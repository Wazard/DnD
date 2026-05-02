from docx import Document

doc = Document()

doc.add_heading('Day 4 Quest – Escort Merchant Official', 0)

doc.add_paragraph(
"This quest introduces political tension and the rise of merchant authority.\n"
"It should feel socially dangerous, not combat-focused.\n"
"Players are placed between власть and civilians.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- HOOK ----------------
add_block(
"HOOK – QUEST BOARD",
"""
"Escort required – official transport."

A merchant-appointed official requires escort through the city
to deliver documents to Government Hill.

Pay: 13 silver
Duration: ~4 hours
"""
)


# ---------------- NPC ----------------
add_block(
"NPC – THE OFFICIAL",
"""
Name: Gaius Varro (representative of merchant interests)

Personality:
- Calm
- Condescending
- Completely confident

DIALOGUE:
"You are not here to think. You are here to ensure I arrive."
"""
)


# ---------------- START ----------------
add_block(
"START – MEETING POINT",
"""
Players meet the official near the docks or market district.

He is accompanied by:

- 1–2 guards (loyal to merchants, not city)

IMPORTANT:
They subtly outrank local authority
"""
)


# ---------------- ROUTE ----------------
add_block(
"ROUTE",
"""
MARKET → INNER STREETS → GOVERNMENT HILL

This path crosses:

- crowded civilian areas
- poorer districts
- guarded checkpoints
"""
)


# ---------------- EARLY SIGNS ----------------
add_block(
"EARLY SIGNS",
"""
Players notice:

- Increased guard presence
- Merchants moving freely
- Civilians watching silently

CLUE:

Power balance is shifting
"""
)


# ---------------- SOCIAL PRESSURE ----------------
add_block(
"SOCIAL PRESSURE EVENTS",
"""
Use 1–2 of these:

1) CIVILIAN CONFRONTATION
A man shouts:
"You people take everything!"

Official ignores him

2) SILENT CROWD
Crowd parts, but watches intensely

3) WHISPERED INSULTS
Players hear:
"They protect him…"

GOAL:
Make players uncomfortable
"""
)


# ---------------- MIDWAY INCIDENT ----------------
add_block(
"MIDWAY INCIDENT",
"""
A small group blocks the street.

They are NOT bandits:
- civilians
- possibly rebel sympathizers

DIALOGUE:
"He doesn’t pass."

Tension high, but not immediately violent
"""
)


# ---------------- PLAYER CHOICES ----------------
add_block(
"PLAYER CHOICES",
"""
1) FORCE PASSAGE
- Push through
- Risk escalation

2) NEGOTIATE
- Delay but avoid conflict

3) SIDE WITH CROWD
- Refuse escort

4) FIND ALTERNATE ROUTE
- Slower but safer

IMPORTANT:
Official reacts negatively to delays
"""
)


# ---------------- COMBAT (OPTIONAL) ----------------
add_block(
"COMBAT (IF IT HAPPENS)",
"""
Enemies:

- 3–5 civilians (non-lethal, CR 1/4)
- 1 agitator (CR 1)

Behavior:

- Do not want to kill
- Escalate only if provoked

IMPORTANT:

Combat should feel wrong, not heroic
"""
)


# ---------------- DOCUMENT CLUE ----------------
add_block(
"DOCUMENT CLUE",
"""
If players glimpse documents:

They contain:

- List of "unreliable citizens"
- Names marked for surveillance or restriction

CLUES:

- Random individuals listed
- Some dock workers included

IMPLICATION:

Control is expanding beyond trade
"""
)


# ---------------- ARRIVAL ----------------
add_block(
"ARRIVAL – GOVERNMENT HILL",
"""
Highly guarded.

Official is allowed through quickly.

Players may be:

- dismissed
- paid immediately
- ignored afterward

NPC FINAL LINE:
"You’ve done your job. Try not to concern yourself with matters beyond you."
"""
)


# ---------------- DIEGO INTERACTION ----------------
add_block(
"DIEGO INTERACTION",
"""
If players mention the job:

DIEGO:
"Oh, you’re escorting them now? Great. Next step, you start thinking like them."

If told about the list:

"They’re not controlling goods anymore. They’re controlling people."
"""
)


# ---------------- CLUES SUMMARY ----------------
add_block(
"CLUE SUMMARY",
"""
Players may uncover:

- Merchants gaining political authority
- Civilians growing hostile
- Lists of controlled individuals
- Guards loyal to merchants, not city

INTERPRETATION:

System tightening control
"""
)


# ---------------- OUTCOMES ----------------
add_block(
"OUTCOMES & FFS IMPACT",
"""
SUCCESSFUL ESCORT:
+1 Merchant Power

FAILED / REFUSED:
+1 Rebellion Strength

NEGOTIATED PATH:
No shift, but tension increases
"""
)


# ---------------- MICRO FEEDBACK ----------------
add_block(
"NEXT DAY EFFECTS",
"""
- More guards in streets
- Citizens more quiet or hostile
- Officials moving more freely

VISIBLE CHANGE:

City feels less balanced
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
This is a social tension quest.

DO:
- Make players feel watched
- Avoid making this a combat quest

DO NOT:
- Reveal full corruption yet
- Make the official openly villainous

GOAL FEELING:

"We are helping… but it doesn’t feel right."
"""
)


# SAVE
doc.save("Day4_Escort_Merchant_Official.docx")

print("Escort official quest document created!")