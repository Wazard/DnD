from docx import Document

doc = Document()

doc.add_heading('Day 2 Quest – Escort Grain Caravan (Outer Roads)', 0)

doc.add_paragraph(
"This is a long-duration escort mission (2 days).\n"
"It appears as a high-paying, routine grain transport job.\n"
"In reality, it is used to smuggle weapons and information outside the city.\n"
"Players should not suspect anything during the mission.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- HOOK ----------------
add_block(
"HOOK – QUEST BOARD",
"""
"High priority caravan – guards needed."

A well-paying contract for a 2-day escort mission.
Grain transport to settlements outside Rome.

Pay: 25 silver
Duration: 2 days

NOTE:
Higher than usual pay
"""
)


# ---------------- START ----------------
add_block(
"START – DEPARTURE",
"""
Caravan leaves early morning from outside the city gates.

NPC: Cassian Luro (merchant handler)

Personality:
- Efficient
- Polite, but distant
- Avoids unnecessary conversation

DIALOGUE:
"Stick to the route, keep the wagons moving, and we’ll all be paid well."
"""
)


# ---------------- CARAVAN DETAILS ----------------
add_block(
"CARAVAN DETAILS",
"""
- 3 wagons labeled as grain transport
- 2 drivers
- 1 assistant handler

DETAILS (hidden truth):

- Some crates are heavier than expected
- Seals are intact and look official
- No one encourages inspection

IMPORTANT:
Nothing openly suspicious
"""
)


# ---------------- ROUTE ----------------
add_block(
"ROUTE",
"""
CITY WALLS → TRADE ROAD → OPEN FARMLAND → OUTER SETTLEMENT

Features:

- Dry fields
- Sparse population
- Occasional abandoned structures
"""
)


# ---------------- DAY 1 TRAVEL ----------------
add_block(
"DAY 1 – TRAVEL EVENTS",
"""
Use light atmosphere building:

- Farmers avoid eye contact
- Few caravans on the road
- Silence in normally active areas

CLUE (very subtle):

Less trade traffic than expected
"""
)


# ---------------- ENCOUNTER 1 ----------------
add_block(
"ENCOUNTER 1 – WILD ANIMALS",
"""
Location:
Open farmland

Enemies:

- 2–3 wolves (CR 1/4–1/2)

Behavior:

- Aggressive
- Driven by hunger

GOAL:

Simple combat to establish danger

DETAIL:

Animals seem unusually desperate
"""
)


# ---------------- NIGHT CAMP ----------------
add_block(
"NIGHT CAMP",
"""
Camp is set along the road.

Atmosphere:

- Quiet
- No distant lights
- Wind carries sound strangely

OPTIONAL DETAIL:

One crate gives off a dull metallic sound if bumped

(Do NOT emphasize this)
"""
)


# ---------------- DAY 2 ----------------
add_block(
"DAY 2 – CONTINUATION",
"""
Travel resumes normally.

NPCs slightly more tense.

Handler urges speed:

"We’re behind schedule. Keep moving."
"""
)


# ---------------- ENCOUNTER 2 ----------------
add_block(
"ENCOUNTER 2 – 'BURGLARS'",
"""
A group blocks the road.

They appear as:

- Bandits / burglars
- Rough clothing
- Faces partially covered

DIALOGUE:
"Leave the wagons and walk away."

IMPORTANT (hidden truth):

These are trained guards in disguise
"""
)


# ---------------- COMBAT ----------------
add_block(
"COMBAT DETAILS",
"""
Enemies:

- 3–4 disguised guards (CR 1–2)
- 1 leader (CR 2–3)

Difficulty:
HARD

Behavior:

- Coordinated attacks
- Target wagons specifically
- Attempt to disable, not kill

If losing:
They retreat in formation

CLUE (subtle):

- Military discipline
- Better equipment than expected
"""
)


# ---------------- AFTERMATH ----------------
add_block(
"AFTERMATH",
"""
Handler reaction:

Angry, but controlled

DIALOGUE:
"This is getting worse. We need to move."

IMPORTANT:

He avoids discussing details
"""
)


# ---------------- DELIVERY ----------------
add_block(
"DELIVERY",
"""
Caravan reaches destination.

Goods are transferred quickly.

Players are:

- Paid immediately
- Dismissed without ceremony

DETAIL:

Receiving party avoids conversation
"""
)


# ---------------- HIDDEN TRUTH (DM ONLY) ----------------
add_block(
"HIDDEN TRUTH (DO NOT REVEAL)",
"""
The caravan contains:

- Weapons hidden in grain crates
- Written instructions
- Supplies for forces outside the city

The "bandits" were:

- Internal forces attempting to intercept or test the route

They will reappear later (Day 4+)
"""
)


# ---------------- CLUES ----------------
add_block(
"CLUES (SUBTLE ONLY)",
"""
Players might notice:

- Crates heavier than expected
- Metallic sound from inside
- Attackers unusually trained
- Handler avoids inspection

IMPORTANT:

None of these should confirm anything
"""
)


# ---------------- DIEGO INTERACTION ----------------
add_block(
"DIEGO INTERACTION",
"""
If players mention the job:

DIEGO:
"Oh yeah, big money for grain? Totally normal. Nothing weird about that."

Then:

"You ever check what you’re actually carrying?"
"""
)


# ---------------- OUTCOMES ----------------
add_block(
"OUTCOMES & FFS IMPACT",
"""
SUCCESS:
+1 Merchant Power

FAILURE:
+1 Rebellion Strength

PARTIAL SUCCESS:
No major shift, but tension increases
"""
)


# ---------------- MICRO FEEDBACK ----------------
add_block(
"NEXT DAY EFFECTS",
"""
- More caravans guarded heavily
- Rumors of attacks on trade routes
- Increased tension outside city

SUBTLE EFFECT:

More weapons appear in later conflicts
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
This is a deception quest.

DO:
- Keep everything believable
- Reward curiosity without confirming truth

DO NOT:
- Reveal smuggling
- Make enemies obviously guards

GOAL FEELING:

"That was harder than expected… but just a job."
"""
)


# SAVE
doc.save("Day2_Outer_Caravan_Quest.docx")

print("Outer caravan quest document created!")