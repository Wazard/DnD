from docx import Document

doc = Document()

doc.add_heading('QUEST – Refused Contract', 0)

doc.add_paragraph(
    "Hook (Quest Board):\n"
    "\"Merchant refuses to deliver agreed goods. Needs mediation.\"\n\n"
    
    "Emessa da:\n"
    "Gilda dei Mercanti (non firmata chiaramente)\n\n"
    
    "Pagamento:\n"
    "Medio-alto (leggermente sopra la media)\n"
)

# FLOW
doc.add_heading('FLOW', 1)
doc.add_paragraph(
    "1. Incontro con il mercante (quartiere mercato o magazzini)\n"
    "2. Tentativo di mediazione\n"
    "3. Eventuale confronto con intermediario\n"
    "4. Risoluzione (successo o fallimento)\n"
)

# ENCOUNTERS
doc.add_heading('ENCOUNTERS', 1)
doc.add_paragraph(
    "SOCIAL – Mercante in crisi\n"
    "- Nervoso, evita contatto visivo\n"
    "- Non aggressivo, ma chiuso\n\n"
    
    "Dialoghi:\n"
    "\"Non è una questione di prezzo…\"\n"
    "\"Non posso più lavorare così.\"\n"
    "\"Le regole… sono cambiate.\"\n\n"
    
    "Se pressato:\n"
    "\"Alcuni non devono seguirle… io sì.\""
)

doc.add_paragraph(
    "SOCIAL – Intermediario (opzionale)\n"
    "- Calmo, controllato\n"
    "- Non minaccia direttamente\n\n"
    
    "Dialoghi:\n"
    "\"Non è complicato. Alcuni accordi vanno rispettati.\"\n"
    "\"Chi collabora… lavora senza problemi.\""
)

# CLUES
doc.add_heading('CLUES (Multiple Interpretations)', 1)
doc.add_paragraph(
    "- Non tutti i mercanti sono sotto le stesse regole\n"
    "- Nessuna minaccia esplicita\n"
    "- Pressione implicita\n\n"
    
    "Possibili interpretazioni:\n"
    "- Problema interno alla gilda\n"
    "- Corruzione locale\n"
    "- Sistema selettivo (corretto ma non confermato)\n"
)

# OUTCOMES
doc.add_heading('OUTCOMES (FFS)', 1)
doc.add_paragraph(
    "Se i player convincono il mercante:\n"
    "- La consegna avviene\n"
    "- Il mercante è visibilmente a disagio\n"
    "- + stabilità apparente nel mercato\n\n"
    
    "Se i player falliscono o si ritirano:\n"
    "- La consegna non avviene\n"
    "- Il mercante sparisce nei giorni successivi (ritardo effetto)\n\n"
    
    "Se affrontano l’intermediario:\n"
    "- Nessun conflitto diretto\n"
    "- Vengono “ricordati” (Varro awareness +1 invisibile)\n"
)

# DM NOTES
doc.add_heading('DM NOTES', 1)
doc.add_paragraph(
    "- NON rivelare mai chi c’è dietro\n"
    "- Nessuno deve dire 'abbiamo paura di qualcuno'\n"
    "- Usa linguaggio vago: regole, condizioni, accordi\n\n"
    
    "Tono:\n"
    "Controllo invisibile, non minaccia diretta\n\n"
    
    "Errore da evitare:\n"
    "- Rendere il conflitto troppo esplicito\n"
    "- Far sembrare il mercante una vittima evidente\n\n"
    
    "Obiettivo finale:\n"
    "\"Non tutti giocano con le stesse regole\""
)

doc.save('Refused_Contract_Quest.docx')

print("Documento creato: Refused_Contract_Quest.docx")