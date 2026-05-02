from docx import Document

doc = Document()

# TITLE
doc.add_heading('Shadows Over Rome – Phase 2 DM Deep Guide (Days 11–20)', 0)

doc.add_paragraph(
"Phase 2 is escalation.\n"
"The city is unstable, violence increases, and misinformation spreads.\n\n"
"IMPORTANT:\n"
"- Players will likely blame the wrong faction\n"
"- Let that happen\n"
"- The cult benefits from chaos\n"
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


# ---------------- DAY 11 ----------------
add_day(11,
"People begin fleeing the city. Fear replaces confusion.",
[
"Varro: enforcing order through guards",
"Marcia: organizing resistance cells",
"Aelius: increasing abductions quietly",
"Diego: increasingly agitated"
],
[
"Civilians afraid of guards, not rebels",
"Rumors of people disappearing at night",
"Same symbol seen in multiple districts"
],
[
"Escort civilians encounter",
"Guard harassment scene",
"Refugee panic moment"
],
[
"Slums: partially controlled by rebels",
"Market: guarded and tense",
"Roads: filling with refugees"
],
[
"Population movement begins",
"Authority becomes aggressive"
],
[
"Families splitting up",
"First abandoned homes"
])

# ---------------- DAY 12 ----------------
add_day(12,
"Supply lines become targets.",
[
"Varro: protecting shipments",
"Marcia: sabotaging logistics",
"Aelius: using chaos as cover",
"Diego: ranting about 'patterns'"
],
[
"Caravans attacked selectively",
"Weapons shipments exist",
"Merchant goods targeted more than others"
],
[
"Ambush on trade road",
"Secret rebel contact",
"Smuggling encounter"
],
[
"Roads: dangerous",
"Warehouses: guarded",
"City gates: controlled"
],
[
"Supply war begins",
"Rebels gain resources"
],
[
"Merchants accuse rebels publicly",
"Civilians unsure who to trust"
])

# ---------------- DAY 13 ----------------
add_day(13,
"Violence spreads, but truth blurs.",
[
"Varro: blames rebels for everything",
"Marcia: gaining support",
"Aelius: collecting materials quietly",
"Diego: starting to sound less crazy"
],
[
"Burned convoy shows mixed signs",
"Rebel attack confirmed BUT missing cargo",
"Tracks leading toward coast"
],
[
"Scavenger fight",
"Cult observer in distance",
"Investigation tension"
],
[
"Roads: unsafe",
"Slums: emboldened",
"Docks: quieter"
],
[
"Conflict narrative manipulated",
"Cult continues unnoticed"
],
[
"Rumors contradict each other",
"People confused"
])

# ---------------- DAY 14 ----------------
add_day(14,
"Rebels become structured.",
[
"Varro: labeling rebels as terrorists",
"Marcia: organizing command structure",
"Aelius: expanding ritual sites",
"Diego: pointing toward sea more often"
],
[
"Rebels have hierarchy",
"Not random violence",
"Symbols appear in new areas"
],
[
"Stealth infiltration",
"Secret meeting",
"Trust/distrust interaction"
],
[
"Slums: organized",
"Government: fortified",
"Market: unstable"
],
[
"Rebellion becomes official force",
"City polarization increases"
],
[
"Civilians choosing sides",
"Families divided"
])

# ---------------- DAY 15 ----------------
add_day(15,
"War preparation phase.",
[
"Varro: militarizing control",
"Marcia: preparing for siege",
"Aelius: ritual nearing readiness",
"Diego: posts second warning"
],
[
"Weapons shipments exist on both sides",
"Disappearances tied to coastal areas",
"Sea mentioned repeatedly"
],
[
"Escort weapons",
"Cliff exploration",
"Night ritual hint"
],
[
"Roads: military movement",
"Coast: increasingly important",
"City: tense"
],
[
"Both sides preparing for conflict",
"Cult nearing activation"
],
[
"Diego post appears",
"Still mostly ignored"
])

# ---------------- DAY 16 ----------------
add_day(16,
"Diego disappears.",
[
"Varro: unaware",
"Marcia: blames government",
"Aelius: directly involved",
"Diego: missing"
],
[
"Notebook with symbols",
"Drawings of sea caves",
"Connections between all factions"
],
[
"Search scene",
"Signs of struggle",
"Trail toward coast"
],
[
"Docks: quiet and uneasy",
"Coast: suspicious activity",
"Tavern: tense silence"
],
[
"Cult removes loose end (Diego)",
"Truth nearly exposed"
],
[
"People dismiss disappearance",
"Some begin to question"
])

# ---------------- DAY 17 ----------------
add_day(17,
"Violence becomes routine.",
[
"Varro: harsher enforcement",
"Marcia: escalating attacks",
"Aelius: uninterrupted",
"Diego: absent but remembered"
],
[
"Random arrests",
"No clear rules",
"People vanish in custody AND at night"
],
[
"Street patrol conflict",
"Guard brutality",
"Civilian resistance"
],
[
"Citywide: unstable",
"Slums: hostile",
"Government: aggressive"
],
[
"Order collapses into force",
"Cult activity increases unnoticed"
],
[
"People stop going out at night",
"Fear normalized"
])

# ---------------- DAY 18 ----------------
add_day(18,
"Misinformation peaks.",
[
"Varro: spreading propaganda",
"Marcia: reacting emotionally",
"Aelius: preparing final stage",
"Diego: theories begin resurfacing"
],
[
"Conflicting reports everywhere",
"No consistent truth",
"Symbols ignored or dismissed"
],
[
"Interrogation roleplay",
"False confession",
"Moral dilemma"
],
[
"Government: paranoia",
"Slums: anger",
"Market: distrust"
],
[
"Truth buried under noise",
"Cult safe to proceed"
],
[
"Rumors contradict daily",
"No one trusts anyone"
])

# ---------------- DAY 19 ----------------
add_day(19,
"War is inevitable.",
[
"Varro: fully committed to control",
"Marcia: leading army",
"Aelius: ready for ritual",
"Diego: absence now noticeable"
],
[
"Large rebel force confirmed",
"Military organization",
"Coastal activity ignored"
],
[
"Scout mission",
"Tension encounter",
"Near discovery of cult movement"
],
[
"Outside city: army movement",
"City: preparing defenses",
"Coast: active"
],
[
"Final preparation for siege",
"Cult reaches final stage"
],
[
"People flee or hide",
"Silence before conflict"
])

# ---------------- DAY 20 ----------------
add_day(20,
"The siege begins.",
[
"Varro: in control but overwhelmed",
"Marcia: fully committed",
"Aelius: undisturbed",
"Diego: gone"
],
[
"Chaos hides everything",
"Symbols present but unnoticed",
"Cult movement peaks"
],
[
"Large battle",
"Chaos combat",
"Split objectives"
],
[
"Government Hill: siege",
"City: burning areas",
"Coast: completely unguarded"
],
[
"Rebellion vs government war begins",
"Cult achieves full operational freedom"
],
[
"Fires spread",
"Civilians trapped",
"End of Phase 2"
])

# SAVE
doc.save("Shadows_Over_Rome_Phase2_DM_Guide.docx")

print("Phase 2 guide created!")