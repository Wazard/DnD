from docx import Document

doc = Document()

doc.add_heading('Shadows Over Rome – Phase 1 NPC Dynamic Sheet', 0)

doc.add_paragraph(
"NPCs move and evolve daily.\n"
"They are NOT always in the same place.\n"
"Use this to create intersections, misses, and tension.\n"
)

def add_npc_block(doc, name, day, schedule):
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
        add_npc_block(doc, npc["name"], day, npc["schedule"])


# -------- DAY DEFINITIONS --------

def day1():
    return [
        {
            "name": "Varro",
            "schedule": {
                "Morning": {"location": "Market", "action": "Inspecting trade", "knows": "Testing shortages",
                            "shares": "Minor delays", "dialogue": ["Small disruptions happen."],
                            "guards": "2", "threat": "Medium"},
                "Afternoon": {"location": "Council Hall", "action": "Negotiating", "knows": "Political entry",
                              "shares": "Nothing clear", "dialogue": ["We need stability."],
                              "guards": "3", "threat": "Medium"},
                "Night": {"location": "Estate", "action": "Private meeting", "knows": "Supply manipulation",
                          "shares": "Nothing", "dialogue": ["Leave."],
                          "guards": "4", "threat": "High"}
            }
        },
        {
            "name": "Marcia",
            "schedule": {
                "Morning": {"location": "Slums", "action": "Talking to people",
                            "knows": "Food shortage truth", "shares": "Blames merchants",
                            "dialogue": ["People are starving."], "guards": "1", "threat": "Low"},
                "Afternoon": {"location": "Back alley", "action": "Planning",
                              "knows": "Organizing", "shares": "Partial truth",
                              "dialogue": ["We act soon."], "guards": "2", "threat": "Medium"},
                "Night": {"location": "Safehouse", "action": "Hiding",
                          "knows": "Unrest rising", "shares": "Little",
                          "dialogue": ["Not here."], "guards": "2", "threat": "Medium"}
            }
        },
        {
            "name": "Aelius",
            "schedule": {
                "Morning": {"location": "Unknown", "action": "Observing",
                            "knows": "Ritual plan", "shares": "Nothing",
                            "dialogue": ["Soon."], "guards": "0", "threat": "Low"},
                "Afternoon": {"location": "Docks shadows", "action": "Marking crates",
                              "knows": "Logistics", "shares": "Nothing",
                              "dialogue": ["You do not see."], "guards": "1", "threat": "Medium"},
                "Night": {"location": "Docks", "action": "Supervising cargo",
                          "knows": "Cult transport", "shares": "Nothing",
                          "dialogue": ["Take them."], "guards": "2", "threat": "High"}
            }
        },
        {
            "name": "Diego",
            "schedule": {
                "Morning": {"location": "Tavern", "action": "Ranting",
                            "knows": "Patterns", "shares": "Everything",
                            "dialogue": ["It's all connected!"], "guards": "0", "threat": "None"},
                "Afternoon": {"location": "Docks", "action": "Investigating",
                              "knows": "Symbols", "shares": "Too much",
                              "dialogue": ["Look at this mark!"], "guards": "0", "threat": "None"},
                "Night": {"location": "Docks", "action": "Watching",
                          "knows": "Suspicious movement", "shares": "Ignored",
                          "dialogue": ["They move at night!"], "guards": "0", "threat": "Low"}
            }
        }
    ]


def day5():
    return [
        {
            "name": "Varro",
            "schedule": {
                "Morning": {"location": "Warehouse district", "action": "Inspecting stock",
                            "knows": "Artificial shortage", "shares": "Blames theft",
                            "dialogue": ["Supplies are being stolen."], "guards": "3", "threat": "Medium"},
                "Afternoon": {"location": "Council", "action": "Pressuring officials",
                              "knows": "Control expanding", "shares": "Half-truths",
                              "dialogue": ["We must act decisively."], "guards": "3", "threat": "Medium"},
                "Night": {"location": "Estate", "action": "Planning expansion",
                          "knows": "Near control", "shares": "Nothing",
                          "dialogue": ["Soon."], "guards": "5", "threat": "High"}
            }
        },
        {
            "name": "Marcia",
            "schedule": {
                "Morning": {"location": "Slums", "action": "Recruiting",
                            "knows": "Food hoarding", "shares": "Blames merchant",
                            "dialogue": ["They’re starving us."], "guards": "2", "threat": "Medium"},
                "Afternoon": {"location": "Warehouse outskirts", "action": "Planning theft",
                              "knows": "Supply routes", "shares": "Selective",
                              "dialogue": ["We take it back."], "guards": "3", "threat": "Medium"},
                "Night": {"location": "Warehouse", "action": "Raid",
                          "knows": "Execution of theft", "shares": "None",
                          "dialogue": ["Move fast."], "guards": "4", "threat": "High"}
            }
        },
        {
            "name": "Aelius",
            "schedule": {
                "Morning": {"location": "Hidden chapel", "action": "Preparing symbols",
                            "knows": "Ritual spreading", "shares": "Nothing",
                            "dialogue": ["The pattern grows."], "guards": "1", "threat": "Medium"},
                "Afternoon": {"location": "Warehouse shadows", "action": "Observing chaos",
                              "knows": "Using unrest", "shares": "Nothing",
                              "dialogue": ["Perfect."], "guards": "1", "threat": "Medium"},
                "Night": {"location": "Docks", "action": "Selecting victims",
                          "knows": "Targets", "shares": "Nothing",
                          "dialogue": ["This one."], "guards": "3", "threat": "High"}
            }
        },
        {
            "name": "Diego",
            "schedule": {
                "Morning": {"location": "Tavern board", "action": "Posting warning",
                            "knows": "Symbol everywhere", "shares": "All",
                            "dialogue": ["Nobody listens!"], "guards": "0", "threat": "None"},
                "Afternoon": {"location": "Docks", "action": "Tracking crates",
                              "knows": "Movement pattern", "shares": "Ignored",
                              "dialogue": ["Same crates!"], "guards": "0", "threat": "Low"},
                "Night": {"location": "Hidden dock spot", "action": "Spying",
                          "knows": "Cult activity", "shares": "No one believes him",
                          "dialogue": ["I KNEW IT!"], "guards": "0", "threat": "Low"}
            }
        }
    ]


# GENERATE ONLY KEY DAYS (you can expand similarly)
add_day(1, day1())
add_day(5, day5())

# SAVE
doc.save("Dynamic_NPC_Phase1.docx")

print("Dynamic NPC file created")