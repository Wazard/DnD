from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH


def setup_doc(title_text):
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Aptos"
    style.font.size = Pt(10.5)
    title = doc.add_heading(title_text, 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return doc


# ============================================================
# DOCX 1 – CONSEGNA CONTESA AL MERCATO
# ============================================================

doc = setup_doc("Giorno 2 – Quest di Rumore: Consegna contesa al mercato")

doc.add_paragraph(
    "Funzione della quest: questa è una quest di rumore per il Giorno 2. Deve essere normale, cittadina, concreta. "
    "Roma è ancora in una fase apparentemente ordinaria: ci sono ritardi, fastidi e piccoli problemi di bottega, "
    "ma niente deve sembrare occulto, cultuale o apocalittico. Inserisci dettagli atmosferici e rumore casuale, senza indizi nascosti."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Consegna contesa al mercato – testimoni richiesti")
doc.add_paragraph(
    "Un venditore del mercato richiede persone neutrali per assistere a una disputa su una consegna di merce alimentare. "
    "Pagamento modesto a chiarimento concluso."
)
doc.add_paragraph("Postata da: Aulus Petronio, venditore di olive, formaggi salati e conserve.")
doc.add_paragraph("Pagamento: basso.")
doc.add_paragraph("Durata prevista: 1–2 ore.")
doc.add_paragraph("Tono: quotidiano, commerciale, leggermente irritante.")

doc.add_heading("Funzione della quest", 1)
doc.add_paragraph(
    "Questa quest serve solo a mostrare che il mercato è vivo, rumoroso e pieno di piccoli conflitti. Non deve rivelare nulla su Varro, "
    "sulla Gilda o sul culto. Deve sembrare una banale disputa commerciale: qualcuno ha consegnato meno merce, qualcuno dice di aver consegnato tutto, "
    "e nessuno vuole perdere denaro."
)

doc.add_heading("Fase 1 – Arrivo al banco", 1)
doc.add_paragraph(
    "Il banco di Aulus Petronio si trova nella parte centrale del mercato. Ci sono anfore, ceste di olive, formaggi coperti da teli "
    "e piccoli barili di conserve. Il venditore è agitato ma non disperato. Sta litigando con un carrettiere davanti a tre clienti infastiditi."
)

doc.add_paragraph("Descrizione atmosferica:")
doc.add_paragraph(
    "Il mercato del mattino è ancora pieno di odori sovrapposti: pane caldo, pesce del porto, olio, sudore, frutta matura e polvere sollevata dai sandali. "
    "Una donna contratta il prezzo di un mazzo di erbe come se stesse negoziando un trattato di pace. Due bambini corrono dietro a una palla di stracci "
    "e vengono rimproverati da almeno quattro adulti diversi."
)

doc.add_heading("NPC – Aulus Petronio", 2)
doc.add_paragraph("Venditore del ceto medio-basso. Preciso, lamentoso, non particolarmente simpatico.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Io so contare. Lui forse no.\"")
doc.add_paragraph("\"Ho pagato per dodici anfore. Qui ne vedo dieci. Se due sono diventate invisibili, allora voglio pagare con monete invisibili.\"")
doc.add_paragraph("\"Non mi serve un eroe. Mi serve qualcuno che sappia contare senza essere mio cugino o il suo.\"")

doc.add_heading("NPC – Carrettiere, Brento", 2)
doc.add_paragraph("Uomo pratico, stanco, con le mani screpolate e poca voglia di discutere.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Io ho caricato quello che mi hanno dato.\"")
doc.add_paragraph("\"Se mancavano due anfore prima, non è colpa mia.\"")
doc.add_paragraph("\"Ogni volta che qualcosa manca, la colpa è del tipo col carro. Comodo.\"")

doc.add_heading("Fase 2 – Controllare la consegna", 1)
doc.add_paragraph(
    "I player devono verificare se mancano davvero due anfore e, soprattutto, se il problema è nato al banco, lungo il tragitto o al punto di carico."
)

doc.add_heading("Prove possibili", 2)
doc.add_paragraph("Investigation CD 11: contano le anfore e confermano che sono dieci, non dodici.")
doc.add_paragraph("Perception CD 12: notano che sul carro ci sono segni circolari nella polvere dove potevano stare altre due anfore.")
doc.add_paragraph("Sense Motive CD 13 su Brento: il carrettiere è irritato, ma non sembra mentire.")
doc.add_paragraph("Sense Motive CD 13 su Aulus Petronio: il venditore è convinto di avere ragione, ma sta esagerando per ottenere uno sconto.")
doc.add_paragraph("Professione mercante / Knowledge Local CD 12: è comune che piccole consegne vengano contate male quando il mercato è affollato.")

doc.add_heading("Fase 3 – Piccolo testimone", 1)
doc.add_paragraph(
    "Una vecchia venditrice di noci ha visto parte della scena, ma non vuole essere coinvolta perché teme di perdere clienti."
)
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Io non ho visto niente. E se ho visto, ho visto poco. E se ho visto poco, non vale la pena dirlo.\"")

doc.add_paragraph("Diplomacy CD 12 o acquisto simbolico di noci:")
doc.add_paragraph(
    "\"Due anfore sono state spostate prima che il carro arrivasse qui. Non rubate. Spostate. Da un ragazzo della bottega di Petronio, credo.\""
)

doc.add_heading("Fase 4 – Risoluzione", 1)
doc.add_paragraph(
    "Le due anfore non sono state rubate: un apprendista di Petronio le ha spostate dietro un altro banco per fare spazio e poi se n’è dimenticato. "
    "La quest deve chiudersi in modo quasi ridicolo."
)

doc.add_paragraph("Se i player trovano le anfore:")
doc.add_paragraph("Aulus Petronio arrossisce, poi cerca di salvarsi la faccia.")
doc.add_paragraph("\"Bene. Quindi non erano perse. Erano... fuori posto. Che è diverso.\"")

doc.add_paragraph("Brento:")
doc.add_paragraph("\"Posso tornare a essere colpevole di altro o abbiamo finito?\"")

doc.add_heading("Esiti", 1)
doc.add_paragraph(
    "Successo: i player ricevono il pagamento basso e forse un piccolo sconto su olive o conserve.\n"
    "Fallimento: Petronio e Brento continuano a litigare, finché una guardia li separa e multa entrambi per disturbo.\n"
    "Soluzione violenta: pessima scelta. Il mercato li guarda male e la quest diventa una perdita di reputazione."
)

doc.add_heading("Rumore casuale senza significato", 1)
doc.add_paragraph(
    "- Una cipolla rotola sotto il banco e un bambino la calcia via.\n"
    "- Una gallina viene inseguita da un venditore arrabbiato.\n"
    "- Una donna accusa un uomo di averle tagliato la fila, ma stavano comprando da due banchi diversi.\n"
    "- Su un muro vicino c’è una macchia di vino secco che Diego, se fosse presente, chiamerebbe sicuramente un simbolo. Non lo è.\n"
    "- Una corda si spezza e fa cadere un telo sopra una cesta di mele."
)

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve essere normale. Non aggiungere indizi nascosti. Non collegarla a Varro. Non renderla più importante di quanto sia. "
    "Serve solo a far respirare il mercato e a dare ai player un problema semplice da risolvere."
)

doc.add_paragraph("Feeling finale:")
doc.add_paragraph("\"A volte una consegna mancante è solo una consegna messa nel posto sbagliato.\"")

doc.save("Day2_Rumore_Consegna_contesa_al_mercato.docx")


# ============================================================
# DOCX 2 – LA LANTERNA DEL VICOLO STORTO
# ============================================================

doc = setup_doc("Giorno 2 – Quest di Rumore: La lanterna del vicolo storto")

doc.add_paragraph(
    "Funzione della quest: questa è una quest di rumore per il Giorno 2. Deve essere semplice, urbana e normale. "
    "Serve a far usare abilità pratiche e a ricordare che Roma è una città abitata, non solo una macchina narrativa. "
    "Nessun indizio del culto, nessuna pista nascosta, nessuna connessione segreta."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Lanterna rotta nel vicolo – aiuto richiesto prima di sera")
doc.add_paragraph(
    "Una famiglia chiede aiuto per riparare o sostituire una lanterna pubblica caduta in un vicolo vicino al mercato. "
    "Il vicolo diventa buio e pericoloso dopo il tramonto. Piccola ricompensa disponibile."
)
doc.add_paragraph("Postata da: Daria, vedova di un facchino.")
doc.add_paragraph("Pagamento: basso.")
doc.add_paragraph("Durata prevista: 1 ora.")
doc.add_paragraph("Tono: semplice, urbano, domestico.")

doc.add_heading("Funzione della quest", 1)
doc.add_paragraph(
    "Questa quest serve a mostrare la città come luogo abitato, non solo come scenario politico. Una lanterna rotta è un problema piccolo, "
    "ma per chi vive in quel vicolo significa ladri, cadute, paura e bambini che non possono uscire. Non deve esserci nessun indizio occulto."
)

doc.add_heading("Fase 1 – Arrivo al vicolo", 1)
doc.add_paragraph(
    "Il vicolo si trova tra mercato e zona artigiana. È stretto, inclinato, con case addossate e panni stesi tra una finestra e l’altra. "
    "La lanterna pubblica è caduta da un gancio arrugginito e si è spaccata sul selciato."
)

doc.add_paragraph("Descrizione atmosferica:")
doc.add_paragraph(
    "Il vicolo odora di bucato umido, minestra povera e pietra bagnata. Una finestra si apre sopra di voi e qualcuno scuote una tovaglia senza guardare sotto. "
    "Da una casa arriva il rumore ritmico di un telaio; da un’altra, una discussione familiare interrotta appena vi avvicinate."
)

doc.add_heading("NPC – Daria", 2)
doc.add_paragraph("Donna pratica, stanca, non incline a supplicare. Ha due figli e poca pazienza per gli avventurieri teatrali.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Non vi chiedo di uccidere draghi. Vi chiedo di rimettere luce in un vicolo.\"")
doc.add_paragraph("\"Quando cala il buio, chi passa qui inciampa o viene seguito. A volte entrambe le cose.\"")
doc.add_paragraph("\"Il Comune dice che passeranno. Il Comune passa sempre domani.\"")

doc.add_heading("Fase 2 – Capire il problema", 1)
doc.add_paragraph(
    "La lanterna non è stata sabotata. Il gancio era vecchio, il vento l’ha fatta oscillare e qualcuno l’ha urtata con una pertica o un carico alto. "
    "È un problema banale, ed è proprio questo il punto."
)

doc.add_heading("Prove possibili", 2)
doc.add_paragraph("Perception CD 10: la lanterna è rotta, ma buona parte della struttura metallica è recuperabile.")
doc.add_paragraph("Craft / Professione fabbro / Knowledge Engineering CD 12: il gancio è arrugginito e va sostituito, non basta riappenderla.")
doc.add_paragraph("Disable Device CD 13: smontare ciò che resta senza tagliarsi o rompere il vetro rimasto.")
doc.add_paragraph("Sleight of Hand CD 12: recuperare con cura lo stoppino e la piccola ghiera interna ancora utilizzabile.")
doc.add_paragraph("Diplomacy CD 12: convincere un bottegaio vicino a prestare olio o una scala.")
doc.add_paragraph("Athletics CD 11: salire e fissare il nuovo gancio in sicurezza.")

doc.add_heading("Fase 3 – Piccola complicazione", 1)
doc.add_paragraph(
    "Mentre i player lavorano, un garzone passa con un carico di tavole e quasi urta di nuovo la lanterna o uno dei player."
)

doc.add_paragraph("Garzone:")
doc.add_paragraph("\"Oh! Non l’ho vista. Cioè, l’ho vista, ma troppo tardi.\"")

doc.add_paragraph("Possibili risposte:")
doc.add_paragraph(
    "Reflex / Acrobatics CD 12: evitare che cada olio o vetro.\n"
    "Intimidation CD 12: il garzone si spaventa e se ne va, ma Daria non apprezza troppo.\n"
    "Diplomacy CD 11: lo convincono ad aiutare tenendo la scala o portando un secchio."
)

doc.add_heading("Fase 4 – Riparazione o sostituzione", 1)
doc.add_paragraph(
    "I player possono riparare la lanterna con pezzi recuperati, comprare una lanterna economica o improvvisare una soluzione temporanea."
)

doc.add_paragraph(
    "Soluzione economica: riparano ciò che c’è. Richiede Craft/Disable Device CD 13.\n"
    "Soluzione pulita: comprano o fanno comprare una lanterna nuova. Costa poche monete d’argento.\n"
    "Soluzione improvvisata: fissano una lanterna privata o una candela protetta da vetro. Funziona per una notte, ma non risolve del tutto."
)

doc.add_heading("Fase 5 – Chiusura", 1)
doc.add_paragraph(
    "Se la lanterna torna a funzionare prima di sera, la gente del vicolo reagisce in modo piccolo ma reale: qualcuno lascia una scodella di zuppa, "
    "qualcuno ringrazia da una finestra, un bambino prova a fare ombre con le mani sul muro."
)

doc.add_paragraph("Daria:")
doc.add_paragraph("\"Ecco. Adesso almeno vediamo chi ci viene a rubare.\"")

doc.add_paragraph("Se i player fanno un buon lavoro senza pretendere troppo:")
doc.add_paragraph("\"Non è molto, ma è più di quanto abbia fatto chi dovrebbe occuparsene.\"")

doc.add_heading("Esiti", 1)
doc.add_paragraph(
    "Successo pieno: la lanterna funziona. I residenti ricordano i player con favore.\n"
    "Successo parziale: la luce dura solo una notte. Daria paga comunque poco, ma chiede di non vantarsene.\n"
    "Fallimento: il vicolo resta buio. Nessuna grande conseguenza, ma un borseggiatore potrebbe colpire lì nei giorni successivi.\n"
    "Soluzione generosa: se i player pagano una lanterna nuova, Daria resta sorpresa e diffidente prima di essere grata."
)

doc.add_heading("Rumore casuale senza significato", 1)
doc.add_paragraph(
    "- Un gatto nero osserva i player da una finestra e poi si addormenta.\n"
    "- Tre gocce cadono da un panno steso, una dopo l’altra. Non è un segnale.\n"
    "- Una bambina disegna una casa storta nel fango con un bastoncino.\n"
    "- Una vecchia litiga con un vaso di basilico perché non cresce bene.\n"
    "- Un topo attraversa il vicolo con un pezzo di stoffa in bocca. Non conduce da nessuna parte.\n"
    "- Il vento fa sbattere una persiana due volte."
)

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve essere davvero normale. È utile proprio perché non tutto nella campagna deve essere trama. "
    "Permette ai player di usare abilità pratiche, Rapidità di Mano, Disattivare Congegni, Diplomazia e Artigianato senza creare un mistero."
)

doc.add_paragraph(
    "Non trasformare la lanterna in simbolo. Non mettere cultisti. Non collegarla alla scarsità, se non in modo puramente urbano: il Comune è lento, "
    "i poveri aspettano, la gente si arrangia."
)

doc.add_paragraph("Feeling finale:")
doc.add_paragraph("\"Non tutte le quest cambiano la città. Alcune accendono solo una luce in un vicolo.\"")

doc.save("Day2_Rumore_Lanterna_del_vicolo_storto.docx")

print("Documenti creati:")
print("- Day2_Rumore_Consegna_contesa_al_mercato.docx")
print("- Day2_Rumore_Lanterna_del_vicolo_storto.docx")