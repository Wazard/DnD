from docx import Document

doc = Document()

doc.add_heading('PIANO DI VARRO E STRUTTURA DEGLI ENDING', 0)

# INTRO
doc.add_heading('Obiettivo di Varro', 1)
doc.add_paragraph(
    "Varro non vuole distruggere l’economia.\n"
    "Vuole renderla instabile per poi stabilizzarla sotto il suo controllo.\n\n"
    "Metodo:\n"
    "- Distribuzione (carichi e rotte)\n"
    "- Prezzi (selettivi)\n"
    "- Accesso (chi può lavorare)\n"
)

# GIORNI 1-2
doc.add_heading('Giorni 1–2 (Setup invisibile)', 1)
doc.add_paragraph(
    "Varro crea instabilità senza esporsi.\n"
    "- Ritardi nei carichi\n"
    "- Errori logistici\n"
    "- Prime mancanze\n\n"
    
    "Azioni:\n"
    "- Usa Aulus per furti mirati\n"
    "- Cassian insabbia le denunce\n"
    "- Offre protezione ai mercanti selezionati\n\n"
    
    "Effetto:\n"
    "Instabilità percepita, nessun colpevole chiaro"
)

# GIORNI 3-5
doc.add_heading('Giorni 3–5 (Instabilità controllata)', 1)
doc.add_paragraph(
    "Varro espande la sua rete.\n\n"
    
    "Azioni:\n"
    "- Blocchi selettivi dei carichi\n"
    "- Prezzi differenziati\n"
    "- Introduzione monete false per destabilizzare il mercato\n"
    "- Pizzo sui mercanti non utili\n\n"
    
    "Effetto:\n"
    "- Prezzi aumentano (+10%, +20% metalli)\n"
    "- Mercato incoerente\n"
    "- Prime tensioni tra mercanti"
)

# GIORNI 6-7
doc.add_heading('Giorni 6–7 (Pressione reale)', 1)
doc.add_paragraph(
    "Varro consolida il controllo.\n\n"
    
    "Azioni:\n"
    "- Taglio forniture ai non fedeli\n"
    "- Riduzione importazioni esterne\n"
    "- Sparizioni mirate\n"
    "- Protezione selettiva (chi paga è protetto)\n\n"
    
    "Effetto:\n"
    "- Differenze evidenti tra mercanti\n"
    "- Risentimento verso la gilda\n"
    "- Aumento tensione sociale"
)

# GIORNI 8-9
doc.add_heading('Giorni 8–9 (Fase critica)', 1)
doc.add_paragraph(
    "Varro passa al controllo visibile.\n\n"
    
    "Azioni:\n"
    "- Introduzione pirati per ridurre afflussi\n"
    "- Aumento presenza guardie\n"
    "- Controllo dell’informazione\n"
    "- Apparizioni pubbliche come salvatore\n\n"
    
    "Effetto:\n"
    "- Divisione della città\n"
    "- Crescente supporto a Varro"
)

# GIORNO 10
doc.add_heading('Giorno 10 (Collasso e salvezza)', 1)
doc.add_paragraph(
    "Il sistema raggiunge il culmine.\n\n"
    
    "Effetti:\n"
    "- Mercato collassato (prezzi x1.75)\n"
    "- Varro controlla quasi tutto\n"
    "- Gilda sotto Lucius\n"
    "- Quintus domina il traffico marittimo\n\n"
    
    "Percezione pubblica:\n"
    "Solo Varro può salvare la città"
)

# TRANSIZIONI ENDING
doc.add_heading('Transizioni degli Ending', 1)

# BAD -> MID
doc.add_heading('Da BAD a MID (Giorni 5–7)', 2)

doc.add_paragraph(
    "Metodo 1 – Esporre la selettività\n"
    "- Dimostrare differenze nei prezzi e nelle condizioni\n"
    "- Rendere pubblico il sistema\n\n"
    
    "Quest suggerite:\n"
    "- Audit of the Ledgers\n"
    "- Public Accusation at the Forum\n\n"
    
    "Metodo 2 – Proteggere un nodo indipendente\n"
    "- Salvare un mercante o una rotta non controllata\n\n"
    
    "Quest suggerite:\n"
    "- Protect the Grain Route\n"
    "- Last Independent Merchant"
)

# MID -> GOOD
doc.add_heading('Da MID a GOOD (Giorni 8–9)', 2)

doc.add_paragraph(
    "Metodo 1 – Colpire gli intermediari\n"
    "- Eliminare o smascherare Cassian, Lucius o Aulus\n\n"
    
    "Quest suggerite:\n"
    "- Follow the Tax Collector\n"
    "- Break the Chain of Command\n\n"
    
    "Metodo 2 – Bloccare la narrativa di Varro\n"
    "- Impedire che venga visto come salvatore\n\n"
    
    "Quest suggerite:\n"
    "- Stop the Public Address\n"
    "- Expose the Noble Merchant"
)

# NOTE DM
doc.add_heading('Note DM', 1)
doc.add_paragraph(
    "- Varro non è onnipotente\n"
    "- Il sistema deve sembrare reale ma non spiegato\n"
    "- I player devono poter influenzare il risultato\n\n"
    
    "Regola pratica:\n"
    "Ogni 2 giorni mostrare un segnale chiaro del sistema\n"
)

doc.save('Varro_Plan_and_Endings.docx')

print("Documento creato: Varro_Plan_and_Endings.docx")