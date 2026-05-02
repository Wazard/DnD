from docx import Document

doc = Document()

doc.add_heading('Shadows Over Rome – Systems Guide (Sea & Failure Feedback)', 0)

doc.add_paragraph(
"This document provides two core systems:\n"
"1) The Sea as a Living Presence\n"
"2) The Failure Feedback System (FFS)\n\n"
"These systems ensure the world feels reactive, evolving, and immersive."
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# =========================================================
# 🌊 SEA SYSTEM
# =========================================================

add_block(
"THE SEA AS A LIVING PRESENCE",
"""
The sea is not a creature. It is not an enemy.

It is a presence.

It behaves consistently, reacts subtly, and becomes increasingly unnatural
as the campaign progresses.

IMPORTANT:
Never fully explain the sea.
"""
)


# ---------------- BASELINE ----------------
add_block(
"PHASE 1 – BASELINE WRONGNESS",
"""
The sea is slightly off, but not dangerous.

Use repeatable anomalies:

- Waves stop too cleanly at the shore
- Water surface is unnaturally smooth in patches
- Reflections lag slightly behind movement
- Floating objects drift incorrectly

RULE:
Repeat the same 2–3 anomalies consistently.

GOAL:
Players notice patterns, not randomness.
"""
)


# ---------------- BEHAVIOR ----------------
add_block(
"SEA BEHAVIOR PATTERNS",
"""
The sea follows consistent “rules”:

1) STILLNESS
Water becomes perfectly still when not directly observed

2) DELAY
Splashes and ripples occur slightly after impact

3) AWARENESS
The sea reacts to:
- Noise
- Blood
- Certain symbols

GOAL:
Players feel the sea is reacting, not just existing.
"""
)


# ---------------- NPC REACTIONS ----------------
add_block(
"NPC REACTIONS TO THE SEA",
"""
Different NPCs interpret the sea differently:

- Fishermen: "It’s wrong. I won’t sail."
- Guards: "Just calm water."
- Diego: "It’s watching."

GOAL:
Create tension without confirmation.
"""
)


# ---------------- ESCALATION ----------------
add_block(
"ESCALATION (PHASE 2 → 3)",
"""
Phase 2:
- Shapes under water
- Sounds at night
- Tide behaving incorrectly

Phase 3:
- Water briefly moves against gravity
- Reflections show incorrect images
- People report seeing things beneath the surface

GOAL:
Transition from unease → fear → horror
"""
)


# =========================================================
# ⚖️ FAILURE FEEDBACK SYSTEM
# =========================================================

add_block(
"FAILURE FEEDBACK SYSTEM (FFS)",
"""
The world must react visibly to player actions.

Players should not only see consequences at the end,
but throughout the campaign.

Every meaningful action should create a visible change within 1–2 days.
"""
)


# ---------------- TRACKING ----------------
add_block(
"CORE TRACKING AXES",
"""
Track 3 variables:

1) MERCHANT POWER (Varro)
2) REBELLION STRENGTH
3) CULT PROGRESS

Use a simple scale:
-2 → Weak / disrupted
0 → Neutral
+2 → Strong / dominant
"""
)


# ---------------- MERCHANT ----------------
add_block(
"MERCHANT POWER – FEEDBACK",
"""
If players SUPPORT or IGNORE:

- More guards in streets
- Harsher taxes
- Merchants disappear quietly
- Official notices increase

If players OPPOSE:

- Guards become uncertain
- Conflicting authority appears
- Black market grows
- Citizens speak more openly

GOAL:
Make power visible in everyday life.
"""
)


# ---------------- REBELLION ----------------
add_block(
"REBELLION – FEEDBACK",
"""
If players SUPPORT:

- Organized camps
- Better equipment
- Civilian cooperation

If players IGNORE:

- Disorganized violence
- Looting
- Desperation

If players OPPOSE:

- Rebels become aggressive
- Propaganda increases
- Sabotage attempts rise

GOAL:
Show evolution from movement → force
"""
)


# ---------------- CULT ----------------
add_block(
"CULT PROGRESS – FEEDBACK",
"""
If players IGNORE:

- More disappearances
- Symbols spread
- Sea anomalies increase

If players INTERFERE:

- Rituals become unstable
- Events become unpredictable
- Sudden spikes in supernatural activity

GOAL:
Escalate slowly, then rapidly.
"""
)


# ---------------- MICRO FEEDBACK ----------------
add_block(
"MICRO-FEEDBACK SYSTEM (CRITICAL)",
"""
After EVERY quest, ask:

"What changes tomorrow?"

Examples:

- Saved caravan → Market has more goods
- Ignored disappearances → Missing posters increase
- Helped rebels → Guards suspicious of players

RULE:
Always show small consequences quickly.
"""
)


# =========================================================
# 💥 MAIN EVENT CONSEQUENCES
# =========================================================

add_block(
"EVENT 1 – MERCHANT RISE",
"""
Consequences:

- Economic pressure increases
- Food shortages begin
- NPC tone becomes cautious and tense

PLAYER FEELING:
"Something is wrong, but not broken yet"
"""
)


add_block(
"EVENT 2 – REBELLION SIEGE",
"""
Consequences:

- Travel restrictions
- Escort quests increase
- Prices rise sharply
- Constant tension in streets

PLAYER FEELING:
"We are in the middle of something big"
"""
)


add_block(
"EVENT 3 – ETERNAL NIGHT",
"""
Consequences:

- Time becomes unclear
- NPC behavior becomes erratic
- Creatures appear
- Safe zones disappear

PLAYER FEELING:
"This is out of control"
"""
)


# =========================================================
# 🧠 DM USAGE
# =========================================================

add_block(
"HOW TO USE THESE SYSTEMS DURING PLAY",
"""
At the end of each in-game day:

1) Adjust the 3 variables (Merchant / Rebellion / Cult)
2) Decide 1–2 visible changes in the world
3) Introduce those changes the next day

During sessions:

- Reuse environmental details (sea behavior)
- Show NPC changes over time
- Reinforce patterns

IMPORTANT:

Do NOT explain systems to players.
Let them feel the changes naturally.
"""
)


# =========================================================
# 🔥 FINAL PRINCIPLE
# =========================================================

add_block(
"CORE PRINCIPLE",
"""
The world moves with or without the players.

But their actions influence HOW it moves.

If done correctly, players will feel:

"We didn’t just witness the story."

"We shaped it."
"""
)


# SAVE
doc.save("Sea_and_Failure_Feedback_System.docx")

print("System document created successfully!")