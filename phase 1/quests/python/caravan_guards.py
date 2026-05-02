from docx import Document

doc = Document()

doc.add_heading('Day 1–3 Quest – Caravan Guards (Grain Transport)', 0)

doc.add_paragraph(
"This quest appears simple: escort a grain caravan.\n"
"It introduces food scarcity, early rebellion behavior, and moral ambiguity.\n"
"Combat is possible but not guaranteed.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- HOOK ----------------
add_block(
"HOOK – QUEST BOARD",
"""
"Caravan guards needed – grain transport."

A merchant caravan requires protection while transporting grain
from the outer roads into the city.

Pay: 12 silver
Duration: ~6 hours
"""
)


# ---------------- START ----------------
add_block(
"START – TAVERN / DEPARTURE",
"""
Players meet the caravan leader near the docks or city gate.

NPC: Lucius Maro (caravan handler)

Personality:
- Practical
- Slightly nervous
- Focused on delivery

DIALOGUE:
"Just get us there. No delays, no trouble."
"""
)


# ---------------- ROUTE ----------------
add_block(
"ROUTE",
"""
TRADE ROADS → OUTER FARMLAND → RETURN TO CITY

Key Features:

- Dry fields
- Sparse farmers
- Less traffic than expected

IMPORTANT DETAIL:
Food supply already feels unstable
"""
)


# ---------------- TRAVEL EVENTS ----------------
add_block(
"TRAVEL EVENTS (NON-COMBAT)",
"""
Use 1–2 of these:

1) Empty farmland
- Crops poorly maintained
- No workers present

2) Abandoned cart
- Broken wheel
- No signs of struggle

3) Silent road
- Unnaturally quiet stretch
- No animals

CLUE:
Something is disrupting normal trade routes
"""
)


# ---------------- CORE ENCOUNTER ----------------
add_block(
"CORE ENCOUNTER – REBEL INTERCEPTION",
"""
Midway through journey:

A small group blocks the road.

Rebels (not bandits)

They are:
- Poorly equipped
- Tired
- Desperate

DIALOGUE:
"We’re not here to kill anyone. We just need the food."
"""
)


# ---------------- PLAYER CHOICES ----------------
add_block(
"PLAYER CHOICES",
"""
1) DEFEND THE CARAVAN
- Fight rebels
- Ensure delivery

2) NEGOTIATE
- Offer partial supplies
- Avoid combat

3) SIDE WITH REBELS
- Allow them to take grain
- Possibly stage fake attack

4) INTIMIDATE / DISPERSE
- Force rebels away without killing

IMPORTANT:
No option is clearly “correct”
"""
)


# ---------------- COMBAT ----------------
add_block(
"COMBAT (IF IT HAPPENS)",
"""
Enemies:

- 3–4 rebels (CR 1/2)
- 1 leader (CR 1)

Style:
- Non-lethal intent
- Low morale

Behavior:
- Retreat if losing
- Avoid killing players

GOAL:
Feel like conflict, not slaughter
"""
)


# ---------------- CLUES ----------------
add_block(
"CLUES",
"""
Players may notice:

- Rebels are starving, not greedy
- Grain is being transported in large quantities
- Caravan is guarded more heavily than expected

OPTIONAL DETAIL:
Some crates marked with merchant seal seen in docks quest

IMPLICATION:
Food flow is controlled
"""
)


# ---------------- DELIVERY ----------------
add_block(
"RETURN TO CITY",
"""
If caravan arrives safely:

- Warehouse receives goods quickly
- Guards present

NPC REACTION:
"Good. We needed this."

If caravan delayed or attacked:

- Tension increases
- Blame placed quickly
"""
)


# ---------------- DIEGO INTERACTION ----------------
add_block(
"DIEGO INTERACTION (OPTIONAL)",
"""
If players mention rebels:

DIEGO:
"Yeah, sure, they’re the problem. Not the guys hoarding everything, right?"

If told about grain:

"They control the food, they control everything. Basic stuff."
"""
)


# ---------------- OUTCOMES ----------------
add_block(
"OUTCOMES & FFS IMPACT",
"""
DEFEND CARAVAN:
+1 Merchant Power
Rebels weaken slightly

HELP REBELS:
+1 Rebellion Strength
Merchant loses minor influence

NEGOTIATE:
No major shift, but tension increases

IGNORE / FAIL:
Food scarcity worsens (visible next day)
"""
)


# ---------------- FOLLOW-UP EFFECTS ----------------
add_block(
"NEXT DAY EFFECTS (MICRO-FEEDBACK)",
"""
Depending on outcome:

- Market prices change
- More/fewer guards visible
- Citizens comment on food availability

EXAMPLES:

"Prices went up again today."
"Heard another caravan got hit."
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
This quest introduces moral ambiguity.

DO:
- Humanize rebels
- Avoid making them villains

DO NOT:
- Reveal larger conspiracy
- Turn this into a heroic combat moment

GOAL FEELING:

"Everyone thinks they’re right… and no one is fully wrong."
"""
)


# SAVE
doc.save("Caravan_Guards_Grain_Quest.docx")

print("Caravan guards quest document created!")