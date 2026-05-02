from docx import Document

doc = Document()

doc.add_heading('QUEST – Warehouse Dispute', 0)

doc.add_paragraph(
    "Hook (Quest Board):\n"
    "\"Disturbance at warehouse. Workers refusing to leave. Assistance needed.\"\n\n"
    
    "Emessa da:\n"
    "Mercante locale (fedelissimo al sistema, ma non dichiarato)\n\n"
    
    "Pagamento:\n"
    "Medio\n\n"
    
    "Obiettivo percepito:\n"
    "Risoluzione di un conflitto tra lavoratori e gestione del magazzino"
)

# FLOW
doc.add_heading('FLOW', 1)
doc.add_paragraph(
    "1. Arrivo al magazzino\n"
    "2. Tensione già presente\n"
    "3. Tentativo di mediazione\n"
    "4. Escalation → possibile combattimento\n"
    "5. Risoluzione e conseguenze\n"
)

# ENCOUNTER
doc.add_heading('ENCOUNTERS', 1)

doc.add_paragraph(
    "SCENA INIZIALE:\n"
    "- Gruppo di lavoratori davanti al magazzino\n"
    "- Mercante + 1–2 uomini di supporto\n"
    "- Nessuno ha ancora attaccato\n"
)

doc.add_paragraph(
    "Dialoghi lavoratori:\n"
    "\"Non lavoriamo più così.\"\n"
    "\"I prezzi cambiano ogni giorno!\"\n"
    "\"Non è quello che avevamo accordato!\"\n"
)

doc.add_paragraph(
    "Dialoghi mercante:\n"
    "\"Gli accordi sono cambiati.\"\n"
    "\"Chi vuole lavorare, lavora.\"\n"
)

doc.add_paragraph(
    "Nota:\n"
    "Nessuno spiega mai il motivo reale del cambiamento."
)

# TRIGGER COMBAT
doc.add_heading('TRIGGER COMBAT', 1)
doc.add_paragraph(
    "Il combattimento inizia se:\n"
    "- I player prendono una posizione forte\n"
    "- La tensione sale troppo\n"
    "- Qualcuno provoca o minaccia apertamente\n\n"
    
    "NON forzare il combattimento automaticamente."
)

# COMBAT
doc.add_heading('COMBAT', 1)
doc.add_paragraph(
    "Composizione:\n"
    "- 4–6 lavoratori (combattenti improvvisati)\n"
    "- 1–2 uomini esperti (legati al sistema)\n\n"
    
    "Differenze:\n"
    "- Lavoratori: caotici, poco coordinati\n"
    "- Uomini esperti: precisi, silenziosi, controllati\n"
)

doc.add_paragraph(
    "Dettagli durante il fight:\n"
    "- Gli uomini esperti non urlano\n"
    "- Colpiscono in modo mirato\n"
    "- Non sembrano coinvolti emotivamente\n"
)

# CLUES
doc.add_heading('CLUES (Multiple Interpretations)', 1)
doc.add_paragraph(
    "- Prezzi instabili\n"
    "- Condizioni cambiate improvvisamente\n"
    "- Non tutti i lavoratori reagiscono allo stesso modo\n\n"
    
    "Possibili interpretazioni:\n"
    "- Problema sindacale\n"
    "- Mercante scorretto\n"
    "- Sistema economico che cambia (corretto)\n"
)

# OUTCOMES
doc.add_heading('OUTCOMES (FFS)', 1)
doc.add_paragraph(
    "Se i player supportano i lavoratori:\n"
    "- Il magazzino viene bloccato\n"
    "- Le merci non partono\n"
    "- Instabilità locale aumenta\n\n"
    
    "Se supportano il mercante:\n"
    "- Il lavoro riprende\n"
    "- I lavoratori si disperdono\n"
    "- Atmosfera di controllo e silenzio\n\n"
    
    "Se cercano mediazione:\n"
    "- Risultato instabile\n"
    "- Possibile escalation ritardata (giorni successivi)\n"
)

# DM NOTES
doc.add_heading('DM NOTES', 1)
doc.add_paragraph(
    "- Non rendere nessuna fazione 'giusta'\n"
    "- Evita di spiegare il sistema\n"
    "- Lascia che i player vedano solo effetti\n\n"
    
    "Tono:\n"
    "Tensione sociale, sistema invisibile\n\n"
    
    "Errore da evitare:\n"
    "- Trasformare la scena in 'buoni vs cattivi'\n"
    "- Dare spiegazioni dirette\n\n"
    
    "Obiettivo finale:\n"
    "\"Le regole sono cambiate… ma non per tutti\""
)

doc.save('Warehouse_Dispute_Quest.docx')

print("Documento creato: Warehouse_Dispute_Quest.docx")