from docx import Document

doc = Document()

doc.add_heading('QUEST – Warehouse Break-ins', 0)

doc.add_paragraph(
    "Hook (Quest Board):\n"
    "\"Repeated break-ins reported at storage facilities. Investigation required.\"\n\n"
    
    "Emessa da:\n"
    "Gilda dei Mercanti\n\n"
    
    "Pagamento:\n"
    "Medio\n\n"
    
    "Obiettivo percepito:\n"
    "Indagare su intrusioni nei magazzini e identificare i responsabili"
)

# FLOW
doc.add_heading('FLOW', 1)
doc.add_paragraph(
    "1. Incontro al porto con rappresentante della gilda\n"
    "2. Spostamento verso i magazzini\n"
    "3. Evento durante il tragitto\n"
    "4. Investigazione scena del crimine\n"
    "5. Raccolta testimonianze\n"
    "6. Tracciamento verso i bassifondi\n"
    "7. Confronto con uomini di Aulus\n"
)

# TRAVEL EVENT
doc.add_heading('EVENTO DURANTE IL TRAGITTO', 1)
doc.add_paragraph(
    "Durante il percorso porto → magazzini:\n\n"
    
    "- Un carro viene fermato da lavoratori agitati\n"
    "- Discussione su carichi mancanti o ritardi\n"
    "- Il capo gilda cerca di calmare la situazione\n\n"
    
    "Dialoghi lavoratori:\n"
    "\"Non arriva più niente!\"\n"
    "\"Prima era regolare!\"\n\n"
    
    "Dialoghi capo gilda:\n"
    "\"Sono problemi temporanei. Continuate a lavorare.\"\n\n"
    
    "Scopo:\n"
    "Mostrare tensione crescente e instabilità logistica"
)

# SCENE
doc.add_heading('SCENA – MAGAZZINO', 1)
doc.add_paragraph(
    "- Finestre rotte\n"
    "- Serrature forzate\n"
    "- Sacchi di grano aperti\n"
    "- Parte del contenuto mancante\n\n"
    
    "Dettaglio chiave:\n"
    "- Tracce di trascinamento verso il mare\n"
    "- Grano gettato in acqua, non rubato per profitto\n\n"
    
    "Conclusione apparente:\n"
    "\"Qualcuno sta distruggendo cibo intenzionalmente\""
)

# CLUES
doc.add_heading('CLUES (Multiple Interpretations)', 1)
doc.add_paragraph(
    "- Nessun tentativo di massimizzare profitto\n"
    "- Azione sistematica, non casuale\n"
    "- Danno mirato su beni essenziali\n\n"
    
    "Possibili interpretazioni:\n"
    "- Sabotaggio economico\n"
    "- Ribellione\n"
    "- Creazione artificiale di scarsità (corretto ma non confermato)\n"
)

# WITNESSES
doc.add_heading('TESTIMONI', 1)
doc.add_paragraph(
    "1. Guardiano del magazzino\n"
    "- Stanco, spaventato\n"
    "- Ha visto figure muoversi di notte\n\n"
    
    "Dialoghi:\n"
    "\"Non erano ladri… non hanno preso tutto.\"\n"
    "\"Sembravano sapere cosa fare.\"\n\n"
    
    "Conduce a:\n"
    "- Direzione bassifondi\n\n"
    
    "2. Pescatore vicino alla costa\n"
    "- Ha visto sacchi gettati in mare\n\n"
    
    "Dialoghi:\n"
    "\"Buttavano via tutto… come se non servisse a nessuno.\"\n\n"
    
    "Conduce a:\n"
    "- Zona portuale degradata\n\n"
    
    "3. Bambino di strada\n"
    "- Ha visto uomini armati\n\n"
    
    "Dialoghi:\n"
    "\"Non vogliono che si parli… stanno giù nei vicoli.\"\n\n"
    
    "Conduce a:\n"
    "- Bassifondi"
)

# SLUMS
doc.add_heading('BASSIFONDI – CONFRONTO', 1)
doc.add_paragraph(
    "I player trovano un gruppo di uomini legati ad Aulus\n\n"
    
    "Comportamento:\n"
    "- Freddi\n"
    "- Intimidatori\n"
    "- Non cercano subito il combattimento\n\n"
    
    "Dialoghi:\n"
    "\"State ficcando il naso dove non dovreste.\"\n"
    "\"Non è affar vostro. Tornate indietro.\"\n"
)

# COMBAT
doc.add_heading('COMBAT (opzionale)', 1)
doc.add_paragraph(
    "Trigger:\n"
    "- I player insistono\n"
    "- O provocano\n\n"
    
    "Composizione:\n"
    "- 3–5 uomini armati (disciplinati)\n\n"
    
    "Durante il combattimento:\n"
    "\"Non sappiamo niente! Facciamo solo quello che ci dicono!\"\n"
    "\"Ordini dall’alto! Basta così!\""
)

# INTERROGATION
doc.add_heading('INTERROGATION', 1)
doc.add_paragraph(
    "Se catturati:\n\n"
    
    "\"Non sappiamo chi decide. Arrivano ordini. Noi eseguiamo.\"\n"
    "\"Non è roba nostra… è più grande.\"\n\n"
    
    "Informazioni:\n"
    "- Non mentono\n"
    "- Non sanno altro\n"
)

# OUTCOMES
doc.add_heading('OUTCOMES (FFS)', 1)
doc.add_paragraph(
    "Se i player fermano gli uomini:\n"
    "- Temporanea riduzione dei sabotaggi\n"
    "- Ma il sistema continua\n\n"
    
    "Se ignorano:\n"
    "- Aumento della scarsità nei giorni successivi\n\n"
    
    "Se collegano i pattern:\n"
    "- + comprensione del sistema economico manipolato\n"
)

# DM NOTES
doc.add_heading('DM NOTES', 1)
doc.add_paragraph(
    "- Non confermare mai che è Varro\n"
    "- Non chiarire se è ribellione o altro\n"
    "- Mantieni ambiguità\n\n"
    
    "Tono:\n"
    "Qualcuno sta manipolando le risorse in modo intenzionale\n\n"
    
    "Errore da evitare:\n"
    "- Trasformare la quest in semplice 'caccia ai ladri'\n"
    "- Dare una spiegazione chiara\n\n"
    
    "Obiettivo finale:\n"
    "\"La scarsità non è un incidente\""
)

doc.save('Warehouse_Breakins_Quest.docx')

print("Documento creato: Warehouse_Breakins_Quest.docx")