from docx import Document

doc = Document()

def titolo(t):
    doc.add_heading(t, level=1)

def sezione(t):
    doc.add_heading(t, level=2)

def testo(t):
    doc.add_paragraph(t)

# TITOLO
titolo("Roma – Introduzione e Luoghi (Giorni 1–3)")

# INTRODUZIONE
sezione("Introduzione: Arrivo a Roma")

testo(
"La strada che conduce a Roma è lunga, polverosa, e sorprendentemente affollata. "
"Carri carichi di merci, contadini stanchi, soldati silenziosi e mercanti nervosi "
"si muovono nella stessa direzione: verso le mura della città.\n\n"

"Quando finalmente le vedete, le mura di Roma non sono semplicemente imponenti: "
"sono opprimenti. Alte, spesse, consumate dal tempo, sembrano più una prigione "
"che una protezione. Le porte sono aperte, ma il flusso è controllato. Guardie osservano, "
"annotano, giudicano.\n\n"

"Appena entrati, l’odore vi colpisce. Spezie, sudore, pesce, fumo. È una città viva, "
"ma qualcosa è… fuori posto. Non è immediatamente chiaro cosa, ma lo percepite.\n\n"

"Le persone parlano a bassa voce. I mercanti trattano con più aggressività del necessario. "
"Qualcuno vi osserva più a lungo del normale. Non è ostilità. È… diffidenza.\n\n"

"Roma non è in guerra.\n"
"Ma qualcosa si sta preparando."
)

# TAVERNA
sezione("La Taverna (Hub)")

testo(
"La taverna si trova vicino al porto, leggermente nascosta tra magazzini e vicoli stretti. "
"Dall’esterno sembra modesta, quasi trascurata, ma all’interno è sorprendentemente accogliente.\n\n"

"L’odore di pane caldo e vino economico riempie l’aria. Il legno è consumato, i tavoli segnati "
"da anni di uso, ma tutto è pulito. Troppo pulito per la zona.\n\n"

"Sul muro principale c’è una bacheca. Fogli sovrapposti, alcuni strappati, altri scritti in fretta. "
"Richieste, lavori, avvisi. Alcuni ufficiali, altri chiaramente… meno legali.\n\n"

"È qui che inizierete a capire Roma."
)

# PORTO
sezione("Porto e Darsena")

testo(
"Il porto è il cuore pulsante della città. Navi arrivano e partono continuamente, "
"ma c’è una tensione sottile nell’aria.\n\n"

"I lavoratori parlano poco. Alcuni carichi vengono spostati rapidamente, quasi di nascosto. "
"Altri rimangono fermi troppo a lungo.\n\n"

"Il mare… è stranamente calmo. Anche quando dovrebbe esserci vento.\n\n"

"Se ci si ferma ad ascoltare, si può giurare di sentire qualcosa sotto il suono delle onde."
)

# MAGAZZINI
sezione("Magazzini")

testo(
"I magazzini sono disposti in file ordinate, ma l’organizzazione è solo apparente. "
"Alcuni sono pieni, altri inspiegabilmente vuoti.\n\n"

"Simboli ripetuti compaiono su casse diverse, apparentemente senza logica. "
"Nessuno sembra farci caso.\n\n"

"Le guardie qui non sono soldati. Sono uomini pagati. E si vede."
)

# MERCATO
sezione("Mercato Centrale")

testo(
"Il mercato è affollato, rumoroso, caotico. Ma sotto la superficie si percepisce nervosismo.\n\n"

"I prezzi cambiano di ora in ora. Alcuni banchi chiudono improvvisamente. "
"Altri vendono merci di qualità discutibile.\n\n"

"I mercanti sorridono troppo. O non sorridono affatto."
)

# BASSIFONDI
sezione("Bassifondi")

testo(
"I bassifondi sono un labirinto di vicoli stretti, costruzioni improvvisate e ombre.\n\n"

"Qui la legge è… flessibile. Le persone non fanno domande. E non rispondono facilmente.\n\n"

"È anche qui che si trovano le cose che non dovrebbero esistere."
)

# COLLINA DEL GOVERNO
sezione("Collina del Governo")

testo(
"La parte alta della città è più pulita, più ordinata, più controllata.\n\n"

"Edifici in pietra, guardie ben equipaggiate, strade sorvegliate.\n\n"

"Qui le decisioni vengono prese.\n"
"E le conseguenze si vedono altrove."
)

# MURA
sezione("Mura della Città")

testo(
"Le mura non sono solo difesa. Sono controllo.\n\n"

"Le guardie osservano più la città che l’esterno.\n\n"

"Qualcuno teme più ciò che è dentro che ciò che è fuori."
)

# STRADE COMMERCIALI
sezione("Strade Commerciali")

testo(
"Le strade che portano fuori città sono trafficate, ma il movimento è irregolare.\n\n"

"Alcuni convogli partono con urgenza. Altri non partono affatto.\n\n"

"Le merci non seguono più il percorso naturale."
)

# SCOGLIERE
sezione("Scogliere Costiere")

testo(
"Le scogliere si affacciano su un mare stranamente silenzioso.\n\n"

"Il vento qui è più freddo. Il suono delle onde… diverso.\n\n"

"Di notte, qualcuno giura di vedere luci lontane. Sotto la superficie."
)

# GROTTE MARINE
sezione("Grotte Marine")

testo(
"Le grotte sono accessibili solo con la bassa marea.\n\n"

"L’interno è umido, scivoloso, e più profondo di quanto dovrebbe essere.\n\n"

"Il suono dell’acqua non è naturale.\n"
"Sembra… ritmico."
)

# CAPPELLA ABBANDONATA
sezione("Cappella Abbandonata")

testo(
"La cappella si trova fuori città, isolata.\n\n"

"La struttura è in rovina, ma non completamente distrutta. "
"Le porte sono chiuse… ma non bloccate.\n\n"

"All’interno, l’aria è pesante. L’odore è… dolciastro.\n\n"

"Le panche sono disposte correttamente. Troppo correttamente.\n\n"

"L’altare è macchiato.\n\n"

"Se si rimane abbastanza a lungo, si ha la sensazione di non essere soli.\n\n"

"Ma non c’è nessuno."
)

# SALVA
doc.save("introduzione_roma.docx")