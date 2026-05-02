from docx import Document

doc = Document()

def titolo(t):
    doc.add_heading(t, level=1)

def sezione(t):
    doc.add_heading(t, level=2)

def incontro(titolo, testo):
    doc.add_heading(titolo, level=3)
    doc.add_paragraph(testo)

# TITOLO
titolo("Roma – Incontri Casuali (Giorni 1–3)")

# -----------------------
# PORTO
# -----------------------
sezione("Porto")

incontro("Carico Sbagliato",
"Un lavoratore insiste che una cassa non appartiene a questa nave. Il contenuto è sigillato e marcato con simboli ripetuti.")

incontro("Mare Immobile",
"Un marinaio vi ferma: giura che il mare non si muove da ore. Se osservato attentamente, è vero.")

incontro("Discussione tra Scaricatori",
"Due uomini litigano su un pagamento mancato. Uno accusa l’altro di lavorare per 'quelli sopra'.")

# -----------------------
# MAGAZZINI
# -----------------------
sezione("Magazzini")

incontro("Cassa Aperta",
"Una cassa rotta rivela merci perfettamente intatte… ma tutte marchiate con lo stesso simbolo.")

incontro("Guardie Nervose",
"Le guardie non lasciano avvicinare i PG. Non sembrano soldati, ma uomini pagati e spaventati.")

# -----------------------
# MERCATO
# -----------------------
sezione("Mercato")

incontro("Prezzi Instabili",
"Un mercante cambia prezzo tre volte durante una trattativa. Sembra sotto pressione.")

incontro("Cliente Aggressivo",
"Un cittadino accusa un venditore di avergli venduto cibo marcio. La folla osserva, ma nessuno interviene.")

# -----------------------
# BASSIFONDI
# -----------------------
sezione("Bassifondi")

incontro("Contrabbandiere del Mercato Nero (NPC)",
"Un uomo incappucciato offre oggetti illegali. Parla rapidamente e vuole concludere in fretta. "
"Se pressato, rivela che le forniture 'normali' non arrivano più e qualcuno controlla tutto.")

incontro("Inseguimento nei Vicoli",
"Un ragazzo ruba qualcosa e scappa. Se seguito, conduce a una rete di passaggi nascosti.")

# -----------------------
# TAVERNA
# -----------------------
sezione("Taverna")

incontro("Diego (NPC)",
"Diego si avvicina ai PG, agitato. Parla di simboli ripetuti su casse e monete. "
"Dice: 'Non sono per le merci… sono per le persone.' Poi ride nervosamente.")

incontro("Mercante Silenzioso",
"Un mercante beve da solo. Ha un sigillo identico su più documenti. Non vuole parlarne.")

# -----------------------
# STRADE COMMERCIALI
# -----------------------
sezione("Strade Commerciali")

incontro("Carovana Ferma",
"Una carovana è bloccata senza spiegazione. I conducenti dicono che aspettano 'autorizzazione'.")

incontro("Guardie di Controllo",
"Le guardie fermano casualmente i passanti. Controllano documenti e merci.")

# -----------------------
# MURA DELLA CITTÀ
# -----------------------
sezione("Mura della Città")

incontro("Osservatori Silenziosi",
"Le guardie osservano la città, non l’esterno. Sembrano più preoccupate per ciò che accade dentro.")

# -----------------------
# SCOGLIERE
# -----------------------
sezione("Scogliere")

incontro("Luci nel Mare",
"Di notte, strane luci si intravedono sotto la superficie dell’acqua.")

# -----------------------
# CAPPELLA ABBANDONATA
# -----------------------
sezione("Cappella Abbandonata")

incontro("Preghiera Interrotta",
"Un uomo prega da solo. Quando si accorge dei PG, smette e se ne va senza parlare.")

incontro("Odore Dolce",
"L’aria all’interno è stranamente dolciastra. Troppo dolce. Quasi nauseante.")

# SALVA
doc.save("incontri_giorni_1_3.docx")