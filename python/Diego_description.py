from docx import Document
from docx.shared import Pt

doc = Document()

# Titolo
doc.add_heading('DOSSIER PNG: DIEGO', 0)

# Sezione: Concetto Base
doc.add_heading('Concetto Base', 1)
doc.add_paragraph(
    "Diego è lo stereotipo del boomer italiano complottista. Rumoroso, emotivo, volgare e assolutamente convinto "
    "che tutto sia collegato. Crede a ogni teoria del complotto contemporaneamente, senza alcun filtro. Viene spesso "
    "considerato un pazzo—ma in realtà individua spesso pattern reali, traendone però conclusioni sbagliate.\n\n"
    "Funzionalmente, Diego è un PNG di tipo 'segnale nascosto nel rumore'."
)

# Sezione: Funzione al Tavolo
doc.add_heading('Funzione al Tavolo', 1)
doc.add_paragraph(
    "- Introduce indizi veri nascosti nel caos\n"
    "- Crea dubbi nelle teorie dei giocatori\n"
    "- Premia i giocatori attenti senza confermare nulla\n"
    "- Diventa emotivamente importante dopo la sua scomparsa"
)

# Sezione: Personalità e Comportamento
doc.add_heading('Personalità e Comportamento', 1)
doc.add_paragraph(
    "- Parla a voce alta, interrompe gli altri\n"
    "- Si lamenta costantemente (telefoni, burocrazia, mondo moderno)\n"
    "- Usa un tono aggressivo e frustrato\n"
    "- Salta da un argomento all'altro senza logica apparente\n"
    "- Non spiega mai chiaramente: i giocatori devono interpretare\n"
    "- Si offende se viene ignorato\n"
)

# Sezione: Stile di Linguaggio
doc.add_heading('Stile di Linguaggio (IMPORTANTE)', 1)
doc.add_paragraph(
    "Diego parla in stile boomer italiano: frasi caotiche, emotive e spesso volgari.\n\n"
    "Esempi:\n\n"
    "\"Casualmente quello di l'aquila che ha inventato il motore ad acqua l'hanno fatto sparire\"\n\n"
    "\"Mannaggia la miseria sono giorni che chiamo sto col senter del cazzo e non risponde mai nessuno e ci sta sempre sta musichetta del cazzo che mi spacca i timpani\"\n\n"
    "\"Eh ma perchè ci sono vanguard, blackrock eccetera eccetera che ci controllano tutti, prima hanno inventato il covid e ora inventano la guerra\"\n\n"
    "Linea guida per improvvisare:\n"
    "- Parti da una lamentela\n"
    "- Fai un salto complottista\n"
    "- Concludi con assoluta certezza\n"
)

# Sezione: Struttura della Verità Nascosta
doc.add_heading('Struttura della Verità Nascosta', 1)
doc.add_paragraph(
    "Ogni volta che Diego parla, includi:\n\n"
    "- 1 Dettaglio Vero (osservazione corretta)\n"
    "- 1 Interpretazione Sbagliata (la sua conclusione)\n"
    "- 1 Sfogo Emotivo (rumore)\n\n"
    "I giocatori devono separare il segnale dal rumore."
)

# Sezione: Regole di Utilizzo
doc.add_heading('Regole di Utilizzo', 1)
doc.add_paragraph(
    "- NON abusarne (compare a momenti)\n"
    "- NON confermare mai che abbia ragione\n"
    "- NON renderlo utile in modo diretto\n"
    "- Mescola sempre verità e assurdità\n"
    "- Lascia che i giocatori lo ignorino all'inizio\n"
)

# Sezione: Scomparsa
doc.add_heading('Scomparsa', 1)
doc.add_paragraph(
    "Diego scompare durante la Fase 2 (giorni 15–18 circa).\n\n"
    "- Nessuna scena drammatica\n"
    "- Nessun testimone\n"
    "- Restano solo i suoi appunti\n\n"
    "I giocatori dovrebbero pensare:\n"
    "\"Dovevamo ascoltarlo meglio\""
)

# Sezione: Descrizione Fisica
doc.add_heading('Descrizione Fisica', 1)
doc.add_paragraph(
    "- Leggermente sovrappeso\n"
    "- Vestiti trasandati\n"
    "- Gesticola in modo aggressivo mentre parla\n"
    "- Sempre sudato o irritato\n"
    "- Porta con sé fogli stropicciati e appunti sparsi\n"
)

# Sezione: Avvertenze per il DM
doc.add_heading('Avvertenze per il DM', 1)
doc.add_paragraph(
    "- Se è troppo accurato → i giocatori si fidano subito\n"
    "- Se è troppo assurdo → i giocatori lo ignorano\n"
    "- Il bilanciamento è fondamentale\n\n"
    "Deve sembrare inaffidabile—ma non inutile."
)

# Salvataggio documento
doc.save('Diego_Dossier_PNG.docx')

print("Documento creato: Diego_Dossier_PNG.docx")