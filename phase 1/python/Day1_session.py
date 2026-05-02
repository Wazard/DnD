from docx import Document

doc = Document()

doc.add_heading('SESSIONE 1 – GIORNO 1 (SCALLETTA 2 ORE)', 0)

doc.add_paragraph(
    "Obiettivo:\n"
    "- Introdurre la città\n"
    "- Stabilire il tono (qualcosa non torna)\n"
    "- Far completare 1 quest principale\n"
    "- Seminare dubbi senza spiegazioni\n"
)

# BLOCCO 1
doc.add_heading('0:00 – 0:20 | ARRIVO E TAVERNA', 1)
doc.add_paragraph(
    "Scene:\n"
    "- Arrivo in città\n"
    "- Incontro con l’amico\n"
    "- Introduzione alla mappa e quest board\n\n"
    
    "Dialoghi utili:\n"
    "Amico:\n"
    "\"Roma è sempre Roma… però ultimamente… boh. La roba arriva, ma non come prima.\"\n"
    "\"Se cercate lavoro, lì fuori trovate sempre qualcosa… ma scegliete bene.\"\n\n"
    
    "Diego (se presente):\n"
    "\"Ah siete nuovi? Bene, almeno qualcuno che guarda le cose! Non come questi rincoglioniti!\"\n"
)

# BLOCCO 2
doc.add_heading('0:20 – 0:30 | SCELTA QUEST', 1)
doc.add_paragraph(
    "Lascia i giocatori scegliere.\n"
    "Se esitano troppo:\n"
    "- Un NPC prende una quest dal board\n"
    "- Pressione temporale leggera\n\n"
    
    "Frase utile:\n"
    "\"Se non la prendete voi, la prende qualcun altro.\""
)

# BLOCCO 3
doc.add_heading('0:30 – 1:40 | QUEST PRINCIPALE (Missing Cargo consigliata)', 1)
doc.add_paragraph(
    "Durante il percorso, inserisci 1–2 encounter casuali:\n\n"
    
    "PORTO:\n"
    "- Mare Immobile\n"
    "Dialogo marinaio:\n"
    "\"Te lo giuro… non si muove. Da ore. Non è normale.\"\n\n"
    
    "- Discussione tra scaricatori\n"
    "\"Io ho fatto il mio lavoro! Vai a chiedere a quelli sopra!\"\n\n"
    
    "MAGAZZINI:\n"
    "- Guardie nervose\n"
    "\"Qui non c’è niente da vedere. Girate al largo.\"\n\n"
    
    "Struttura:\n"
    "- Indagine\n"
    "- Scoperta incoerenze\n"
    "- Eventuale incontro con thugs\n"
)

# BLOCCO 4
doc.add_heading('1:40 – 1:55 | RITORNO + CONSEGUENZE', 1)
doc.add_paragraph(
    "Alla fine della quest:\n"
    "- Il mondo reagisce leggermente\n\n"
    
    "Dialoghi:\n"
    "Mercante:\n"
    "\"Strano… sta succedendo sempre più spesso.\"\n\n"
    
    "Lavoratore:\n"
    "\"Meglio non fare troppe domande.\""
)

# BLOCCO 5
doc.add_heading('1:55 – 2:10 | SCENA FINALE (IMPORTANTISSIMA)', 1)
doc.add_paragraph(
    "Chiudi con atmosfera, NON con informazione.\n\n"
    
    "Opzioni:\n"
    "- Diego che borbotta sui simboli\n"
    "- Mercante che smette di parlare quando i PG arrivano\n"
    "- Guardie che controllano qualcuno senza motivo\n\n"
    
    "Dialogo Diego:\n"
    "\"Oh ma guarda caso sparisce tutto e nessuno vede niente… normale no? NORMALISSIMO.\""
)

# SEZIONE ENCOUNTER EXTRA
doc.add_heading('ENCOUNTER EXTRA (SE SERVONO)', 1)
doc.add_paragraph(
    "BASSIFONDI:\n"
    "- Contrabbandiere\n"
    "\"Se vuoi roba vera, non quella ufficiale… devi pagare bene.\"\n\n"
    
    "MERCATO:\n"
    "- Prezzi instabili\n"
    "\"Adesso costa di più. No aspetta, meno. No… lascia stare.\"\n\n"
    
    "VARRO (subtle):\n"
    "- Uomo nel mercato osserva i PG e se ne va\n"
)

# NOTE DM
doc.add_heading('NOTE DM', 1)
doc.add_paragraph(
    "- Non cercare di far fare tutto\n"
    "- 1 quest fatta bene > 3 fatte male\n"
    "- Se rallentano, taglia encounter secondari\n"
    "- Se accelerano, aggiungi tensione (non lore)\n\n"
    
    "Obiettivo finale:\n"
    "\"Qualcosa non torna… ma non sappiamo cosa\""
)

doc.save("Sessione1_Scaletta.docx")

print("Documento creato: Sessione1_Scaletta.docx")