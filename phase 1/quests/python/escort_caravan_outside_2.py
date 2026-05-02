from docx import Document

doc = Document()

doc.add_heading('Day 2 Quest – Escort Grain Caravan (Expanded Version)', 0)

doc.add_paragraph(
    "Obiettivo:\n"
    "- Rafforzare il sospetto senza rivelare la verità\n"
    "- Introdurre economia nascosta\n"
    "- Mantenere ambiguità\n"
)

# HOOK
doc.add_heading('HOOK – QUEST BOARD', 1)
doc.add_paragraph(
    "\"High priority caravan – guards needed.\"\n\n"
    "Pagamento alto, durata 2 giorni.\n"
    "Dettaglio importante: troppo ben pagato per semplice grano."
)

# NPC
doc.add_heading('NPC – Cassian Luro', 1)
doc.add_paragraph(
    "Calmo, preciso, distaccato.\n\n"
    "Dialoghi:\n"
    "\"Meno domande fate, meglio è per tutti.\"\n"
    "\"Il lavoro è semplice: proteggere e consegnare.\""
)

# DETTAGLI CAROVANA
doc.add_heading('CAROVANA – INDIZI INTERNI', 1)
doc.add_paragraph(
    "- Alcune casse più pesanti del normale\n"
    "- Suono metallico se urtate\n"
    "- Sigilli perfetti, troppo perfetti\n\n"
    
    "Dialoghi NPC:\n"
    "Guidatore:\n"
    "\"Grano? Sì… più o meno.\" (evita contatto visivo)\n\n"
    
    "Assistente:\n"
    "\"Non siamo pagati per controllare cosa trasportiamo.\""
)

# VIAGGIO
doc.add_heading('VIAGGIO – ATMOSFERA', 1)
doc.add_paragraph(
    "Indizi esterni:\n"
    "- Campi troppo silenziosi\n"
    "- Nessun altro commercio\n"
    "- Animali assenti\n\n"
    
    "Dialoghi:\n"
    "\"Strano… questa strada era sempre piena.\""
)

# EVENTO BOSCO
doc.add_heading('SCENA – BOSCO / STRADA ISOLATA', 1)
doc.add_paragraph(
    "Segnali:\n"
    "- Rumori lontani non identificabili\n"
    "- Eco strana\n"
    "- Sensazione di essere osservati\n\n"
    
    "Dialogo:\n"
    "Handler:\n"
    "\"Non fermiamoci qui.\""
)

# COMBAT 1
doc.add_heading('ENCOUNTER 1 – LUPI', 1)
doc.add_paragraph(
    "Lupi affamati.\n\n"
    "Dettaglio:\n"
    "- Attaccano troppo aggressivamente\n"
    "- Fame innaturale\n"
)

# NOTTE
doc.add_heading('NOTTE – CAMPO', 1)
doc.add_paragraph(
    "Atmosfera:\n"
    "- Silenzio totale\n"
    "- Nessuna luce lontana\n\n"
    
    "Dettaglio importante:\n"
    "Una cassa emette suono metallico chiaro\n\n"
    
    "Dialogo (se notato):\n"
    "Handler:\n"
    "\"Struttura interna… rinforzi. Niente di importante.\""
)

# COMBAT 2
doc.add_heading('ENCOUNTER 2 – FALSI BANDITI', 1)
doc.add_paragraph(
    "Combattimento difficile.\n\n"
    
    "Dialoghi:\n"
    "\"Lasciate i carri e nessuno si fa male.\"\n\n"
    
    "Indizi:\n"
    "- Movimento coordinato\n"
    "- Attaccano i carri, non i PG\n"
    "- Ritirata ordinata\n"
)

# INTERROGATORIO
doc.add_heading('INTERROGATORIO (SE CATTURATI)', 1)
doc.add_paragraph(
    "Se interrogati:\n\n"
    
    "\"Non sapete con cosa state giocando.\"\n"
    "\"Non è roba vostra.\"\n"
    "\"Non è solo grano.\" \n\n"
    
    "NON rivelano altro."
)

# SE APRONO IL CARICO
doc.add_heading('SE I PG APRONO IL CARICO', 1)
doc.add_paragraph(
    "Contenuto:\n"
    "- Armi smontate\n"
    "- Parti metalliche agricole… modificate\n\n"
    
    "Interpretazione:\n"
    "- Sembrano attrezzi agricoli\n"
    "- Ma possono essere armi\n\n"
    
    "Reazione NPC:\n"
    "Handler diventa freddo:\n"
    "\"Chiudete. Subito.\"\n"
    "\"Non avete visto niente.\""
)

# SE RUBANO
doc.add_heading('SE I PG RUBANO ARMI', 1)
doc.add_paragraph(
    "Al ritorno in città:\n\n"
    
    "Perquisizione guardie:\n"
    "\"Controllo di routine.\" \n\n"
    
    "Se trovate:\n"
    "- Confisca immediata\n"
    "- Possibile arresto leggero\n\n"
    
    "Dialogo guardia:\n"
    "\"Questa roba non dovrebbe essere qui.\""
)

# CONSEGNA
doc.add_heading('CONSEGNA', 1)
doc.add_paragraph(
    "Scarico rapido.\n"
    "Nessuna conversazione.\n\n"
    
    "Dialogo:\n"
    "\"Grazie. Il vostro lavoro finisce qui.\""
)

# RITORNO
doc.add_heading('RITORNO IN CITTA’', 1)
doc.add_paragraph(
    "Segnali:\n"
    "- Più guardie\n"
    "- Controlli casuali\n"

    "Dialogo cittadino:\n"
    "\"Ultimamente controllano tutto.\""
)

# NOTE DM
doc.add_heading('NOTE DM', 1)
doc.add_paragraph(
    "- Non confermare mai il contrabbando apertamente\n"
    "- Tutto deve avere doppia interpretazione\n"
    "- Premia curiosità ma non dare risposte\n\n"
    
    "Feeling finale:\n"
    "\"Era solo un lavoro… ma qualcosa non torna\""
)

doc.save('Day2_Caravan_Expanded.docx')

print("Documento creato: Day2_Caravan_Expanded.docx")