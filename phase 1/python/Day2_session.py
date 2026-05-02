from docx import Document

doc = Document()

doc.add_heading('SESSIONE 2 – GIORNO 2 (SCALLETTA OPERATIVA)', 0)

doc.add_paragraph(
    "Obiettivi:\n"
    "- Consolidare il sospetto (qualcosa è organizzato)\n"
    "- Spostare i PG fuori città\n"
    "- Introdurre economia nascosta (senza rivelarla)\n"
    "- Chiudere con tensione crescente\n"
)

# BLOCCO 1
doc.add_heading('0:00 – 0:20 | RIPRESA SESSIONE', 1)
doc.add_paragraph(
    "Se stanno finendo Giorno 1:\n"
    "- Chiudi eventuale quest rimasta\n\n"
    
    "Dialoghi utili:\n"
    "Amico:\n"
    "\"Avete visto? Non è solo sfortuna… succede sempre più spesso.\"\n\n"
    
    "Ambiente:\n"
    "- Più guardie del giorno prima\n"
    "- Mercanti più nervosi"
)

# BLOCCO 2
doc.add_heading('0:20 – 0:40 | SCELTA QUEST / PARTENZA', 1)
doc.add_paragraph(
    "Spingi verso la carovana senza forzare:\n\n"
    
    "NPC:\n"
    "\"Pagano bene. Troppo bene, se vuoi la mia opinione.\" \n\n"
    
    "Se esitano:\n"
    "- Mostra altri prendere lavori minori\n"
)

# BLOCCO 3
doc.add_heading('0:40 – 2:30 | QUEST CAROVANA (CORE SESSION)', 1)
doc.add_paragraph(
    "STRUTTURA:\n"
    "- Viaggio\n"
    "- Indizi sottili\n"
    "- Lupi\n"
    "- Notte\n"
    "- Falsi banditi\n\n"
    
    "INSERISCI:\n"
    
    "Scena mercato nascosto (subtle):\n"
    "Due uomini si scambiano qualcosa velocemente.\n"
    
    "Dialogo:\n"
    "\"Non qui… dentro le mura.\" \n\n"
    
    "INDIZI DA SPINGERE:\n"
    "- Casse troppo pesanti\n"
    "- Nessun traffico\n"
    "- NPC evitano risposte\n\n"
    
    "IMPORTANTE:\n"
    "- NON spiegare\n"
    "- Lascia dubbi"
)

# BLOCCO 4
doc.add_heading('2:30 – 3:00 | RITORNO IN CITTA’', 1)
doc.add_paragraph(
    "Cambiamenti visibili:\n"
    "- Più controlli\n"
    "- Mercato instabile\n\n"
    
    "Dialoghi:\n"
    "Guardia:\n"
    "\"Controllo di routine.\" \n\n"
    
    "Cittadino:\n"
    "\"Ultimamente controllano tutto.\""
)

# BLOCCO 5
doc.add_heading('3:00 – 3:30 | INTRODUZIONE MERCATO NERO (INDIRETTA)', 1)
doc.add_paragraph(
    "Encounter chiave:\n"
    "Mercante nervoso\n\n"
    
    "Dialogo:\n"
    "\"Se vuoi roba vera… non la trovi qui.\" \n\n"
    
    "Se pressato:\n"
    "\"Ci sono altri giri… ma meglio non chiedere.\" \n\n"
    
    "IMPORTANTE:\n"
    "- Non dare accesso\n"
    "- Solo suggerire"
)

# BLOCCO 6
doc.add_heading('3:30 – 3:45 | CHIUSURA SESSIONE', 1)
doc.add_paragraph(
    "Chiudi con atmosfera:\n\n"
    
    "Opzioni:\n"
    "- Diego che borbotta\n"
    "- Discussione tra mercanti\n"
    "- Guardia che osserva troppo a lungo\n\n"
    
    "Dialogo Diego:\n"
    "\"Oh ma guarda caso… le cose normali spariscono e quelle strane no eh?\""
)

# EXTRA
doc.add_heading('ENCOUNTER EXTRA (SE SERVONO)', 1)
doc.add_paragraph(
    "PORTO:\n"
    "- Mare immobile\n\n"
    
    "MERCATO:\n"
    "- Prezzi che cambiano continuamente\n\n"
    
    "VARRO (subtle):\n"
    "- Uomo elegante osserva e sparisce\n"
)

# NOTE DM
doc.add_heading('NOTE DM', 1)
doc.add_paragraph(
    "- Questa sessione è lunga → non correre\n"
    "- Se i player rallentano, taglia eventi minori\n"
    "- Se accelerano, aggiungi tensione (non lore)\n\n"
    
    "Obiettivo finale:\n"
    "\"C’è un sistema sotto… ma non lo vediamo ancora\""
)

doc.save('Sessione2_Scaletta.docx')

print("Documento creato: Sessione2_Scaletta.docx")