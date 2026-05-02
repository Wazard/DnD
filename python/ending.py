from docx import Document

doc = Document()

doc.add_heading('Shadows Over Rome – Endings & Epilogues', 0)

doc.add_paragraph(
"These endings depend on player actions across the campaign.\n"
"Evaluate outcomes BEFORE narrating.\n"
"Do not tell players the criteria—only the consequences.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- CONDITIONS ----------------
add_block(
"ENDING CONDITIONS (DM REFERENCE)",
"""
Track these 3 variables:

1. MERCHANT POWER (Varro)
- STOPPED (exposed / removed)
- PARTIAL
- FULL CONTROL

2. REBELLION (Marcia)
- RESOLVED (peace or victory)
- ONGOING
- COLLAPSED

3. CULT PROGRESS (Aelius)
- STOPPED (before Day 26)
- PARTIAL (interrupted late)
- COMPLETE (Day 30)

FINAL ENDING = combination of these
"""
)


# ---------------- GOOD ENDING ----------------
add_block(
"GOOD ENDING – 'THE CITY BREATHES AGAIN'",
"""
TRIGGER:

- Merchant corruption STOPPED
- Rebellion RESOLVED
- Cult defeated BEFORE Day 26

RESULT:

Rome stabilizes.

The siege never fully materializes or collapses quickly.
Food returns to circulation.
The people slowly regain trust.

The sea returns to normal.

DIEGO:

Never returns—but is remembered.

Optional:
Players find one final note:
"Ve l’avevo detto."

TONE:

Bittersweet victory

Players feel:
"We paid attention—and it mattered"

FINAL IMAGE:

The sea moves again.
"""
)


# ---------------- MIXED ENDING ----------------
add_block(
"MIXED ENDING – 'A CITY SCARRED'",
"""
TRIGGER:

- One or two threats resolved
- One left partially active

EXAMPLES:

1) Merchant stopped, cult delayed, rebellion unresolved
→ Political instability remains

2) Rebellion wins, merchant gone, cult partially stopped
→ People free, but something still wrong

RESULT:

Rome survives—but changed.

- Distrust remains
- Strange disappearances continue (rare)
- Economy unstable

DIEGO:

His fate unknown.
Occasional rumors:
"Someone saw him near the coast..."

TONE:

Uneasy peace

FINAL IMAGE:

The sea moves…
but sometimes stops for a few seconds
"""
)


# ---------------- BAD ENDING ----------------
add_block(
"BAD ENDING – 'THE FALL OF ROME'",
"""
TRIGGER:

- Merchant retains control OR chaos spreads
- Rebellion escalates into destruction
- Cult reaches late stage (after Day 26)

RESULT:

Rome collapses internally.

- Civil war in streets
- Food shortages worsen
- Government loses control

CULT EFFECT:

Night spreads slowly
Creatures begin appearing

DIEGO:

Gone.

Possibly referenced in cult whispers

TONE:

Tragic failure

Players feel:
"We were too late"

FINAL IMAGE:

The city burns…
under a dimming sky
"""
)


# ---------------- COSMIC HORROR ENDING ----------------
add_block(
"COSMIC HORROR ENDING – 'ETERNAL NIGHT'",
"""
TRIGGER:

- Cult COMPLETES ritual (Day 30)
- Players fail to stop Aelius

RESULT:

The world changes.

- Sun never rises
- Sea becomes unnatural
- Creatures roam freely

REALITY BREAKDOWN:

- Time feels inconsistent
- Space distorts
- People disappear overnight

ROME:

Barely recognizable

Survivors hide, not live

DIEGO:

OPTIONAL FINAL ENCOUNTER:

Players may see something:

- A figure near the water
- Watching
- Not attacking

It might be him

It might not

TONE:

Hopeless / existential

FINAL LINE:

"The night does not end."
"""
)


# ---------------- PLAYER IMPACT ----------------
add_block(
"PLAYER IMPACT SUMMARY",
"""
After ending narration, reinforce:

- Their choices mattered
- Timing mattered
- Ignored clues mattered

IMPORTANT:

Never say:
"You failed because..."

Instead show:
What changed because of them
"""
)


# ---------------- EPILOGUE HOOKS ----------------
add_block(
"EPILOGUE HOOKS (OPTIONAL)",
"""
GOOD:
- Political rebuilding
- Hunting remaining cultists

MIXED:
- Strange cases continue
- Diego mystery unresolved

BAD:
- Survival campaign continuation
- War-torn Rome

COSMIC:
- Horror survival
- Reality exploration
"""
)


# SAVE
doc.save("Campaign_Endings_Shadows_Over_Rome.docx")

print("Endings document created!")