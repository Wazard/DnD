from docx import Document

doc = Document()

doc.add_heading('QUEST – Spoiled Shipment', 0)

doc.add_paragraph(
    "Hook (Quest Board):\n"
    "\"Food shipment arrived damaged. Suspected sabotage. Investigation needed.\"\n\n"
    
    "Emessa da:\n"
    "Mercante fedele (protetto dal sistema, ma non dichiarato)\n\n"
    
    "Pagamento:\n"
    "Medio\n\n"
    
    "Obiettivo percepito:\n"
    "Indagare su un carico rovinato e prevenire ulteriori perdite"
)

# FLOW
doc.add_heading('FLOW', 1)
doc.add_paragraph(
    "1. Ispezione del carico danneggiato\n"
    "2. Raccolta indizi\n"
    "3. Tracciamento dei responsabili\n"
    "4. Confronto / combattimento\n"
    "5. Risoluzione ambigua\n"
)

# ENCOUNTERS
doc.add_heading('ENCOUNTERS', 1)

doc.add_paragraph(
    "SCENA INIZIALE – MAGAZZINO:\n"
    "- Carico alimentare danneggiato\n"
    "- Sacchi aperti, contenuto inutilizzabile\n"
    "- Nessun furto evidente\n\n"
    
    "Dialoghi mercante:\n"
    "\"Non hanno preso niente… hanno solo distrutto tutto.\"\n"
    "\"Questo non è lavoro da ladri.\""
)

doc.add_paragraph(
    "INDAGINE:\n"
    "- Tracce portano verso zona isolata / magazzini secondari\n"
    "- Segni di passaggio organizzato\n\n"
    
    "Dettaglio chiave:\n"
    "Danno mirato, non casuale"
)

# COMBAT
doc.add_heading('COMBAT', 1)
doc.add_paragraph(
    "Incontro con 3–5 sabotatori\n\n"
    
    "Comportamento:\n"
    "- Coordinati\n"
    "- Non cercano di rubare\n"
    "- Focalizzati sul distruggere\n\n"
    
    "Dialoghi durante il fight:\n"
    "\"Non è per voi!\"\n"
    "\"Non capite cosa state proteggendo!\"\n"
    "\"Non doveva arrivare!\""
)

# CLUES
doc.add_heading('CLUES (Multiple Interpretations)', 1)
doc.add_paragraph(
    "- Nessun furto → non è profitto\n"
    "- Danno selettivo\n"
    "- Azione organizzata\n\n"
    
    "Possibili interpretazioni:\n"
    "- Ribelli\n"
    "- Concorrenti\n"
    "- Sabotaggio mirato (corretto)\n"
)

# INTERROGATION
doc.add_heading('INTERROGATION (se catturati)', 1)
doc.add_paragraph(
    "Se interrogati:\n\n"
    
    "\"Meglio questo che farli arrivare.\"\n"
    "\"Non è cibo… è controllo.\" \n\n"
    
    "Non danno dettagli concreti.\n"
    "Non nominano organizzazioni."
)

# OUTCOMES
doc.add_heading('OUTCOMES (FFS)', 1)
doc.add_paragraph(
    "Se i player fermano i sabotatori:\n"
    "- Il sistema continua a funzionare\n"
    "- Più stabilità apparente\n\n"
    
    "Se falliscono:\n"
    "- Più carichi danneggiati nei giorni successivi\n"
    "- Aumento prezzi più rapido\n\n"
    
    "Se indagano a fondo:\n"
    "- Capiscono che il sabotaggio è mirato\n"
    "- Non capiscono da chi"
)

# DM NOTES
doc.add_heading('DM NOTES', 1)
doc.add_paragraph(
    "- NON rendere i sabotatori chiaramente 'buoni' o 'cattivi'\n"
    "- NON spiegare chi sono\n"
    "- Lascia ambiguità totale\n\n"
    
    "Tono:\n"
    "Qualcuno sta colpendo il sistema… ma perché?\n\n"
    
    "Errore da evitare:\n"
    "- Trasformare il fight in 'banditi casuali'\n"
    "- Dare identità chiara ai nemici\n\n"
    
    "Obiettivo finale:\n"
    "\"Qualcuno sta interferendo… ma non sappiamo chi né perché\""
)

doc.save('Spoiled_Shipment_Quest.docx')

print("Documento creato: Spoiled_Shipment_Quest.docx")