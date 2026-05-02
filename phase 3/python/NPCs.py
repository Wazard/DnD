from docx import Document

doc = Document()

doc.add_heading('Shadows Over Rome – Phase 3 NPC Unstable Sheet', 0)

doc.add_paragraph(
"Phase 3 breaks structure.\n"
"NPCs do NOT behave consistently.\n\n"
"Use 'Uncertain' entries to decide in the moment.\n"
"If players rely on patterns, break them.\n"
)

def add_npc_block(name, day, schedule):
    doc.add_heading(f"{name} – Day {day}", 2)

    for period, data in schedule.items():
        doc.add_heading(period, 3)

        if data.get("uncertain"):
            doc.add_paragraph("STATE: UNCERTAIN / UNSTABLE")
        
        doc.add_paragraph(f"Location: {data['location']}")
        doc.add_paragraph(f"Action: {data['action']}")
        doc.add_paragraph(f"Knows: {data['knows']}")
        doc.add_paragraph(f"Shares: {data['shares']}")
        
        doc.add_paragraph("Dialogue:")
        for d in data["dialogue"]:
            doc.add_paragraph(f"- {d}")
        
        doc.add_paragraph(f"Guards: {data['guards']}")
        doc.add_paragraph(f"Threat: {data['threat']}")

def add_day(day, npcs):
    doc.add_heading(f"DAY {day}", 1)
    for npc in npcs:
        add_npc_block(npc["name"], day, npc["schedule"])


# -------- DAY 21 --------
add_day(21, [
{
"name": "Varro",
"schedule": {
"Morning": {"location": "Government Hall", "action": "Shouting orders",
"knows": "Losing control", "shares": "Blames rebels",
"dialogue": ["Why is no one responding?"], "guards": "few guards", "threat": "Medium"},
"Afternoon": {"location": "Same place", "action": "Repeating orders",
"knows": "System failing", "shares": "Denial",
"dialogue": ["Maintain order!"], "guards": "fewer guards", "threat": "Low"},
"Night": {"location": "Unknown", "action": "Gone",
"knows": "Nothing useful", "shares": "Nothing",
"dialogue": ["..."], "guards": "none", "threat": "None"}
}
},
{
"name": "Marcia",
"schedule": {
"Morning": {"location": "Inner city", "action": "Trying to rally",
"knows": "Something is wrong", "shares": "Confusion",
"dialogue": ["This isn’t the plan."], "guards": "small group", "threat": "Medium"},
"Afternoon": {"location": "Streets", "action": "Helping civilians",
"knows": "War irrelevant now", "shares": "Uncertainty",
"dialogue": ["Stay together!"], "guards": "few rebels", "threat": "Medium"},
"Night": {"location": "Uncertain", "action": "Unknown",
"knows": "Breaking", "shares": "Nothing",
"dialogue": ["Where is everyone?"], "guards": "unknown", "threat": "Unknown", "uncertain": True}
}
},
{
"name": "Aelius",
"schedule": {
"Morning": {"location": "Sea caves", "action": "Channeling",
"knows": "Ritual active", "shares": "Nothing",
"dialogue": ["It begins."], "guards": "cultists", "threat": "High"},
"Afternoon": {"location": "Sea caves", "action": "Unmoving trance",
"knows": "Full ritual state", "shares": "Nothing",
"dialogue": ["Do not interrupt."], "guards": "more cultists", "threat": "Very High"},
"Night": {"location": "Sea caves", "action": "Same position",
"knows": "Everything", "shares": "Nothing",
"dialogue": ["..."], "guards": "elite cultists", "threat": "Very High"}
}
}
])

# -------- DAY 24 (truth day) --------
add_day(24, [
{
"name": "Aelius",
"schedule": {
"Morning": {"location": "Sea caves", "action": "Ritual escalation",
"knows": "Near success", "shares": "Nothing",
"dialogue": ["You are too late."], "guards": "elite cultists", "threat": "Very High"},
"Afternoon": {"location": "Sea caves", "action": "Distorted presence",
"knows": "Reality bending", "shares": "Cryptic",
"dialogue": ["This was always the path."], "guards": "elite", "threat": "Very High"},
"Night": {"location": "Everywhere / nowhere",
"action": "Presence felt, not seen",
"knows": "Beyond human",
"shares": "Fragments",
"dialogue": ["You opened the way."],
"guards": "unknown",
"threat": "Extreme",
"uncertain": True}
}
}
])

# -------- DAY 27 --------
add_day(27, [
{
"name": "Marcia",
"schedule": {
"Morning": {"location": "Ruined street", "action": "Fighting creatures",
"knows": "War irrelevant", "shares": "Survival only",
"dialogue": ["Forget the city—run!"], "guards": "few survivors", "threat": "High"},
"Afternoon": {"location": "Same place", "action": "Still fighting",
"knows": "No escape", "shares": "Desperation",
"dialogue": ["They don’t stop."], "guards": "none", "threat": "High"},
"Night": {"location": "Gone", "action": "Unknown fate",
"knows": "Unknown", "shares": "Nothing",
"dialogue": ["..."], "guards": "none", "threat": "Unknown"}
}
}
])

# -------- DAY 30 --------
add_day(30, [
{
"name": "Aelius",
"schedule": {
"Morning": {"location": "Sea caves", "action": "Final ritual",
"knows": "Completion", "shares": "Nothing",
"dialogue": ["It is done."], "guards": "entities", "threat": "Extreme"},
"Afternoon": {"location": "Transformed space",
"action": "No longer human",
"knows": "Everything",
"shares": "Unintelligible",
"dialogue": ["We are beyond."],
"guards": "unknown",
"threat": "Extreme",
"uncertain": True},
"Night": {"location": "Everywhere",
"action": "Presence only",
"knows": "Irrelevant",
"shares": "Nothing",
"dialogue": ["..."],
"guards": "all",
"threat": "Extreme",
"uncertain": True}
}
}
])

# SAVE
doc.save("Dynamic_NPC_Phase3.docx")

print("Phase 3 NPC sheet created")