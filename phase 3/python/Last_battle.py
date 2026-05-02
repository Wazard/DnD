from docx import Document

doc = Document()

doc.add_heading('Final Confrontation – Aelius, High Priest of the Deep', 0)

doc.add_paragraph(
"This is the final encounter of the campaign.\n"
"It changes depending on WHEN players arrive.\n"
"\n"
"Location: SEA CAVES (ritual site)\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- LOCATION ----------------
add_block(
"LOCATION – SEA CAVES LAYOUT",
"""
Zones:

1. ENTRY TUNNEL
- Narrow, wet, echoes
- Occasional cult patrols

2. DESCENT CHAMBER
- Symbols carved everywhere
- First ritual signs

3. RITUAL BASIN (MAIN ARENA)
- Circular open cave
- Black water pool center
- Stone platforms around

4. LOWER DEPTH (optional)
- Where Diego was taken
- Not fully accessible during fight

ENVIRONMENT EFFECTS:
- Sound distortion
- Light flickering
- Water unnaturally still
"""
)


# ---------------- AELIUS BASE ----------------
add_block(
"AELIUS – BASE DESIGN",
"""
Aelius does NOT fight like a normal enemy.

PHASE-BASED ENTITY:

PHASE 1: Human Vessel
- Calm, controlled
- Uses cult magic
- Avoids melee

PHASE 2: Distorted Form
- Body begins changing
- Area effects increase

PHASE 3: Avatar of the Deep
- No longer fully human
- Environment becomes weapon

CORE ABILITY:
"Ritual Continuation"
→ Even while fighting, ritual progresses
"""
)


# ---------------- EARLY ARRIVAL ----------------
add_block(
"VARIANT 1 – EARLY ARRIVAL (Before Siege)",
"""
STATE:
Ritual incomplete

ENEMIES:
- Aelius (Phase 1 → Phase 2)
- 6 Cultists
- 2 Enforcers

PHASE FLOW:

PHASE 1:
Players interrupt ritual
Cultists defend Aelius

PHASE 2 TRIGGER:
Aelius drops below 60% HP
→ Ritual destabilizes
→ Gains distortion powers

ENVIRONMENT:
- Ground cracks
- Water pulses

OUTCOME:

IF PLAYERS WIN:
- Ritual delayed (NOT stopped)
- Aelius escapes or dissolves

IMPORTANT:
Players feel like they won

REALITY:
They only slowed Phase 3
"""
)


# ---------------- ON-TIME ARRIVAL ----------------
add_block(
"VARIANT 2 – ON TIME (Diego Quest 3 Timing)",
"""
STATE:
Ritual partially completed
Diego already consumed

ENEMIES:
- Aelius (Phase 2 → Phase 3)
- 8 Cultists
- 2 Marked Cultists
- Environmental hazards active

PHASE FLOW:

PHASE 2 START:
Aelius already unstable
Area damage present

MID-FIGHT EVENT:
Echo of Diego (voice or illusion)

PHASE 3 TRIGGER:
Aelius reaches 50% HP

→ Transformation:
- Limbs distort
- Voice layered
- Attacks become AoE

ENVIRONMENT:
- Water rises
- Platforms shrink

OUTCOME:

Players can "win" by forcing retreat

BUT:
Ritual completes partially → leads to Phase 3 world

FEELING:
"We stopped something… but not enough"
"""
)


# ---------------- LATE ARRIVAL ----------------
add_block(
"VARIANT 3 – LATE (Day 30)",
"""
STATE:
Ritual complete
Eternal Night active

ENEMIES:
- Aelius (Phase 3 ONLY)
- 4 Elite Cultists (warped)
- 2 Entities (demonic creatures)

PHASE FLOW:

START:
Aelius already transformed

NO PHASE 1 OR 2

FULL FORM:
- Constant AoE pressure
- Summons entities
- Warps terrain

SPECIAL:
Reality distortion

Examples:
- Attacks delayed
- Movement altered
- Sound misleading

ENVIRONMENT:
- Darkness spreads
- Water becomes hostile

OUTCOME:

Players cannot "undo" ritual

ONLY:
- Survive
- Banish Aelius
- Escape

ENDING TONE:
Apocalyptic
"""
)


# ---------------- DIEGO INTEGRATION ----------------
add_block(
"DIEGO CONNECTION",
"""
Depending on timing:

EARLY:
- No Diego presence

ON TIME:
- Voice echoes during fight
- Brief illusion of him

LATE:
- Possible warped entity
- Recognizable but not savable

IMPORTANT:
Never allow rescue
Only emotional impact
"""
)


# ---------------- COMBAT FEATURES ----------------
add_block(
"COMBAT FEATURES",
"""
Use:

- Verticality (platforms)
- Movement pressure
- Environmental hazards

Examples:

- Water surges (push players)
- Symbols activate (damage zones)
- Darkness zones (limited vision)

GOAL:
Make fight dynamic, not static
"""
)


# ---------------- FINAL OUTCOMES ----------------
add_block(
"ENDING OPTIONS",
"""
Depending on player success:

EARLY:
- War still happens
- Cult delayed

ON TIME:
- World destabilized
- Night begins spreading

LATE:
- Full apocalypse
- Survival ending

IMPORTANT:
No clean victory
Only degrees of failure
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM DESIGN NOTES",
"""
KEY IDEA:

Players should ALWAYS feel:

"If we were earlier..."

Even in early arrival:
→ Leave hints it wasn’t enough

Aelius is not just a boss:
He is a consequence of missed connections

Do not play him as evil villain

Play him as:
Calm
Certain
Unstoppable
"""
)


# SAVE
doc.save("Aelius_Final_Confrontation.docx")

print("Final boss document created!")