from docx import Document

doc = Document()

doc.add_heading('Phase 2 – Siege of Rome: Major Branching Quest', 0)

doc.add_paragraph(
"This quest becomes available during Phase 2 when the rebellion begins the siege of Rome.\n"
"Players can choose to SUPPORT the rebellion or HELP LIFT the siege.\n"
"A sub-quest allows re-entry into the city if players are outside.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- OVERVIEW ----------------
add_block(
"QUEST OVERVIEW",
"""
This is a branching quest with consequences.

CHOICES:
1) Support the Rebellion
2) Help Lift the Siege
3) Re-enter the City (sub-quest, no main impact)

The siege progresses regardless, but player actions influence:
- Duration
- Casualties
- Political outcome
"""
)


# ---------------- REBELLION QUEST ----------------
add_block(
"PATH 1 – SUPPORT THE REBELLION",
"""
HOOK:

Posted anonymously or via rebel contact.

"Supplies and hands needed. The city must fall."

GOAL:
Help rebels weaken Rome’s defenses.

OBJECTIVES:
- Smuggle weapons to siege camps
- Sabotage city gates or supply lines
- Assist in coordinated assault

ENCOUNTERS:
- Rebel fighters (organized, disciplined)
- City patrol ambushes
- Night infiltration missions

KEY NPC:
Rebel Leader (Marcia)

DIALOGUE:
- "We are not destroyers. We are correction."
- "Rome forgot its people."

OUTCOME:

If successful:
- Siege intensifies
- Government destabilizes faster

If failed:
- Rebellion suffers losses
- Siege continues but weaker

IMPACT:
Affects final ending (rebellion strength)
"""
)


# ---------------- DEFENSE QUEST ----------------
add_block(
"PATH 2 – HELP LIFT THE SIEGE",
"""
HOOK:

City officials or merchants.

"Rome needs defenders. Supplies are running thin."

GOAL:
Stabilize the city and repel the rebellion.

OBJECTIVES:
- Escort supply caravans into city
- Repair defenses
- Defend key gates during assaults

ENCOUNTERS:
- Rebel attack squads
- Saboteurs inside city
- Civil unrest

KEY NPC:
City Commander / Varro-aligned officer

DIALOGUE:
- "Order must hold."
- "If Rome falls, everything falls."

OUTCOME:

If successful:
- Siege weakens
- City holds longer

If failed:
- Food shortages worsen
- Panic spreads

IMPACT:
Affects final ending (city stability)
"""
)


# ---------------- SUB QUEST ----------------
add_block(
"SUB-QUEST – RE-ENTER THE CITY",
"""
TRIGGER:

Players are outside the walls during siege.

GOAL:
Find a way back inside Rome.

IMPORTANT:
This quest has NO impact on main story outcome.

METHODS:

1) SECRET PASSAGE
- Old tunnel under walls
- Guarded by 2–3 enemies or blocked

2) BRIBE / DISGUISE
- Convince guards or sneak in
- Social or stealth challenge

3) SCALE WALLS
- Night climb
- Risk of falling or detection

ENCOUNTERS:
- Patrols
- Suspicious guards
- Environmental hazards

OUTCOME:

Players re-enter city successfully OR fail and must retry.

NO IMPACT on:
- Siege progress
- Ending conditions

DM NOTE:
Purely logistical quest
"""
)


# ---------------- ATMOSPHERE ----------------
add_block(
"ATMOSPHERE – THE SIEGE",
"""
Inside City:
- Food shortages
- Fear and tension
- Guards everywhere

Outside City:
- Rebel camps
- Fires at night
- Organized military presence

General Tone:
- Pressure
- Urgency
- Moral ambiguity
"""
)


# ---------------- CROSSOVER ----------------
add_block(
"CROSSOVER WITH OTHER EVENTS",
"""
Rebels may unknowingly use:
- Undead-supplied goods (necromancer quest)

Merchant influence:
- May manipulate both sides

Cult:
- Not directly involved here (yet)
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
This quest defines player alignment in Phase 2.

Do NOT present one side as purely good.

Rebels:
- Justified but dangerous

City:
- Stable but corrupt

Sub-quest exists to:
- Avoid locking players out
- Maintain pacing

IMPORTANT:

Main quest paths MUST influence ending.
Sub-quest MUST NOT.
"""
)


# SAVE FILE
doc.save("Siege_of_Rome_Quest.docx")

print("Document created successfully!")