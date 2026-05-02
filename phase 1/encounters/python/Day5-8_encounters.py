from docx import Document

doc = Document()

doc.add_heading('VARRO INVESTIGATION ARC (DAY 5–8)', 0)

doc.add_paragraph(
    "Purpose:\n"
    "- Shift players from 'something is wrong' to 'someone is behind this'\n"
    "- Build suspicion through uneven pressure, not open corruption\n"
    "- Introduce Varro indirectly, then allow identification\n"
    "- Maintain noise vs signal balance\n"
)

# Helper function
def add_day(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)

# DAY 5
add_day("DAY 5 – FIRST SIGNS OF CONTROL",
"""
SLUMS
- Encounter (Noise): Locals argue about food prices rising unevenly.
- Encounter (Signal): One family says they were forced to sell goods cheaply to “someone who knew the guards”.

MARKET
- Encounter (Noise): Merchant complains about random inspections.
- Encounter (Signal): One stall untouched while others are harassed.

DOCKS
- Encounter (Noise): Delayed shipments blamed on weather.
- Encounter (Signal): Workers mention “certain cargo always passes”.

WAREHOUSE DISTRICT
- Encounter (Signal): Locked warehouse guarded unofficially. Guards avoid questions.

GOVERNMENT HILL
- Encounter (Noise): Clerk dismisses complaints as “normal fluctuations”.

USEFUL LEAD:
Players notice enforcement is inconsistent, not random.
""")

# DAY 6
add_day("DAY 6 – PATTERN EMERGES",
"""
SLUMS
- Encounter (Noise): Theft blamed on rebels.
- Encounter (Signal): Victims all refused a recent “offer”.

MARKET
- Encounter (Signal): Two merchants:
    - One thriving
    - One collapsing
  Difference: one “cooperates”

DOCKS
- Encounter (Noise): Dock fight unrelated.
- Encounter (Signal): Dockworker says:
    “If your name is on the list, you’re safe”

WAREHOUSE DISTRICT
- Encounter (Signal): Markings on crates indicating priority handling

GOVERNMENT HILL
- Encounter (Noise): Official denies corruption
- Encounter (Signal): Documents missing selectively

USEFUL LEAD:
Players can infer:
Protection system exists → not official → controlled network
""")

# DAY 7
add_day("DAY 7 – VARRO'S INFLUENCE (QUEST APPEARS)",
"""
SLUMS
- Encounter (Noise): Locals scared but vague
- Encounter (Signal): “They don’t touch you if you pay”

MARKET
- Encounter (Signal): Tax collectors target specific stalls only

DOCKS
- Encounter (Noise): Shipment argument
- Encounter (Signal): Same merchants repeatedly bypass checks

WAREHOUSE DISTRICT
- Encounter (Signal): Organized loading supervised by unknown men

GOVERNMENT HILL
- Encounter (Noise): Officials unaware (or pretending)

QUEST: TAX ENFORCEMENT
- Players hired to “assist” in tax collection
- Targets are selective (non-compliant merchants)

KEY DISCOVERY:
Taxation is not state-driven → selective pressure tool
""")

# DAY 8
add_day("DAY 8 – CONNECTION TO VARRO",
"""
SLUMS
- Encounter (Signal): Name “Varro” mentioned in fear, not accusation

MARKET
- Encounter (Signal): Merchant explains:
    “You either pay taxes… or you pay protection”

DOCKS
- Encounter (Noise): Normal operations appear stable
- Encounter (Signal): Stability exists only under protection

WAREHOUSE DISTRICT
- Encounter (Signal): Players see same men from tax quest coordinating logistics

GOVERNMENT HILL
- Encounter (Noise): No official acknowledgment

QUEST CONTINUATION:
- Players can track chain of command
- Leads to Varro’s intermediaries (not Varro directly)

USEFUL LEAD:
Players can connect:
Selective tax → protection system → centralized control → Varro
""")

# FINAL SECTION
doc.add_heading('DM NOTES', 1)
doc.add_paragraph(
"""
- Never present Varro directly before players connect the dots
- Keep at least 50% of encounters as noise
- Signals must be consistent, not obvious
- Let players feel smart when identifying the pattern

FAILURE MODE TO AVOID:
If players immediately conclude “organized crime boss”, reduce clarity

SUCCESS CONDITION:
Players say:
“This isn’t random… someone is structuring this”
"""
)

doc.save("Varro_Investigation_Day5_8.docx")

print("Document created: Varro_Investigation_Day5_8.docx")