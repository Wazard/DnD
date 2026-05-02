from docx import Document

doc = Document()

def titolo(t):
    doc.add_heading(t, level=1)

def sezione(t):
    doc.add_heading(t, level=2)

def testo(t):
    doc.add_paragraph(t)

# TITOLO
titolo("Varro – Il Mercante che Vuole Governare Roma")

# INTRODUZIONE
sezione("Introduzione")

testo(
"Varro è il tipo di uomo che raramente alza la voce. Non ne ha bisogno. "
"La sua presenza riempie una stanza senza sforzo, fatta di sicurezza, misura e controllo. "
"Chi lo incontra per la prima volta difficilmente vede in lui un nemico. "
"Al contrario, appare come ciò di cui Roma ha bisogno: qualcuno che sa cosa sta facendo.\n\n"

"La sua ricchezza è antica, ma non ereditata passivamente. Varro ha costruito, ampliato, "
"raffinato ogni legame commerciale che gli è capitato tra le mani. Conosce le rotte, i tempi, "
"le persone. Sa quanto vale ogni cosa e, soprattutto, quanto vale ogni persona."
)

# AMBIZIONE
sezione("Ambizione")

testo(
"Roma, ai suoi occhi, è una città che si sta lentamente consumando. "
"Le istituzioni esitano, le decisioni arrivano troppo tardi, e chi governa sembra più "
"preoccupato di mantenere l’equilibrio che di risolvere i problemi.\n\n"

"Varro non sopporta l’inerzia. Dove altri vedono complessità, lui vede inefficienza. "
"E dove c’è inefficienza, c’è spazio per intervenire.\n\n"

"Non desidera distruggere Roma. Vuole rifarla. Ma per farlo, deve prima dimostrare "
"che ciò che esiste ora non funziona."
)

# IL PIANO
sezione("Il Piano")

testo(
"Il cambiamento che Varro ha in mente non può avvenire apertamente. "
"Non all’inizio.\n\n"

"Ha iniziato in modo quasi impercettibile, stringendo accordi con altri mercanti. "
"Offerte vantaggiose, protezione dalle perdite, accesso a rotte più sicure. "
"Molti hanno accettato senza rendersi conto di entrare in qualcosa di più grande.\n\n"

"Col tempo, queste connessioni sono diventate una rete. "
"E quella rete ha iniziato a muoversi all’unisono.\n\n"

"Le consegne hanno iniziato a rallentare. Alcune merci hanno smesso di arrivare. "
"Altre comparivano solo in luoghi specifici, a prezzi sempre più alti. "
"Nessun gesto era abbastanza grande da attirare attenzione da solo. "
"Insieme, però, hanno cambiato il respiro della città."
)

# LA CARESTIA
sezione("La Carestia")

testo(
"La fame che cresce tra le strade di Roma non è un evento improvviso. "
"È una pressione costante, che si accumula giorno dopo giorno.\n\n"

"Le persone iniziano a notare che il cibo costa di più. Poi che è più difficile trovarlo. "
"Poi che qualcuno, da qualche parte, sembra non avere mai problemi di approvvigionamento.\n\n"

"Varro osserva tutto questo senza fretta. Sa che la frustrazione ha bisogno di tempo per maturare. "
"Quando finalmente emerge, non è più semplice disagio. È rabbia."
)

# LA RIBELLIONE
sezione("La Ribellione")

testo(
"Il malcontento trova sempre una voce. "
"E quando accade, Varro non la soffoca. La lascia crescere.\n\n"

"Non guida la ribellione, almeno non apertamente. Non ne ha bisogno. "
"Gli basta creare le condizioni perché altri lo facciano.\n\n"

"Ogni protesta, ogni scontro, ogni segno di instabilità rafforza il suo messaggio: "
"la città non è più in grado di governarsi da sola.\n\n"

"E quando abbastanza persone inizieranno a crederlo, qualcuno dovrà offrire una soluzione."
)

# IMMAGINE PUBBLICA
sezione("Immagine Pubblica")

testo(
"Varro si presenta come un uomo pragmatico. Non promette miracoli, ma ordine. "
"Parla di riforme, di stabilità, di una distribuzione più efficiente delle risorse.\n\n"

"Non nega i problemi di Roma. Li espone con chiarezza, spesso meglio di chi governa. "
"Questo lo rende difficile da ignorare.\n\n"

"Per molti cittadini, rappresenta una possibilità concreta. "
"Non necessariamente una speranza… ma almeno una direzione."
)

# DEBOLEZZE
sezione("Punti di Fragilità")

testo(
"Il sistema che Varro ha costruito è solido, ma non invisibile.\n\n"

"Esiste grazie a persone, accordi, fiducia e paura. "
"Se una di queste componenti viene meno, il meccanismo inizia a scricchiolare.\n\n"

"Alcuni mercanti partecipano per convenienza, non per lealtà. "
"Altri iniziano a sospettare che il prezzo da pagare sia più alto del previsto.\n\n"

"Se qualcuno riuscisse a collegare i punti, a vedere il disegno completo, "
"l’immagine di Varro potrebbe incrinarsi."
)

# CONCLUSIONE
sezione("Conclusione")

testo(
"Varro non appare come una minaccia imminente. "
"È qualcosa di più sottile.\n\n"

"È la sensazione che le cose stiano cambiando, lentamente ma inesorabilmente. "
"È il dubbio che qualcuno stia tirando i fili senza mostrarsi.\n\n"

"E quando finalmente diventerà evidente, potrebbe essere troppo tardi per fermarlo senza conseguenze."
)

# SALVA
doc.save("varro_background_narrativo.docx")