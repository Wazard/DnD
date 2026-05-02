from docx import Document

doc = Document()

doc.add_heading('QUEST – Price Discrepancy', 0)

doc.add_paragraph(
    "Hook (Quest Board):\n"
    "\"Merchant claims supplier is overcharging unfairly. Needs verification.\"\n\n"
    
    "Emessa da:\n"
    "Mercante NON fedele (sotto pressione)\n\n"
    
    "Pagamento:\n"
    "Medio (leggermente sopra la media per indagini)\n\n"
    
    "Obiettivo percepito:\n"
    "Verificare se un fornitore sta gonfiando i prezzi in modo scorretto"
)

# FLOW
doc.add_heading('FLOW', 1)
doc.add_paragraph(
    "1. Incontro con il mercante richiedente\n"
    "2. Raccolta informazioni sui prezzi\n"
    "3. Confronto con altri mercanti / fornitori\n"
    "4. Scoperta discrepanza\n"
    "5. Conclusione ambigua\n"
)

# ENCOUNTERS
doc.add_heading('ENCOUNTERS', 1)

doc.add_paragraph(
    "SOCIAL – Mercante richiedente:\n"
    "- Frustrato, stanco\n"
    "- Non aggressivo, ma insiste sull’ingiustizia\n\n"
    
    "Dialoghi:\n"
    "\"Non è possibile. Stessa merce, prezzo doppio.\"\n"
    "\"O stanno truffando me… o c’è altro.\""
)

doc.add_paragraph(
    "SOCIAL – Fornitore:\n"
    "- Calmo, difensivo ma non ostile\n\n"
    
    "Dialoghi:\n"
    "\"I prezzi sono quelli.\"\n"
    "\"Dipende da chi compra.\" \n"
)

doc.add_paragraph(
    "SOCIAL – Altro mercante (fedelissimo):\n"
    "- Tranquillo, nessun problema apparente\n\n"
    
    "Dialoghi:\n"
    "\"Io non ho avuto aumenti.\" \n"
    "\"Tutto regolare da parte mia.\""
)

# CLUES
doc.add_heading('CLUES (Multiple Interpretations)', 1)
doc.add_paragraph(
    "- Stessa merce, prezzi diversi\n"
    "- Nessuna giustificazione economica reale\n"
    "- Alcuni mercanti non subiscono aumenti\n\n"
    
    "Frasi chiave:\n"
    "\"Dipende da chi sei.\"\n"
    "\"Alcuni hanno condizioni diverse.\" \n\n"
    
    "Possibili interpretazioni:\n"
    "- Truffa del fornitore\n"
    "- Favoritismi\n"
    "- Sistema selettivo (corretto)\n"
)

# OUTCOMES
doc.add_heading('OUTCOMES (FFS)', 1)
doc.add_paragraph(
    "Se i player accusano il fornitore:\n"
    "- Nessuna conseguenza reale\n"
    "- Il sistema rimane invariato\n\n"
    
    "Se indagano a fondo:\n"
    "- Capiscono che non è casuale\n"
    "- Non riescono comunque a identificare il responsabile\n\n"
    
    "Se cercano di aiutare il mercante:\n"
    "- Possibile fallimento commerciale\n"
    "- Il mercante perde accesso a forniture nei giorni successivi\n\n"
    
    "Effetto generale:\n"
    "- + sospetto verso sistema economico\n"
)

# DM NOTES
doc.add_heading('DM NOTES', 1)
doc.add_paragraph(
    "- Non dare mai una spiegazione completa\n"
    "- Nessun NPC deve nominare Varro\n"
    "- Il sistema deve sembrare reale ma invisibile\n\n"
    
    "Tono:\n"
    "Frustrazione, ingiustizia non dimostrabile\n\n"
    
    "Errore da evitare:\n"
    "- Rendere il problema troppo evidente\n"
    "- Dare un colpevole chiaro\n\n"
    
    "Obiettivo finale:\n"
    "\"Le regole economiche non sono uguali per tutti\""
)

doc.save('Price_Discrepancy_Quest.docx')

print("Documento creato: Price_Discrepancy_Quest.docx")