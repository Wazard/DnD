from docx import Document

doc = Document()

# TITLE
doc.add_heading('Shadows Over Rome – Phase 3 DM Deep Guide (Days 21–30)', 0)

doc.add_paragraph(
"Phase 3 is collapse.\n"
"The world stops behaving normally.\n"
"Truth is no longer hidden—it is overwhelming.\n\n"
"IMPORTANT:\n"
"- Do not over-explain\n"
"- Let players feel loss of control\n"
"- Use silence and description more than action\n"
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


# ---------------- DAY 21 ----------------
add_day(21,
"The world begins to feel wrong. Nature stops behaving normally.",
[
"Varro: overwhelmed, losing control",
"Marcia: confused, still blaming merchant",
"Aelius: fully focused on ritual",
"Diego: missing, but notes circulate"
],
[
"Water unnaturally still",
"Dead animals with black veins",
"Symbol carved into coastal rock"
],
[
"Strange creature encounter (not fully visible)",
"Environmental tension (silence, no wind)"
],
[
"Docks: abandoned",
"Coast: unnatural calm",
"City: uneasy quiet"
],
[
"Ritual energy leaking into world",
"Nature destabilized"
],
[
"Fishermen refuse to work",
"Animals behave erratically"
])

# ---------------- DAY 22 ----------------
add_day(22,
"Disappearances spike dramatically.",
[
"Varro: paranoid",
"Marcia: suspects mass arrests",
"Aelius: accelerating sacrifices",
"Diego: feared dead"
],
[
"People taken only at night",
"No signs of struggle",
"Same symbol found near last locations"
],
[
"Night patrol horror encounter",
"Sudden disappearance mid-scene"
],
[
"Slums: emptying",
"Market: half-abandoned",
"Streets: quiet"
],
[
"Cult harvesting final sacrifices",
"City losing population"
],
[
"Doors left open",
"Personal belongings abandoned"
])

# ---------------- DAY 23 ----------------
add_day(23,
"Reality begins to distort.",
[
"Varro: breaking mentally",
"Marcia: losing followers",
"Aelius: ritual almost complete",
"Diego: rumors he predicted this"
],
[
"Shadows move independently",
"Light sources flicker unnaturally",
"Reflections delayed or wrong"
],
[
"Shadow entity encounter",
"Hallucination or real threat ambiguity"
],
[
"Entire city: unstable perception",
"Coast: increasingly active"
],
[
"Barrier between worlds weakening",
"Ritual affecting perception"
],
[
"People question reality",
"Some go mad"
])

# ---------------- DAY 24 ----------------
add_day(24,
"Truth becomes visible (if players go looking).",
[
"Varro: irrelevant now",
"Marcia: scattered",
"Aelius: leading ritual",
"Diego: central to discovery (notes or body)"
],
[
"Merchant crates used in ritual",
"Rebel bodies used as sacrifices",
"Cult circle clearly active"
],
[
"Cultist confrontation",
"Stealth or combat",
"Horror environment (sounds, whispers)"
],
[
"Sea caves: main activity",
"City: collapsing",
"Roads: abandoned"
],
[
"All threads converge",
"Cult revealed fully"
],
[
"Players realize they were misled",
"Everything connects"
])

# ---------------- DAY 25 ----------------
add_day(25,
"The sky begins to change.",
[
"Varro: gone or hiding",
"Marcia: defeated or fleeing",
"Aelius: nearing success",
"Diego: may be found (alive or dead)"
],
[
"Sky dimming at wrong times",
"Sunlight weakened",
"Constant dusk effect"
],
[
"Rescue encounter",
"Cult guard fight",
"Emotional reveal (Diego)"
],
[
"City: silent",
"Coast: dominant",
"Tavern: nearly empty"
],
[
"Ritual entering final stage",
"Light weakening globally"
],
[
"People praying or hiding",
"Mass despair"
])

# ---------------- DAY 26 ----------------
add_day(26,
"Light begins to fail completely.",
[
"Varro: irrelevant",
"Marcia: irrelevant",
"Aelius: almost finished",
"Diego: final truth source"
],
[
"Torches dim quickly",
"Fire gives less light",
"Darkness feels 'heavy'"
],
[
"Environmental hazard",
"Low visibility combat",
"Fear-based reactions"
],
[
"Entire region: darkening",
"Sea caves: active core"
],
[
"Darkness spreads unnaturally",
"World mechanics breaking"
],
[
"People stop moving",
"Silence spreads"
])

# ---------------- DAY 27 ----------------
add_day(27,
"Creatures emerge.",
[
"Varro: gone",
"Marcia: gone",
"Aelius: ritual channeling",
"Diego: proven right"
],
[
"Creatures do not behave naturally",
"No tracks, no sound patterns",
"Linked to ritual zones"
],
[
"Full monster combat",
"Unnatural movement patterns"
],
[
"Roads: dangerous",
"City: unsafe",
"Coast: spawning point"
],
[
"First demon manifestations",
"Barrier broken"
],
[
"Survivors hiding",
"Groups disappearing"
])

# ---------------- DAY 28 ----------------
add_day(28,
"Human systems collapse completely.",
[
"All factions irrelevant",
"Aelius: final phase",
"Diego: truth fully validated"
],
[
"No authority remains",
"No safe zones",
"Everything tied to ritual"
],
[
"Refugee defense encounter",
"Chaotic multi-threat combat"
],
[
"City: collapsing",
"Roads: chaos",
"Coast: epicenter"
],
[
"Society ends",
"Only survival remains"
],
[
"Fires burn uncontrolled",
"People flee blindly"
])

# ---------------- DAY 29 ----------------
add_day(29,
"The end approaches.",
[
"Aelius: completing ritual",
"All others: irrelevant or dead",
"Diego: last voice of truth"
],
[
"Sky almost black",
"Stars visible at wrong time",
"Silence dominates"
],
[
"Minimal combat",
"Tension scene",
"Final preparation"
],
[
"Entire world: dim",
"Sea caves: final site"
],
[
"Final ritual moment imminent",
"Eternal night about to begin"
],
[
"People stop resisting",
"Acceptance or madness"
])

# ---------------- DAY 30 ----------------
add_day(30,
"The ritual completes.",
[
"Aelius: completes summoning",
"All others: irrelevant",
"Diego: final echo"
],
[
"No more clues—only reality",
"Darkness permanent",
"Creatures fully present"
],
[
"Final confrontation (optional)",
"Escape or survival scenario"
],
[
"Entire map: transformed",
"Sea caves: origin point"
],
[
"Eternal night begins",
"World changed permanently"
],
[
"No resolution required",
"Open ending"
])

# SAVE
doc.save("Shadows_Over_Rome_Phase3_DM_Guide.docx")

print("Phase 3 guide created!")