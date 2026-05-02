from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 1 Quest – Ledger Lost Near Harbor", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è una quest di apertura investigativa, breve e sottile. Deve sembrare una semplice perdita di documenti "
    "da parte di un apprendista incompetente, ma in realtà introduce il primo segnale serio di registri falsati, carichi non corrispondenti "
    "e scarsità pianificata. I player non devono capire tutto. Devono uscire pensando: \"Publius ha perso un libro importante... "
    "ma forse non lo ha solo perso.\""
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Ledger lost near harbor – discreet help requested")
doc.add_paragraph(
    "Registro contabile smarrito nei pressi del porto. Si richiede recupero discreto. Ricompensa disponibile alla restituzione del libro, "
    "anche se danneggiato."
)
doc.add_paragraph("Postata da: Publius, apprendista mercantile.")
doc.add_paragraph("Pagamento: basso.")
doc.add_paragraph("Durata prevista: 1.5–2 ore.")
doc.add_paragraph("Tono: nervoso, contenuto, investigativo.")

doc.add_heading("Premessa reale per il DM", 1)
doc.add_paragraph(
    "Publius ha perso un libro dei conti molto compromettente. Il registro contiene numeri discrepanti rispetto ai carichi reali e riportava "
    "note sui carichi futuri, alcune delle quali alludevano a mancanze programmate e forniture già destinate prima ancora di arrivare. "
    "Publius non conosce l’intero piano: sa solo che il libro è pericoloso e che certe persone non perdonano errori. Potrebbe aver provato "
    "a rovinarlo con l’acqua per renderlo illeggibile, ma poi, preso dal panico, non è riuscito a recuperarlo. Ora spera che i player lo trovino "
    "prima di qualcun altro."
)

doc.add_heading("Fase 1 – Incontro con Publius", 1)
doc.add_heading("Scena iniziale", 2)
doc.add_paragraph(
    "Publius aspetta vicino al Veliero o poco fuori dall’area portuale. È giovane, pallido, vestito meglio di uno scaricatore ma peggio di "
    "un vero mercante. Ha mani sporche d’inchiostro e parla troppo in fretta."
)

doc.add_heading("Dialoghi", 2)
doc.add_paragraph("\"È solo un registro. Cioè... non solo. È importante. Ma non è pericoloso. Voglio dire, non per voi.\"")
doc.add_paragraph("\"L’ho perso vicino al porto. Credo. Forse vicino ai magazzini. Ieri c’era confusione, troppa gente, troppe casse...\"")
doc.add_paragraph("\"Se il mio superiore scopre che l’ho perso, sono finito.\"")
doc.add_paragraph("Se i player insistono su \"finito\":")
doc.add_paragraph("\"Licenziato, certo. Sì. Licenziato. Sarebbe già abbastanza.\"")

doc.add_heading("Prove su Publius", 2)
doc.add_paragraph(
    "Sense Motive / Intuizione CD 13: Publius sta minimizzando. Ha più paura delle conseguenze personali che del valore materiale del libro."
)
doc.add_paragraph(
    "Sense Motive / Intuizione CD 17: non sembra solo paura di essere licenziato. Ha paura che qualcuno interpreti la perdita come tradimento "
    "o incompetenza grave."
)

doc.add_heading("Cosa Publius sa dire", 2)
doc.add_paragraph(
    "- Il libro era con lui mentre passava tra porto, magazzini e zona del Veliero.\n"
    "- Si è accorto della perdita dopo essere tornato verso il banco dei registri.\n"
    "- Non vuole coinvolgere la Gilda ufficialmente.\n"
    "- Dice che il libro \"non serve a nessuno se non a lui\", cosa falsa."
)

doc.add_heading("Cosa non dice spontaneamente", 2)
doc.add_paragraph(
    "- Il libro contiene numeri che non corrispondono ai carichi reali.\n"
    "- Alcune note erano strane anche per lui.\n"
    "- Ha pensato di rovinarlo o disfarsene, ma ora vuole recuperarlo perché teme che resti abbastanza leggibile da incriminarlo."
)

doc.add_heading("Fase 2 – Trovare l’area grossolana", 1)
doc.add_paragraph(
    "Obiettivo: i player devono restringere l’area di ricerca. Non devono subito trovare il libro. Devono capire che Publius ha fatto un giro "
    "preciso e che il registro potrebbe essere caduto, nascosto o finito vicino all’acqua."
)

doc.add_heading("Percorso possibile di Publius", 2)
doc.add_paragraph("Banco registri → molo commerciale → zona scarico laterale → retro del Veliero → magazzino piccolo → bordo acqua")

doc.add_paragraph("Publius non ricorda bene l’ordine, perché era agitato.")

doc.add_heading("Indagini possibili", 2)

doc.add_heading("1. Ricostruire il percorso", 3)
doc.add_paragraph("Prova: Diplomacy/Persuasion con Publius oppure Sense Motive, CD 12.")
doc.add_paragraph(
    "Successo: Publius, con fatica, ricostruisce di essere passato prima dal molo commerciale, poi da una zona laterale vicino all’acqua. "
    "Continua però a correggersi, come se volesse evitare un punto specifico."
)
doc.add_paragraph(
    "Con CD 16: il punto che evita di nominare è la zona vicino al bordo del molo, dove l’acqua arriva sotto le travi."
)

doc.add_heading("2. Chiedere agli scaricatori", 3)
doc.add_paragraph("Prova: Diplomacy/Persuasion CD 13 oppure Intimidation CD 14.")
doc.add_paragraph(
    "Successo: \"Sì, l’ho visto. Correva come uno che aveva il fuoco sotto i piedi. Ha quasi inciampato vicino alle casse del pesce.\""
)
doc.add_paragraph("Informazione ottenuta: Publius era agitato già prima di \"perdere\" il libro.")

doc.add_heading("3. Chiedere al personale del Veliero", 3)
doc.add_paragraph("Prova: Diplomacy/Persuasion CD 12.")
doc.add_paragraph(
    "Successo: \"È passato dietro la taverna, sì. Guardava sempre sopra la spalla. Pensavo avesse debiti.\""
)
doc.add_paragraph("Informazione ottenuta: qualcuno potrebbe averlo seguito, o almeno lui pensava di essere seguito.")

doc.add_heading("4. Controllare il terreno", 3)
doc.add_paragraph("Prova: Survival CD 14 o Perception CD 15.")
doc.add_paragraph(
    "Successo: trovate piccole macchie d’inchiostro secco vicino al percorso verso il bordo del molo."
)
doc.add_paragraph(
    "Con CD 17: le macchie non formano una scia lunga. Sembra più che il libro sia stato maneggiato o aperto rapidamente, non semplicemente lasciato cadere."
)

doc.add_heading("Esito della fase", 2)
doc.add_paragraph(
    "I player dovrebbero arrivare a una zona grossolana: molo laterale vicino all’acqua, dietro il traffico principale del porto, "
    "non lontano dal retro del Veliero e dai magazzini minori."
)

doc.add_heading("Fase 3 – Indizi nell’area", 1)
doc.add_heading("Descrizione della zona", 2)
doc.add_paragraph(
    "Il rumore del porto arriva qui più basso, coperto dallo scricchiolio delle assi e dal movimento lento dell’acqua sotto il molo. "
    "Ci sono casse vuote, reti arrotolate, scarti di corda e macchie scure lasciate da pesce, sale e fango. È il tipo di posto dove qualcosa "
    "può cadere e restare invisibile per ore."
)

doc.add_heading("Indizi principali", 2)

doc.add_heading("1. Macchie d’inchiostro sul legno", 3)
doc.add_paragraph("Prova: Perception CD 12.")
doc.add_paragraph("Successo: notate piccole macchie d’inchiostro diluito tra le assi del molo.")
doc.add_paragraph("Investigation CD 14:")
doc.add_paragraph("L’inchiostro non è caduto da una penna. Sembra provenire da pagine bagnate o sfregate contro il legno.")
doc.add_paragraph("Interpretazione probabile: il libro è caduto nell’acqua o è stato bagnato.")
doc.add_paragraph("Verità nascosta: Publius potrebbe aver tentato di rovinarlo.")

doc.add_heading("2. Segni di trascinamento leggero", 3)
doc.add_paragraph("Prova: Perception CD 13 o Survival CD 14.")
doc.add_paragraph(
    "Successo: vicino a una trave, notate un segno umido sul legno, come se qualcosa di rettangolare fosse stato appoggiato e poi trascinato via di pochi palmi."
)
doc.add_paragraph("Interpretazione probabile: qualcuno ha raccolto il libro e lo ha spostato.")
doc.add_paragraph("Verità nascosta: il libro è stato recuperato dall’acqua o quasi recuperato, poi perso di nuovo tra le assi.")

doc.add_heading("3. Pagina strappata", 3)
doc.add_paragraph("Prova: Perception CD 15.")
doc.add_paragraph("Successo: tra due assi trovate un frammento di pagina quasi illeggibile, gonfio d’acqua e sporco di sale.")
doc.add_paragraph("Contenuto leggibile:")
doc.add_paragraph("\"...carico registrato: 18...\"")
doc.add_paragraph("\"...ricevuto: 12...\"")
doc.add_paragraph("\"...priorità assegnata...\"")
doc.add_paragraph("Non aggiungere altro.")
doc.add_paragraph("Investigation CD 16:")
doc.add_paragraph("Il frammento non sembra provenire da un registro qualunque: è carta contabile, divisa in colonne.")
doc.add_paragraph("Interpretazione probabile: ci sono discrepanze numeriche.")
doc.add_paragraph("Verità nascosta: il libro riportava carichi veri e carichi dichiarati.")

doc.add_heading("4. Residui di cera o corda rotta", 3)
doc.add_paragraph("Prova: Investigation CD 13.")
doc.add_paragraph("Successo: trovate un pezzo di corda sottile e residui di cera ammorbidita. Probabilmente il libro era chiuso o legato.")
doc.add_paragraph("Con CD 17: la corda sembra strappata con fretta, non consumata.")
doc.add_paragraph("Interpretazione probabile: qualcuno ha aperto il libro in fretta.")
doc.add_paragraph("Verità nascosta: Publius potrebbe averlo aperto per controllare se fosse ancora leggibile.")

doc.add_heading("5. Testimone marginale: ragazzo del porto", 3)
doc.add_paragraph("Un ragazzo che trasporta secchi d’acqua ha visto qualcosa, ma non capisce l’importanza.")
doc.add_paragraph("Prova: Diplomacy/Persuasion CD 13 oppure piccola moneta.")
doc.add_paragraph(
    "Dialogo: \"Il tizio con l’inchiostro sulle mani? Sì, l’ho visto. Stava inginocchiato lì, vicino alle assi. "
    "Sembrava che cercasse qualcosa. Poi ha sentito dei passi ed è scappato.\""
)
doc.add_paragraph("Se pressato:")
doc.add_paragraph("\"Non so chi arrivava. Io me ne sono andato. Non mi pagano per vedere cose.\"")
doc.add_paragraph("Interpretazione probabile: Publius ha cercato il libro dopo averlo perso.")
doc.add_paragraph("Verità nascosta: conferma sottile che il libro non è stato semplicemente smarrito.")

doc.add_heading("Fase 4 – Ritrovamento del libro", 1)
doc.add_heading("Posizione", 2)
doc.add_paragraph(
    "Il libro si trova incastrato sotto il bordo del molo, tra una trave e alcune reti vecchie. Non è immediatamente visibile. "
    "È stato spinto dall’acqua e bloccato lì."
)

doc.add_heading("Trovarlo", 2)
doc.add_paragraph("Prova: Perception CD 15.")
doc.add_paragraph(
    "Successo: tra le reti ammucchiate sotto il bordo del molo vedete un angolo scuro, gonfio d’acqua, che non sembra legno né stoffa."
)
doc.add_paragraph("Athletics CD 12 per recuperarlo senza cadere o bagnarsi completamente.")
doc.add_paragraph("Sleight of Hand / Rapidità di Mano CD 14 se vogliono recuperarlo discretamente senza attirare attenzione.")
doc.add_paragraph(
    "Disable Device CD 14 se vuoi trattare reti, cordame e trave come un ostacolo tecnico da liberare senza danneggiare ulteriormente il libro."
)

doc.add_heading("Descrizione del libro", 2)
doc.add_paragraph(
    "Il registro è pesante d’acqua. La copertina di cuoio è gonfia, deformata, con gli angoli molli e scuri. Quando lo sollevate, "
    "alcune gocce nerastre cadono tra le assi. L’inchiostro all’interno è quasi completamente sbavato: colonne, numeri e note si sono fusi "
    "in macchie grigie e bluastre. Alcune pagine sono incollate tra loro. Altre si sfaldano appena le toccate."
)

doc.add_heading("Dettaglio sottile importante", 2)
doc.add_paragraph(
    "La cosa strana è che il libro non sembra soltanto caduto in acqua. Alcune pagine sono più rovinate di altre, come se fossero state immerse "
    "o sfregate intenzionalmente. La copertina, però, è meno danneggiata di quanto dovrebbe essere se fosse rimasto sommerso a lungo."
)
doc.add_paragraph("Investigation CD 16:")
doc.add_paragraph("Il danno non è uniforme. Sembra che qualcuno abbia cercato di rovinare soprattutto l’interno del libro.")
doc.add_paragraph("Sense Motive / Intuizione su Publius più tardi CD 15:")
doc.add_paragraph("Quando vede il libro, Publius sembra sollevato... ma non sorpreso che sia bagnato.")

doc.add_heading("Cosa resta leggibile", 2)
doc.add_paragraph("Il libro è quasi distrutto. Non dare prove troppo forti.")

doc.add_heading("Senza prova", 3)
doc.add_paragraph("Si capisce solo che era un registro contabile legato ai carichi del porto.")

doc.add_heading("Investigation CD 13", 3)
doc.add_paragraph("Alcuni numeri restano leggibili: colonne di carico dichiarato e carico ricevuto non coincidono sempre.")

doc.add_heading("Investigation CD 16", 3)
doc.add_paragraph(
    "Le discrepanze non sembrano errori casuali. Alcune righe mostrano differenze ripetute, sempre nella stessa direzione: "
    "meno merce ricevuta rispetto a quella dichiarata o prevista."
)

doc.add_heading("Investigation CD 18", 3)
doc.add_paragraph(
    "Una nota quasi distrutta contiene parole isolate: \"prossimi arrivi\", \"riduzione\", \"assegnare prima\". "
    "Non abbastanza per provare qualcosa, ma abbastanza per capire che il registro conteneva previsioni o istruzioni sui carichi futuri."
)

doc.add_heading("Linguistics / Professione scriba / Knowledge locale CD 17", 3)
doc.add_paragraph(
    "Alcune abbreviazioni sono tipiche dei registri mercantili interni, non dei documenti pubblici. Questo libro probabilmente non era pensato "
    "per essere visto da chiunque."
)

doc.add_heading("Cosa NON deve essere leggibile", 2)
doc.add_paragraph(
    "- \"Scarsità programmata\" in modo chiaro.\n"
    "- Nomi di Varro, Aulus, Cassian.\n"
    "- Ordini diretti.\n"
    "- Destinazioni complete.\n"
    "- Prove definitive."
)

doc.add_heading("Fase 5 – Possibile fallimento nel ritrovamento", 1)
doc.add_paragraph(
    "Se i player non trovano il libro, non bloccare la quest. Il fallimento deve avere peso narrativo, non fermare la campagna. "
    "Publius paga solo una parte o non paga, ma soprattutto appare visibilmente scosso. Questo deve far capire che il libro era più importante "
    "di quanto dicesse."
)

doc.add_heading("Se i player tornano senza libro", 2)
doc.add_paragraph("Publius li aspetta nello stesso punto, ma non riesce a restare fermo. Ha le mani sporche d’inchiostro e si morde il labbro.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Non l’avete trovato?\"")
doc.add_paragraph("\"No... no, va bene. Cioè, non va bene. Ma forse qualcuno l’ha preso. Forse è meglio così. No, non è meglio.\"")
doc.add_paragraph("\"Avete guardato vicino all’acqua? Tra le assi? Dietro il molo?\"")
doc.add_paragraph("\"Non importa. Lasciate stare. Se qualcuno vi chiede, non avete mai parlato con me.\"")

doc.add_heading("Prove su Publius dopo il fallimento", 2)
doc.add_paragraph("Sense Motive / Intuizione CD 12:")
doc.add_paragraph("Publius è molto più spaventato dalla mancata restituzione di quanto sarebbe normale per un semplice registro perso.")
doc.add_paragraph("Sense Motive / Intuizione CD 16:")
doc.add_paragraph("Sembra combattere tra due paure: che il libro venga ritrovato da altri e che il libro non sia abbastanza distrutto.")
doc.add_paragraph("Diplomacy CD 15:")
doc.add_paragraph(
    "Publius ammette solo: \"C’erano numeri sbagliati. Non miei. Io li copiavo e basta. Se il libro finisce nelle mani sbagliate, diranno che sono stato io.\""
)
doc.add_paragraph("Intimidation CD 17:")
doc.add_paragraph(
    "Publius cede leggermente: \"Non doveva essere leggibile. Non tutto. Io... io volevo solo guadagnare tempo.\" "
    "Poi si chiude e si rifiuta di continuare."
)

doc.add_heading("Conseguenze del fallimento", 2)
doc.add_paragraph(
    "- Publius non paga o paga solo una piccola parte.\n"
    "- Publius evita i player per almeno 1–2 giorni.\n"
    "- Se il libro viene trovato da qualcun altro, i registri vengono corretti più rapidamente.\n"
    "- In quest future, i player potrebbero trovare meno prove nei registri perché qualcuno ha ripulito la traccia.\n"
    "- Publius può tornare più avanti come contatto spaventato, ma solo se i player non lo minacciano troppo."
)

doc.add_heading("Fallimento parziale", 2)
doc.add_paragraph(
    "Se i player non trovano il libro ma trovano almeno 2 indizi nell’area, Publius resta scosso ma capisce che hanno cercato davvero. "
    "Può pagare metà ricompensa e dire:"
)
doc.add_paragraph("\"Avete trovato qualcosa, almeno. Forse basta. Forse posso dire che è caduto in acqua. Forse... forse basta.\"")
doc.add_paragraph(
    "Questo mantiene Publius come possibile contatto futuro e dà ai player la sensazione di aver comunque visto qualcosa di strano."
)

doc.add_heading("Fase 6 – Restituzione a Publius", 1)
doc.add_heading("Reazione", 2)
doc.add_paragraph("Publius prova sollievo, ma lo nasconde male. Appena vede lo stato del libro, si irrigidisce.")
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"L’avete trovato... bene. Bene. Anche se è rovinato. Va bene. Meglio rovinato che perso.\"")
doc.add_paragraph("Se i player chiedono perché meglio rovinato:")
doc.add_paragraph("\"Perché almeno posso dimostrare che non l’ho rubato.\"")
doc.add_paragraph("Sense Motive / Intuizione CD 14: risposta preparata male.")
doc.add_paragraph("Sense Motive / Intuizione CD 17: Publius è sinceramente sollevato che il contenuto sia poco leggibile.")

doc.add_heading("Se i player accusano Publius di averlo bagnato", 2)
doc.add_paragraph("Publius non confessa subito.")
doc.add_paragraph("\"Assurdo. Perché dovrei rovinare il registro che sto cercando?\"")
doc.add_paragraph("Se pressato bene con prove: Intimidation o Diplomacy CD 17.")
doc.add_paragraph(
    "Successo: \"Io non so cosa ci fosse dentro. Non tutto. Ma certe righe... certe righe non dovevano stare lì. "
    "Se il mio superiore pensava che l’avessi letto, ero morto.\""
)
doc.add_paragraph("Non dice altro senza protezione o fiducia futura.")

doc.add_heading("Se i player tengono o copiano parti del libro", 2)
doc.add_paragraph("Publius si spaventa molto.")
doc.add_paragraph("\"No. No, no. Non potete tenerlo. Se manca anche una pagina, è peggio.\"")
doc.add_paragraph("Se copiano di nascosto: Sleight of Hand CD 15 oppure Linguistics / Professione scriba CD 14 per copiare rapidamente frammenti utili.")
doc.add_paragraph("Ricompensa futura: possono riconoscere discrepanze simili in quest successive.")

doc.add_heading("Se restituiscono senza controllare", 2)
doc.add_paragraph("Ottengono pagamento, ma perdono un primo indizio sul sistema. Va bene. Non punire apertamente.")

doc.add_heading("Esiti", 1)

doc.add_heading("Restituzione semplice", 2)
doc.add_paragraph("Publius paga e sparisce rapidamente. Il mondo continua.")

doc.add_heading("Restituzione con sospetto", 2)
doc.add_paragraph("Publius diventa un possibile contatto fragile. Potrebbe tornare più avanti se i player lo trattano con cautela.")

doc.add_heading("Confronto duro", 2)
doc.add_paragraph("Publius si chiude, nega tutto e potrebbe segnalare i player per paura. Non perché sia malvagio, ma perché vuole sopravvivere.")

doc.add_heading("Libro copiato o analizzato", 2)
doc.add_paragraph(
    "I player ottengono un vantaggio investigativo futuro: quando vedranno altri registri, possono riconoscere che le discrepanze seguono lo stesso schema."
)

doc.add_heading("Libro non ritrovato", 2)
doc.add_paragraph(
    "Publius appare visibilmente scosso e la quest resta irrisolta. Questo non deve sembrare un vicolo cieco: deve sembrare un’occasione mancata. "
    "Il mondo reagisce in modo leggero, con registri più controllati nei giorni successivi."
)

doc.add_heading("Clues Summary", 1)

table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"
hdr = table.rows[0].cells
hdr[0].text = "Indizio"
hdr[1].text = "CD"
hdr[2].text = "Cosa sembra"
hdr[3].text = "Cosa implica davvero"

rows = [
    ("Publius troppo nervoso", "13–17", "Paura del capo", "Paura di conseguenze peggiori"),
    ("Percorso verso l’acqua", "12–16", "Confusione", "Punto evitato da Publius"),
    ("Macchie d’inchiostro diluito", "12–14", "Libro bagnato", "Libro forse rovinato volontariamente"),
    ("Pagina strappata", "15–16", "Registro danneggiato", "Discrepanze nei carichi"),
    ("Testimone ragazzo", "13", "Publius cercava qualcosa", "Publius sapeva dove cercare"),
    ("Libro danneggiato in modo non uniforme", "16", "Caduta in acqua", "Tentativo di distruzione"),
    ("Note quasi illeggibili sui carichi futuri", "18", "Appunti rovinati", "Scarsità / assegnazioni programmate"),
    ("Publius scosso se il libro non viene trovato", "12–16", "Paura di essere licenziato", "Paura che il libro sia in mano ad altri"),
]

for indizio, cd, sembra, implica in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = implica

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve restare sottile. Publius non è un grande cospiratore. È un apprendista spaventato che ha visto abbastanza da capire "
    "che certi registri sono pericolosi, ma non abbastanza da spiegare il piano. Non farlo diventare una fonte di exposition."
)
doc.add_paragraph(
    "Il libro deve essere frustrante: abbastanza leggibile da far nascere dubbi, troppo rovinato per risolvere qualcosa. Questo è corretto per il Giorno 1."
)
doc.add_paragraph(
    "Non rendere Publius chiaramente colpevole. Deve restare ambiguo: forse ha provato a distruggerlo, forse lo ha solo recuperato male, "
    "forse ha panico e basta. La risposta vera può anche non importare subito."
)
doc.add_paragraph(
    "Se i player falliscono nel ritrovamento, non trasformare la scena in un fallimento vuoto. Publius deve reagire in modo sproporzionato: "
    "questo è l’indizio. Il contenuto del libro può sparire, ma il comportamento di Publius resta."
)
doc.add_paragraph("Feeling finale se trovano il libro:")
doc.add_paragraph("\"Era solo un registro perso. Però qualcuno aveva buoni motivi per non volerlo leggibile.\"")
doc.add_paragraph("Feeling finale se non lo trovano:")
doc.add_paragraph("\"Non abbiamo trovato il libro. Ma Publius aveva troppa paura perché fosse solo un registro.\"")

doc.save("Day1_Lost_Ledger_Reworked.docx")
print("Documento creato: Day1_Lost_Ledger_Reworked.docx")