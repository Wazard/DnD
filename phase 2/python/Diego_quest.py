from docx import Document

doc = Document()

doc.add_heading('Diego Quest 2 – "IL MARE NON RESPIRA"', 0)

doc.add_paragraph(
"This is Diego’s second quest.\n"
"He is louder, more frantic, and closer to the truth.\n"
"Players should still doubt him—but feel uneasy.\n"
)


def add_block(title, location, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(f"Location: {location}\n")
    doc.add_paragraph(content)


# ---------------- QUEST BOARD ----------------
add_block(
"QUEST BOARD POST",
"TAVERN",
"""
AVVISO SERIO MA TANTO RIDETE COME SEMPRE

Allora adesso basta, NON È PIÙ UNA COSA STRANA, È PEGGIO

IL MARE È FERMO

FERMO

Avete presente il mare? Quello che si muove? NON SI MUOVE

E poi la notte si sente come… respirare, ma NON È VENTO

E le luci giù dalle scogliere, non sono lanterne, NON SONO LANTERNE

Se qualcuno ha ancora un cervello venga stanotte alle scogliere

NON PAGO, e se vi serve pure vi spiego ma poi non dite che non ve l’avevo detto

E smettetela di dire che sono pazzo che qua sparisce la gente

– Diego (quello sano)
"""
)


# ---------------- EVENING ----------------
add_block(
"EVENING – FINDING DIEGO",
"TAVERN → STREETS",
"""
Diego is pacing, visibly stressed.

NEW BEHAVIOR:
- Less comedic, more intense
- Talks faster, interrupts himself
- Gets angry when not believed

DIALOGUE:
- "L’hai visto il mare? DIMMI che l’hai visto!"
- "Non si muove! Non è normale!"
- "E sotto… sotto c’è qualcosa!"

IF CALMED:
- Mentions lights near cliffs
- Mentions "breathing sound"
- Says symbols lead toward the coast now

KEY CLUES:
- Sea is wrong
- Activity moved from docks → cliffs
- Night is critical
"""
)


# ---------------- TRAVEL ----------------
add_block(
"NIGHT – TRAVEL TO CLIFFS",
"TRADE ROADS → COASTAL CLIFFS",
"""
Atmosphere shift:

- Wind increases unnaturally
- Fewer people outside
- Occasional abandoned carts

ENCOUNTERS:
- Refugee: "Don’t go there at night"
- Guard patrol ignoring cliffs entirely

DIEGO:
- "Vedi? Nessuno guarda dove dovrebbe!"
- "Tutti fissati con la città!"
"""
)


# ---------------- ARRIVAL ----------------
add_block(
"NIGHT – ARRIVAL AT CLIFFS",
"COASTAL CLIFFS",
"""
Atmosphere:

- Sea is unnaturally still
- No waves crashing
- Sound is wrong (low, rhythmic)

IMPORTANT DETAIL:
The “breathing” is slow and deep

DIEGO (quiet for once):
- "Lo senti?"

PASSIVE CLUES:
- Symbols carved into rocks
- Footprints going down toward caves
- Wax residue near edges
"""
)


# ---------------- CORE INVESTIGATION ----------------
add_block(
"NIGHT – INVESTIGATION",
"COASTAL CLIFFS → SEA CAVES ENTRANCE",
"""
PLAYERS CAN:

1) FOLLOW FOOTPRINTS
→ Leads toward hidden descent

2) OBSERVE SEA
→ Notice no natural movement
→ Something shifts BELOW surface

3) INVESTIGATE SYMBOLS
→ Same as docks, but larger and deliberate

DIEGO:
- "Non sono segni a caso!"
- "È una mappa! O un rituale!"

DM NOTE:
This is first strong cult hint.
"""
)


# ---------------- CORE EVENT ----------------
add_block(
"NIGHT – CORE EVENT",
"SEA CAVE ENTRANCE",
"""
CHOOSE OR COMBINE:

1) LIGHTS BELOW
- Faint glow inside caves
- Moving shadows (not clearly human)

2) SOUND RISES
- Breathing becomes louder
- Almost synchronized with environment

3) FIGURES DESCEND
- Hooded figures carrying something
- Same crates from docks

IF PLAYERS FOLLOW:
- Partial ritual glimpse
- Chanting (unintelligible)

DO NOT reveal full cult yet
"""
)


# ---------------- ENCOUNTERS ----------------
add_block(
"NIGHT – ENCOUNTERS",
"CLIFFS / CAVE EDGE",
"""
- 2–3 cultists (defensive, not aggressive)
- Environmental danger (slipping cliffs)
- Sudden silence moments

SPECIAL:
If players are seen:
→ Cultists withdraw instead of fighting fully

DM NOTE:
They are not ready to confront players yet
"""
)


# ---------------- REVELATION ----------------
add_block(
"LATE NIGHT – REALIZATION",
"CLIFFS",
"""
PLAYERS SHOULD REALIZE:

- Activity moved from docks → sea
- Symbols are intentional and repeated
- Something is happening BELOW

MISLEADING CONCLUSIONS:
- Smuggling via caves
- Secret meeting location
- Rebel hideout

TRUE DIRECTION:
- Ritual site forming

DIEGO:
- "ADESSO CAPITE?!"
- "NON È COMMERCIO!"
"""
)


# ---------------- DIEGO CHARACTER SHIFT ----------------
add_block(
"DIEGO SHIFT",
"AFTER EVENT",
"""
Diego is different now:

- Less funny
- More intense
- Slightly scared

DIALOGUE:
- "Non dovevo venire da solo prima..."
- "Mi hanno quasi visto..."

IMPORTANT:
He is now on the cult’s radar
"""
)


# ---------------- AFTERMATH ----------------
add_block(
"AFTERMATH",
"RETURN / SPLIT",
"""
IF PLAYERS SUPPORT DIEGO:
- He trusts them fully
- Will push harder next time

IF THEY DISMISS HIM:
- He goes alone next time

THIS LEADS TO:
→ His disappearance (Day 16)

FINAL IMAGE:
The sea remains still.

DM LINE:
"You wait for a wave… but none comes."
"""
)


# ---------------- HIDDEN MECHANICS ----------------
add_block(
"HIDDEN MECHANICS",
"DM ONLY",
"""
Players gain:

DEEP PATTERN AWARENESS

Effects:
- Recognize coastal clues faster
- Increased chance to notice cult presence
- Diego becomes emotionally tied to party

FLAG:
Cult is now aware of “interference”
"""
)


# SAVE
doc.save("Diego_Quest_2_COMPLETE.docx")

print("Diego Quest 2 document created!")