from docx import Document

doc = Document()

doc.add_heading('Shadows Over Rome – Phase 2 NPC Dynamic Sheet', 0)

doc.add_paragraph(
"Phase 2 NPCs are unstable and reactive.\n"
"They move based on pressure, conflict, and opportunity.\n\n"
"Use this to create collisions between factions.\n"
)

def add_npc_block(name, day, schedule):
    doc.add_heading(f"{name} – Day {day}", 2)
    for period, data in schedule.items():
        doc.add_heading(period, 3)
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


# -------- DAY 11 --------
add_day(11, [
{
"name": "Varro",
"schedule": {
"Morning": {"location": "Government Hill", "action": "Deploying guards",
"knows": "City slipping", "shares": "Blames rebels",
"dialogue": ["Order will be restored."], "guards": "5 guards", "threat": "High"},
"Afternoon": {"location": "Market checkpoints", "action": "Inspecting citizens",
"knows": "Control weakening", "shares": "Strict authority",
"dialogue": ["Show your papers."], "guards": "6 guards", "threat": "High"},
"Night": {"location": "Fortified estate", "action": "Emergency planning",
"knows": "Situation deteriorating", "shares": "Nothing",
"dialogue": ["We escalate."], "guards": "8 guards", "threat": "High"}
}
},
{
"name": "Marcia",
"schedule": {
"Morning": {"location": "Slums", "action": "Organizing evacuation",
"knows": "War coming", "shares": "Blames merchant",
"dialogue": ["We don’t stay."], "guards": "3 rebels", "threat": "Medium"},
"Afternoon": {"location": "Hidden route", "action": "Moving civilians",
"knows": "Escape routes", "shares": "Partial",
"dialogue": ["Move quietly."], "guards": "4 rebels", "threat": "Medium"},
"Night": {"location": "Outskirts", "action": "Securing positions",
"knows": "Preparing war", "shares": "Little",
"dialogue": ["We hold here."], "guards": "5 rebels", "threat": "High"}
}
},
{
"name": "Aelius",
"schedule": {
"Morning": {"location": "Unknown", "action": "Observing chaos",
"knows": "Ritual advancing", "shares": "Nothing",
"dialogue": ["They blind themselves."], "guards": "0", "threat": "Low"},
"Afternoon": {"location": "Warehouse shadows", "action": "Redirecting crates",
"knows": "Cult logistics peak", "shares": "Nothing",
"dialogue": ["Continue."], "guards": "2 cultists", "threat": "Medium"},
"Night": {"location": "Docks", "action": "Selecting victims",
"knows": "Sacrifice targets", "shares": "Nothing",
"dialogue": ["Take them."], "guards": "4 cultists", "threat": "High"}
}
}
])

# -------- DAY 15 (Diego still present) --------
add_day(15, [
{
"name": "Varro",
"schedule": {
"Morning": {"location": "Council bunker", "action": "Emergency rule",
"knows": "War inevitable", "shares": "Blames rebels",
"dialogue": ["This is rebellion."], "guards": "6", "threat": "High"},
"Afternoon": {"location": "City walls", "action": "Inspect defenses",
"knows": "Siege coming", "shares": "Military talk",
"dialogue": ["Prepare the walls."], "guards": "8", "threat": "High"},
"Night": {"location": "War room", "action": "Strategizing",
"knows": "Losing control", "shares": "Nothing",
"dialogue": ["We cannot fail."], "guards": "10", "threat": "High"}
}
},
{
"name": "Marcia",
"schedule": {
"Morning": {"location": "Slums HQ", "action": "Commanding",
"knows": "Ready to strike", "shares": "Anti-merchant rhetoric",
"dialogue": ["We take the city."], "guards": "5", "threat": "High"},
"Afternoon": {"location": "Supply route", "action": "Securing weapons",
"knows": "Supply chain", "shares": "Selective",
"dialogue": ["Guard the crates."], "guards": "6", "threat": "High"},
"Night": {"location": "Forward camp", "action": "Planning assault",
"knows": "Attack routes", "shares": "Little",
"dialogue": ["Tomorrow we move."], "guards": "8", "threat": "High"}
}
},
{
"name": "Aelius",
"schedule": {
"Morning": {"location": "Hidden chapel", "action": "Preparing ritual",
"knows": "Near completion", "shares": "Nothing",
"dialogue": ["Soon."], "guards": "2 cultists", "threat": "Medium"},
"Afternoon": {"location": "Coastal path", "action": "Inspecting site",
"knows": "Final location", "shares": "Nothing",
"dialogue": ["It is ready."], "guards": "3 cultists", "threat": "High"},
"Night": {"location": "Cliffs", "action": "Testing ritual",
"knows": "Energy unstable", "shares": "Nothing",
"dialogue": ["Almost."], "guards": "5 cultists", "threat": "High"}
}
},
{
"name": "Diego",
"schedule": {
"Morning": {"location": "Tavern", "action": "Posting second warning",
"knows": "Sea connection", "shares": "Everything",
"dialogue": ["YOU DON’T SEE IT??"], "guards": "0", "threat": "None"},
"Afternoon": {"location": "Coast", "action": "Investigating",
"knows": "Ritual hints", "shares": "Ignored",
"dialogue": ["It’s here."], "guards": "0", "threat": "Low"},
"Night": {"location": "Cliffs", "action": "Watching",
"knows": "Too much", "shares": "No one listens",
"dialogue": ["This is wrong."], "guards": "0", "threat": "Low"}
}
}
])

# -------- DAY 16 (Diego disappears) --------
add_day(16, [
{
"name": "Aelius",
"schedule": {
"Morning": {"location": "Coast", "action": "Tracking Diego",
"knows": "He knows too much", "shares": "Nothing",
"dialogue": ["He has seen."], "guards": "3 cultists", "threat": "High"},
"Afternoon": {"location": "Cliffs", "action": "Capturing Diego",
"knows": "Urgent threat", "shares": "Nothing",
"dialogue": ["Take him."], "guards": "5 cultists", "threat": "High"},
"Night": {"location": "Sea caves", "action": "Transporting captive",
"knows": "Final ritual step", "shares": "Nothing",
"dialogue": ["Prepare him."], "guards": "6 cultists", "threat": "High"}
}
}
])

# -------- DAY 20 (Siege) --------
add_day(20, [
{
"name": "Varro",
"schedule": {
"Morning": {"location": "City walls", "action": "Commanding defense",
"knows": "War fully active", "shares": "Orders",
"dialogue": ["Hold the line!"], "guards": "elite squad", "threat": "Very High"},
"Afternoon": {"location": "Inner city", "action": "Fallback",
"knows": "Losing ground", "shares": "Urgency",
"dialogue": ["Fall back!"], "guards": "elite squad", "threat": "Very High"},
"Night": {"location": "Fortress", "action": "Last stand",
"knows": "Collapse imminent", "shares": "Nothing",
"dialogue": ["We hold or die."], "guards": "elite squad", "threat": "Very High"}
}
},
{
"name": "Marcia",
"schedule": {
"Morning": {"location": "Outside walls", "action": "Leading assault",
"knows": "Victory possible", "shares": "Confidence",
"dialogue": ["Forward!"], "guards": "large rebel group", "threat": "Very High"},
"Afternoon": {"location": "Breached gate", "action": "Entering city",
"knows": "Chaos spreading", "shares": "Momentum",
"dialogue": ["Push!"], "guards": "large group", "threat": "Very High"},
"Night": {"location": "Inner districts", "action": "Holding ground",
"knows": "City fractured", "shares": "Minimal",
"dialogue": ["Hold positions."], "guards": "large group", "threat": "Very High"}
}
},
{
"name": "Aelius",
"schedule": {
"Morning": {"location": "Sea caves", "action": "Final preparations",
"knows": "No interruption coming", "shares": "Nothing",
"dialogue": ["They are distracted."], "guards": "6 cultists", "threat": "High"},
"Afternoon": {"location": "Sea caves", "action": "Ritual start",
"knows": "Success imminent", "shares": "Nothing",
"dialogue": ["Begin."], "guards": "8 cultists", "threat": "Very High"},
"Night": {"location": "Sea caves", "action": "Channeling ritual",
"knows": "Completion near", "shares": "Nothing",
"dialogue": ["It comes."], "guards": "elite cultists", "threat": "Very High"}
}
}
])

# SAVE
doc.save("Dynamic_NPC_Phase2.docx")

print("Phase 2 dynamic NPC file created")