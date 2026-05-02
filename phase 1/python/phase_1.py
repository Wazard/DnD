from docx import Document

doc = Document()

# TITLE
doc.add_heading('Shadows Over Rome – Phase 1 DM Deep Guide (Days 1–10)', 0)

doc.add_paragraph(
"This document is a behind-the-scenes DM guide.\n"
"It contains all hidden events, clues, NPC behaviors, and encounters.\n\n"
"Players NEVER see this.\n"
"Do NOT explain connections—let them emerge naturally.\n"
)

# Helper
def add_day(day, overview, npcs, clues, encounters, zones, main_events, secondary):
    doc.add_heading(f'Day {day}', 1)

    doc.add_heading("Situation Overview", 2)
    doc.add_paragraph(overview)

    doc.add_heading("NPC Behavior", 2)
    for n in npcs:
        doc.add_paragraph(f"- {n}")

    doc.add_heading("Clues Available", 2)
    for c in clues:
        doc.add_paragraph(f"- {c}")

    doc.add_heading("Encounters", 2)
    for e in encounters:
        doc.add_paragraph(f"- {e}")

    doc.add_heading("Zone Activity", 2)
    for z in zones:
        doc.add_paragraph(f"- {z}")

    doc.add_heading("Main Events", 2)
    for m in main_events:
        doc.add_paragraph(f"- {m}")

    doc.add_heading("Secondary Events", 2)
    for s in secondary:
        doc.add_paragraph(f"- {s}")


# ---------------- DAY 1 ----------------
add_day(1,
"Trade disruption begins quietly. Missing cargo reported.",
[
"Varro: calm, observant, not yet public",
"Marcia: not visible yet",
"Aelius: completely hidden",
"Diego: already suspicious of docks"
],
[
"Crates with wrong contents (bones, salt)",
"Merchant seals on unusual cargo",
"Faint recurring symbol on crates"
],
[
"Dock argument between workers",
"Night cargo movement (stealth possible)",
"Minor thug intimidation"
],
[
"Docks: tense but active",
"Market: normal prices",
"Slums: unaware"
],
[
"First cult cargo successfully moved",
"Merchant begins controlled scarcity"
],
[
"Worker complains about smell",
"Rumors of lost shipments"
])

# ---------------- DAY 2 ----------------
add_day(2,
"Coin irregularities begin. Economic manipulation starts.",
[
"Varro: testing influence quietly",
"Marcia: hearing rumors",
"Aelius: observing",
"Diego: obsessed with 'patterns'"
],
[
"Warm counterfeit coins",
"Mint marks slightly off",
"Coins appear in multiple districts"
],
[
"Merchant agent watching players",
"Street vendor conflict",
"Pickpocket using fake coin"
],
[
"Market: confusion over pricing",
"Docks: reduced activity",
"Roads: caravans slowed"
],
[
"Fake currency introduced",
"Trade imbalance begins"
],
[
"Merchants arguing",
"Small price increases"
])

# ---------------- DAY 3 ----------------
add_day(3,
"Disappearances begin (cult activity).",
[
"Varro: unaware of disappearances",
"Marcia: suspects guards",
"Aelius: begins abductions",
"Diego: openly alarmed"
],
[
"Drag marks to water",
"Symbol carved in wood",
"Missing workers all from docks"
],
[
"Night investigation encounter",
"Cult watcher (does not attack)",
"Empty homes"
],
[
"Docks: quieter",
"Slums: uneasy",
"Market: distracted"
],
[
"First human sacrifices taken",
"Cult testing secrecy"
],
[
"Family looking for missing person",
"Guards dismiss concerns"
])

# ---------------- DAY 4 ----------------
add_day(4,
"Political influence increases.",
[
"Varro: making moves politically",
"Marcia: anger growing",
"Aelius: expanding network",
"Diego: ranting ignored"
],
[
"List of 'unreliable citizens'",
"Officials meeting privately"
],
[
"Escort tension",
"Rebel ambush (non-lethal)",
"Crowd hostility"
],
[
"Government Hill: guarded",
"Market: tense",
"Slums: anger rising"
],
[
"Merchant influence expands",
"Political pressure applied"
],
[
"Citizens distrust guards",
"Whispers of corruption"
])

# ---------------- DAY 5 ----------------
add_day(5,
"Food shortages begin artificially.",
[
"Varro: tightening supply",
"Marcia: beginning recruitment",
"Aelius: continues abductions",
"Diego: posts first warning"
],
[
"Warehouses full but not distributing",
"Rebel markings (food theft)",
"Cult symbol overlapping routes"
],
[
"Warehouse break-in",
"Chase starving thieves",
"Optional caravan ambush outside city"
],
[
"Warehouse: guarded",
"Slums: hungry",
"Roads: unsafe"
],
[
"Food supply manipulated",
"Rebels begin action"
],
[
"Diego note appears",
"People argue about blame"
])

# ---------------- DAY 6 ----------------
add_day(6,
"Symbol spreads across systems.",
[
"Varro: unaware of cult",
"Marcia: blaming merchants",
"Aelius: spreading symbols",
"Diego: connecting everything"
],
[
"Symbol on crates, walls, coins",
"Repeated pattern city-wide"
],
[
"Symbol investigation",
"Hidden stash",
"Strange follower encounter"
],
[
"Every district: symbol appears",
"Docks: reduced traffic"
],
[
"Cult preparing larger ritual",
"Symbol becomes anchor point"
],
[
"Graffiti increases",
"People uneasy"
])

# ---------------- DAY 7 ----------------
add_day(7,
"Public unrest begins.",
[
"Varro: preparing crackdown",
"Marcia: active organizing",
"Aelius: unaffected",
"Diego: louder but ignored"
],
[
"Organized chanting",
"Food-related anger"
],
[
"Riot control",
"Moral dilemma encounter"
],
[
"Slums: active unrest",
"Market: guarded"
],
[
"Rebellion starts forming",
"Merchant response imminent"
],
[
"Small fires",
"Looting begins"
])

# ---------------- DAY 8 ----------------
add_day(8,
"Political shift accelerates.",
[
"Varro: nearly in power",
"Marcia: radicalizing",
"Aelius: waiting",
"Diego: pointing at sea"
],
[
"Emergency authority document",
"Secret messages"
],
[
"Message interception",
"Political escort"
],
[
"Government Hill: fortified",
"City tense"
],
[
"Merchant consolidates control",
"Government weakened"
],
[
"Rumors of takeover"
])

# ---------------- DAY 9 ----------------
add_day(9,
"Rebellion becomes organized.",
[
"Varro: ready to seize control",
"Marcia: leading openly",
"Aelius: nearing readiness",
"Diego: dismissed entirely"
],
[
"Rebel symbols",
"Structured groups"
],
[
"Large riot",
"Street violence"
],
[
"Slums: controlled by rebels",
"Market: unstable"
],
[
"Rebel movement formed",
"City destabilizing"
],
[
"People choosing sides"
])

# ---------------- DAY 10 ----------------
add_day(10,
"Power shift occurs.",
[
"Varro: gains official power",
"Marcia: declares resistance",
"Aelius: ready for next phase",
"Diego: ignored completely"
],
[
"Official authority change",
"Guard loyalty shifts"
],
[
"Assassination attempt",
"Guard confrontation"
],
[
"Government Hill: secured",
"City divided"
],
[
"Guildmaster takes control",
"Rebellion inevitable"
],
[
"Fear spreads",
"Silence in tavern"
])

# SAVE
doc.save("Shadows_Over_Rome_Phase1_DM_Guide.docx")

print("Phase 1 guide created!")