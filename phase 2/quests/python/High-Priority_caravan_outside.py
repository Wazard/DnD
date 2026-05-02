from docx import Document

doc = Document()

doc.add_heading('Day 15 Quest – High-Priority Caravan (Escalation)', 0)

doc.add_paragraph(
"This quest mirrors the earlier caravan mission but escalates tension and opposition.\n"
"Players may now suspect something is wrong.\n"
"The system reacts: guards interfere, ambushes occur, and questioning follows.\n"
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- HOOK ----------------
add_block(
"HOOK – QUEST BOARD",
"""
"URGENT – High-value caravan escort."

Three caravans require escort to the outer settlement.

Pay: 30 GOLD each
Duration: ~2 days

NOTE:
Extremely high pay
"""
)


# ---------------- START ----------------
add_block(
"START – DEPARTURE",
"""
Location: City Gates

NPC: Cassian Luro (same handler as before)

Behavior change:
- More tense
- Less talkative

DIALOGUE:
"Stay focused. No delays this time."
"""
)


# ---------------- CARAVAN DETAILS ----------------
add_block(
"CARAVAN DETAILS",
"""
- 3 wagons (larger, heavier)
- Additional drivers
- Covered cargo

DETAILS:

- Stronger reinforcement on crates
- Clearly heavier loads
- Guards nearby watching closely

IMPORTANT:

Players may now feel something is off
"""
)


# ---------------- EVENT 1 ----------------
add_block(
"EVENT 1 – GUARDS AT THE GATE",
"""
City guards stop the caravan.

DIALOGUE:
"Orders changed. No outbound caravans without inspection."

Tension rises.

Handler intervenes:
"This is authorized."

POSSIBLE OUTCOMES:

- Bribe (handled by NPC)
- Delay
- Players may intervene

IMPORTANT:

Guards are suspicious, not corrupt
"""
)


# ---------------- ROUTE ----------------
add_block(
"ROUTE",
"""
Same destination as previous caravan.

BUT:

- Shorter, less used path
- Rough terrain
- Fewer witnesses

IMPLICATION:

This is not a normal trade route
"""
)


# ---------------- DAY 1 TRAVEL ----------------
add_block(
"DAY 1 – TRAVEL",
"""
Atmosphere:

- Quiet
- No other caravans
- Handler urges speed

DIALOGUE:
"We don’t stop unless necessary."
"""
)


# ---------------- NIGHT EVENT ----------------
add_block(
"NIGHT EVENT – AMBUSH ATTEMPT",
"""
During sleep:

Attackers approach camp.

These are:

- Guards (same group type as before)
- Now more aggressive

GOAL:

Destroy or seize cargo
"""
)


# ---------------- COMBAT ----------------
add_block(
"COMBAT – NIGHT AMBUSH",
"""
Enemies:

- 4–5 trained guards (CR 2)
- 1 leader (CR 3–4)

Difficulty:
HARD to VERY HARD

Behavior:

- Coordinated
- Target wagons
- Use tactics (flanking, focus fire)

If losing:
They retreat again

CLUE:

Clearly not random attackers
"""
)


# ---------------- AFTERMATH ----------------
add_block(
"AFTERMATH",
"""
Handler reaction:

More stressed than before

DIALOGUE:
"This wasn’t supposed to happen."

He refuses further explanation
"""
)


# ---------------- DAY 2 ----------------
add_block(
"DAY 2 – FINAL LEG",
"""
Travel continues.

Tension remains high.

Players may:

- Inspect cargo
- Question NPCs

IMPORTANT:

Still no direct confirmation
"""
)


# ---------------- ARRIVAL ----------------
add_block(
"ARRIVAL – SETTLEMENT",
"""
Unlike before:

Players are stopped.

Armed individuals approach.

DIALOGUE:
"You took your time."
"""
)


# ---------------- INTERROGATION ----------------
add_block(
"INTERROGATION",
"""
Players are questioned.

Questions include:

- Who hired you?
- Did you inspect cargo?
- Were you followed?

Tone:

- Controlled
- Suspicious

IMPORTANT:

They are evaluating the party
"""
)


# ---------------- PLAYER OPTIONS ----------------
add_block(
"PLAYER OPTIONS",
"""
Players may:

- Cooperate
- Lie
- Refuse

OUTCOMES:

COOPERATE:
- Released
- Paid fully

SUSPICIOUS BEHAVIOR:
- Tension increases
- Future consequences possible
"""
)


# ---------------- HIDDEN TRUTH ----------------
add_block(
"HIDDEN TRUTH (DM ONLY)",
"""
This caravan contains:

- Weapons
- Siege materials
- Strategic information

Guards are trying to:

- Stop distribution
- Identify involved parties

Settlement is:

- Actively preparing for conflict
"""
)


# ---------------- CLUES ----------------
add_block(
"CLUES",
"""
Players may notice:

- Increased cargo weight
- Guard interference at gate
- Organized ambush
- Interrogation at destination

CONCLUSION POSSIBILITY:

"This is not just trade anymore"
"""
)


# ---------------- DIEGO INTERACTION ----------------
add_block(
"DIEGO INTERACTION",
"""
If players mention job:

DIEGO:
"Oh NOW it pays gold? Yeah, that’s definitely normal."

Then:

"You’re not delivering food anymore."
"""
)


# ---------------- OUTCOMES ----------------
add_block(
"OUTCOMES & FFS IMPACT",
"""
SUCCESS:
+2 Merchant Power

FAILURE:
+2 Rebellion Strength

INTERRUPTED DELIVERY:
Delays Phase 2 escalation slightly
"""
)


# ---------------- MICRO FEEDBACK ----------------
add_block(
"NEXT DAY EFFECTS",
"""
- Increased guard patrols
- Rumors of conflict outside city
- More weapons visible among factions

VISIBLE CHANGE:

War is approaching
"""
)


# ---------------- DM NOTES ----------------
add_block(
"DM NOTES",
"""
This is a payoff quest.

DO:
- Let players feel suspicion
- Escalate pressure from all sides

DO NOT:
- Fully confirm truth unless players push hard

GOAL FEELING:

"This is the same job… but now we understand what it really is."
"""
)


# SAVE
doc.save("Day15_Caravan_Escalation.docx")

print("Day 15 caravan quest document created!")