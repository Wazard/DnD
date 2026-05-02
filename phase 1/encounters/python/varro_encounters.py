from docx import Document

doc = Document()

def titolo(t):
    doc.add_heading(t, 0)

def sezione(t):
    doc.add_heading(t, 1)

def scena(titolo_scena, paragrafi):
    doc.add_heading(titolo_scena, 2)
    for p in paragrafi:
        doc.add_paragraph(p)

# TITOLO
titolo("Varro – Scene di Interazione Nascosta (Giorni 1–5)")

# INTRO
sezione("Nota per il Master")
doc.add_paragraph(
    "Le seguenti scene permettono ai giocatori di incontrare Varro senza conoscerne l’identità. "
    "Ogni interazione deve sembrare casuale. Il punto è il riconoscimento tardivo."
)

# -----------------------
# GIORNO 1
# -----------------------
sezione("Giorno 1")

scena("L’Uomo nel Mercato", [
    "Tra la folla del mercato, un uomo ben vestito parla con un mercante.",
    "Non alza la voce, ma la conversazione termina rapidamente.",
    "Il mercante annuisce, teso.",
    "L’uomo osserva i giocatori per un istante, come se li stesse valutando.",
    "Poi si allontana, seguito da due guardie."
])

scena("Il Documento Smarrito", [
    "Un funzionario lascia cadere un rotolo sigillato.",
    "Il sigillo mostra tre linee sottili parallele.",
    "Quando se ne accorge, diventa nervoso e chiede subito indietro il documento.",
    "Offre una ricompensa pur di riaverlo senza domande."
])

# -----------------------
# GIORNO 2
# -----------------------
sezione("Giorno 2 – Scorta")

scena("La Scorta del Nobile", [
    "Un incarico ben pagato richiede di scortare un carico attraverso la città.",
    "Il committente è un uomo elegante, calmo, con due guardie già al seguito.",
    "Eppure vuole anche i giocatori.",
    "Durante il tragitto evita le strade affollate e osserva ogni dettaglio.",
    "Il carico è sigillato e insolitamente leggero.",
    "Se aperto, contiene documenti e oggetti marchiati con lo stesso simbolo.",
    "Alla fine paga senza discutere e osserva i giocatori come per ricordarli."
])

# -----------------------
# GIORNO 3
# -----------------------
sezione("Giorno 3")

scena("Presenza Silenziosa", [
    "Lo stesso uomo appare brevemente in un’altra zona della città.",
    "Le persone attorno cambiano atteggiamento.",
    "Alcuni smettono di parlare.",
    "Lui non fa nulla, ma la sua presenza pesa."
])

scena("Mercante Spaventato", [
    "Un mercante chiede aiuto per consegnare un messaggio.",
    "È agitato e parla a bassa voce.",
    "Dice solo: 'Non posso dire di no una seconda volta.'",
    "Il messaggio riguarda forniture da riorganizzare."
])

# -----------------------
# EXTRA
# -----------------------
sezione("Incontri Aggiuntivi")

scena("Carico Deviato", [
    "Una carovana è stata deviata senza spiegazione.",
    "I documenti riportano lo stesso simbolo.",
    "Nessuno sa chi abbia dato l’ordine."
])

scena("Guardie Private", [
    "Uomini armati senza insegne sostituiscono guardie cittadine.",
    "Agiscono con sicurezza e senza opposizione."
])

scena("Offerta di Lavoro", [
    "Un intermediario offre lavoro ben pagato.",
    "Non fa domande e non dà spiegazioni.",
    "Il simbolo è presente anche qui."
])

# SALVA FILE
doc.save("varro_scene_interazioni.docx")