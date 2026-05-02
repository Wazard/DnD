from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 2 Quest – Furto alla forgia: che Torag ci benedica", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è una quest secondaria del Giorno 2. Serve a mostrare che le mancanze non riguardano solo carichi e magazzini, "
    "ma anche la capacità produttiva della città. A prima vista deve sembrare un furto rozzo con possibile movente razzista contro un nano. "
    "Con indagini migliori, i player devono intuire che il vero obiettivo erano gli attrezzi, non le armi."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Furto alla forgia – che Torag ci benedica")
doc.add_paragraph(
    "Rubate armi e attrezzi dalla forgia vicino al mercato. Il proprietario offre ricompensa a chi recupera la merce o porta notizie certe. "
    "Che Torag dia pazienza agli onesti e martelli ai colpevoli."
)
doc.add_paragraph("Postata da: Borin Martelferro, fabbro nano.")
doc.add_paragraph("Pagamento: basso in monete, migliore in sconti futuri.")
doc.add_paragraph("Durata prevista: 2 ore.")
doc.add_paragraph("Tono: furto cittadino, tensione razziale, indizio economico sottile.")

doc.add_heading("Fase 1 – Arrivo alla forgia", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "La forgia si trova tra mercato e zona artigiana. È bassa, robusta, costruita con pietra scura e travi spesse. "
    "Dentro c’è odore di carbone, metallo caldo e birra lasciata troppo vicino al fuoco. La porta è stata forzata male. "
    "Alcune rastrelliere sono rovesciate. Armi semplici sono sparite: coltelli, punte di lancia, ferri rinforzati, qualche lama corta."
)
doc.add_paragraph(
    "Borin è furioso, ma non isterico. Sta già rimettendo in ordine, imprecando in nanico e italiano."
)

doc.add_heading("NPC – Borin Martelferro", 2)
doc.add_paragraph("Nano fabbro, devoto a Torag. Orgoglioso, concreto, permaloso se trattato con pietà.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Se volevano rubare bene, rubavano meglio. Se volevano insultarmi, almeno hanno fatto centro.\"")
doc.add_paragraph("\"Armi prese a caso, rastrelliere buttate giù, ferri sparsi ovunque. Sembra un branco di ubriachi con una chiave storta.\"")
doc.add_paragraph("\"Ma gli attrezzi... quelli non li tocchi per caso.\"")
doc.add_paragraph("Se un player chiede perché gli attrezzi siano importanti:")
doc.add_paragraph("\"Perché una lama la rivendi. Un martello su misura no. Quello lo usi per lavorare. O per impedire a me di farlo.\"")

doc.add_heading("Prima impressione", 2)
doc.add_paragraph(
    "Deve sembrare:\n"
    "- furto maldestro;\n"
    "- possibile odio contro nani;\n"
    "- danno più simbolico che professionale."
)

doc.add_heading("Fase 2 – Indagine nella forgia", 1)
doc.add_paragraph("Gli indizi semplici devono essere abbastanza convincenti da orientare male i player verso il furto razziale.")

doc.add_heading("Indizi semplici: pista razziale", 2)

doc.add_heading("1. Scritta offensiva sul muro", 3)
doc.add_paragraph("Perception CD 10:")
doc.add_paragraph("Su una parete annerita dal fumo c’è una scritta tracciata con carbone: “TORNATE SOTTO TERRA”.")
doc.add_paragraph("Knowledge Local CD 12:")
doc.add_paragraph("È un insulto abbastanza comune verso nani e minatori. Non è elegante, ma è riconoscibile.")
doc.add_paragraph("Interpretazione probabile: furto razzista.")
doc.add_paragraph("Verità: messa in scena.")

doc.add_heading("2. Rastrelliera di armi svuotata a caso", 3)
doc.add_paragraph("Investigation CD 11:")
doc.add_paragraph("Le armi rubate non seguono un criterio chiaro. Alcune valgono poco, altre di più. Sembra una scelta frettolosa.")
doc.add_paragraph("Interpretazione probabile: ladri inesperti o vandali.")
doc.add_paragraph("Verità: rumore per coprire il vero obiettivo.")

doc.add_heading("3. Impronte pesanti e confuse", 3)
doc.add_paragraph("Survival CD 12:")
doc.add_paragraph("Trovate impronte di stivali fangosi, alcune volutamente marcate. Sembrano lasciate da più persone, ma sono confuse.")
doc.add_paragraph("Con CD 16:")
doc.add_paragraph("Alcune impronte sembrano ripassate, come se qualcuno avesse voluto renderle più visibili.")
doc.add_paragraph("Interpretazione probabile: gruppo di ladri rozzi.")
doc.add_paragraph("Verità: pista costruita.")

doc.add_heading("4. Oggetti nani rovinati", 3)
doc.add_paragraph("Perception CD 12:")
doc.add_paragraph("Una piccola statuetta di Torag è stata buttata a terra, ma non spezzata. Un grembiule nanico è stato calpestato.")
doc.add_paragraph("Sense Motive / Intuizione CD 14:")
doc.add_paragraph("Il gesto sembra più teatrale che rabbioso. Troppo pulito, troppo leggibile.")

doc.add_heading("Indizi più alti: vero obiettivo", 2)

doc.add_heading("5. Attrezzi mancanti", 3)
doc.add_paragraph("Investigation CD 14:")
doc.add_paragraph("Oltre alle armi, mancano diversi attrezzi da fabbro: due martelli, una pinza lunga, un calibro, punzoni e una piccola incudine portatile.")
doc.add_paragraph("Se chiedono a Borin:")
doc.add_paragraph("\"Normali? Normali per me. Un umano con quei martelli si spacca il polso dopo mezz’ora.\"")
doc.add_paragraph("Interpretazione corretta: rubare questi attrezzi è poco sensato se il movente è profitto.")

doc.add_heading("6. Attrezzi su misura", 3)
doc.add_paragraph("Craft / Professione fabbro / Knowledge Engineering CD 15:")
doc.add_paragraph(
    "Gli attrezzi non sono standard. Sono bilanciati per mani più piccole e forza diversa. "
    "Un fabbro umano potrebbe usarli, ma male. Rivenderli sarebbe difficile."
)
doc.add_paragraph("Conclusione: non sono stati rubati per valore immediato.")

doc.add_heading("7. Disordine selettivo", 3)
doc.add_paragraph("Investigation CD 16:")
doc.add_paragraph(
    "La ferramenta è disordinata ovunque: chiodi sparsi, ferri rovesciati, rastrelliere aperte. "
    "Ma il punto dove erano tenuti gli attrezzi più importanti è stranamente pulito. Niente ricerca, niente caos. "
    "Chi li ha presi sapeva già dove guardare."
)
doc.add_paragraph("Conclusione corretta: il furto razzista è probabilmente una messinscena. Il vero obiettivo erano gli attrezzi.")

doc.add_heading("8. Serratura forzata male, ma accesso preciso", 3)
doc.add_paragraph("Disable Device CD 14 o Investigation CD 15:")
doc.add_paragraph("La porta è stata forzata in modo rozzo, quasi eccessivo. Però il piccolo armadio degli attrezzi è stato aperto senza quasi danneggiarlo.")
doc.add_paragraph("Con CD 18:")
doc.add_paragraph("Chi ha aperto l’armadio sapeva come farlo o aveva già visto la serratura.")

doc.add_heading("Fase 3 – Testimoni e piste", 1)

doc.add_heading("Testimone 1 – Apprendista umano", 2)
doc.add_paragraph("Giovane apprendista di Borin, imbarazzato. Teme di essere accusato.")
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Io ho chiuso ieri sera. Giuro. Il maestro controlla sempre due volte.\"")
doc.add_paragraph("Sense Motive CD 12: dice la verità.")
doc.add_paragraph("Persuasion CD 13: rivela di aver visto due uomini aggirarsi nei giorni precedenti.")
doc.add_paragraph("\"Non sembravano clienti. Guardavano più il retro che la merce.\"")

doc.add_heading("Testimone 2 – Venditrice di carbone", 2)
doc.add_paragraph("Lavora vicino alla forgia, vede passare molti carrettieri.")
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Ho sentito rumore prima dell’alba. Non urla, non lotta. Rumore di metallo trascinato.\"")
doc.add_paragraph("Perception retroattiva / Survival CD 13: conferma che qualcosa di pesante è stato trascinato verso il lato dei magazzini.")

doc.add_heading("Testimone 3 – Ragazzino dei vicoli", 2)
doc.add_paragraph("Ha visto qualcuno scaricare un sacco pesante vicino al pozzo dei magazzini.")
doc.add_paragraph("Come ottenerlo: moneta piccola, cibo, Persuasion CD 13.")
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Due uomini. Uno rideva della scritta sul muro. L’altro gli ha detto di muoversi, che non erano pagati per fare teatro.\"")
doc.add_paragraph("Se pressato:")
doc.add_paragraph("\"Sono andati verso il pozzo dietro i magazzini. Quello dove buttano le corde marce.\"")
doc.add_paragraph("Questo è l’indizio più utile.")

doc.add_heading("Testimone 4 – Guardia svogliata", 2)
doc.add_paragraph("Non vuole problemi.")
doc.add_paragraph("Dialogo iniziale:")
doc.add_paragraph("\"Un furto in una bottega nanica? Succede. Non fateci una guerra.\"")
doc.add_paragraph("Intimidation o Diplomacy CD 15:")
doc.add_paragraph("\"Ho visto tre uomini passare verso i magazzini. Uno portava un sacco troppo pesante per essere pane.\"")
doc.add_paragraph("Non li identifica.")

doc.add_heading("Fase 4 – Incontro con uomini di Aulus", 1)

doc.add_heading("Luogo", 2)
doc.add_paragraph(
    "Strada laterale tra botteghe e magazzini. Non è un covo. È solo un punto dove alcuni uomini di Aulus stanno controllando "
    "che nessuno segua troppo bene la pista."
)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Tre uomini appoggiati a un carro rotto. Parlano a bassa voce. Quando i player si avvicinano, uno sorride come se li aspettasse."
)

doc.add_heading("Funzione", 2)
doc.add_paragraph(
    "Devono rinforzare la falsa pista razziale, non rivelare la verità. Se interrogati, sembrano bulli razzisti o criminali comuni."
)

doc.add_heading("Dialoghi", 2)
doc.add_paragraph("\"Brutta storia, eh? Certi uomini non sopportano che un nano faccia lavoro migliore del loro.\"")
doc.add_paragraph("\"Forse qualcuno voleva solo ricordargli che questa città non è una miniera.\"")
doc.add_paragraph("\"Tornate alla forgia, ditegli di comprarsi una serratura più alta.\"")
doc.add_paragraph("Se i player chiedono degli attrezzi:")
doc.add_paragraph("\"Attrezzi, armi, ferri... che differenza fa? Se brucia la bottega, brucia tutto.\"")
doc.add_paragraph("Sense Motive CD 15: stanno recitando una versione preparata.")
doc.add_paragraph("Sense Motive CD 18: non sembrano interessati ai nani. Stanno cercando di chiudere le domande.")

doc.add_heading("Possibile combattimento", 2)
doc.add_paragraph(
    "Il fight parte se:\n"
    "- i player li accusano direttamente;\n"
    "- li bloccano;\n"
    "- provano a seguirli;\n"
    "- insistono troppo sugli attrezzi."
)

doc.add_heading("Nemici", 3)
doc.add_paragraph(
    "- 2–3 uomini di Aulus, livello basso/medio;\n"
    "- non combattono fino alla morte;\n"
    "- uno cerca di scappare se le cose vanno male."
)

doc.add_heading("Durante il combattimento", 3)
doc.add_paragraph("\"Era solo una bottega!\"")
doc.add_paragraph("\"Non sapete quando smettere!\"")
doc.add_paragraph("\"Non dovevate arrivare fino agli attrezzi.\"")
doc.add_paragraph("Questa ultima frase è importante ma deve uscire solo se stanno perdendo o se uno viene ferito.")

doc.add_heading("Se catturati", 2)
doc.add_paragraph("Non sanno il piano completo. Davvero.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Ci hanno detto di far sembrare tutto chiaro.\"")
doc.add_paragraph("\"Furto da stronzi, insulto sul muro, roba così. Fine.\"")
doc.add_paragraph("\"Gli attrezzi? Dovevano sparire. Non chiederci perché.\"")
doc.add_paragraph("Se chiedono chi ha dato gli ordini:")
doc.add_paragraph("\"Uno sopra di noi. Non il tipo che incontri al mercato.\"")
doc.add_paragraph("Intimidation CD 17:")
doc.add_paragraph("\"Aulus. Va bene? Aulus ha mandato la voce. Ma lui non dice mai perché.\"")
doc.add_paragraph("Non nominano Varro.")

doc.add_heading("Fase 5 – Ritrovamento degli attrezzi", 1)

doc.add_heading("Luogo", 2)
doc.add_paragraph(
    "Pozzo secondario nella zona dei magazzini. Non è il pozzo principale per l’acqua potabile; è un vecchio pozzo usato poco, "
    "vicino a corde marce, secchi rotti e scarti."
)

doc.add_heading("Come arrivarci", 2)
doc.add_paragraph(
    "I player possono arrivarci tramite:\n"
    "- ragazzino dei vicoli;\n"
    "- tracce di trascinamento;\n"
    "- confessione degli uomini di Aulus;\n"
    "- guardia svogliata;\n"
    "- intuizione sugli attrezzi troppo difficili da rivendere."
)

doc.add_heading("Indizi attorno al pozzo", 2)

doc.add_heading("1. Graffi sul bordo", 3)
doc.add_paragraph("Perception CD 12:")
doc.add_paragraph("Il bordo del pozzo ha graffi freschi, come se qualcosa di metallico fosse stato calato giù in fretta.")

doc.add_heading("2. Corda sporca di grasso", 3)
doc.add_paragraph("Investigation CD 13:")
doc.add_paragraph("Una corda vecchia è sporca di grasso da forgia. Non è il tipo di sporco che trovi normalmente vicino a un pozzo.")

doc.add_heading("3. Rumore metallico dal fondo", 3)
doc.add_paragraph("Perception CD 14:")
doc.add_paragraph("Dal fondo, quando il vento cala, sentite un debole tintinnio metallico.")

doc.add_heading("4. Sacco incastrato", 3)
doc.add_paragraph("Athletics CD 14 o Use Rope / Disable Device CD 13:")
doc.add_paragraph("Riuscite a calare una corda o liberare il sacco incastrato contro una pietra sporgente.")
doc.add_paragraph("Fallimento: gli attrezzi restano recuperabili, ma uno si danneggia o serve più tempo.")

doc.add_heading("Descrizione del ritrovamento", 2)
doc.add_paragraph(
    "Dal pozzo emerge un sacco scuro, pesante d’acqua e grasso. Quando lo aprite, trovate martelli, pinze, punzoni e una piccola incudine portatile "
    "avvolti male in stracci bagnati. Non sono merci da rivendere. Sono strumenti di lavoro. Qualcuno non voleva arricchirsi: voleva fermare una forgia."
)

doc.add_heading("Fase 6 – Ritorno da Borin", 1)

doc.add_heading("Se riportano gli attrezzi", 2)
doc.add_paragraph("Borin non si commuove apertamente. Controlla prima ogni strumento, uno per uno. Poi annuisce.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Sono rovinati. Ma non morti.\"")
doc.add_paragraph("\"Avete fatto più di quanto credevo. E meno domande stupide di quanto temevo.\"")
doc.add_paragraph("\"Niente anticipo. Niente monete grosse. Ma quando questi torneranno a cantare sull’incudine, vi farò prezzi da amici.\"")

doc.add_heading("Ricompensa", 2)
doc.add_paragraph(
    "Solo se gli attrezzi vengono ritrovati:\n"
    "- sconti futuri su armi e armature;\n"
    "- possibilità di commissionare equipaggiamento senza pagamento anticipato;\n"
    "- Borin diventa contatto affidabile;\n"
    "- può riparare armi danneggiate a prezzo ridotto."
)
doc.add_paragraph(
    "Se ritrovano solo armi rubate ma non attrezzi:\n"
    "- piccola ricompensa;\n"
    "- Borin resta grato ma frustrato;\n"
    "- niente sconti importanti."
)
doc.add_paragraph(
    "Se non ritrovano nulla:\n"
    "- Borin non paga, ma riconosce se hanno capito che il furto era strano;\n"
    "- può restare contatto se i player lo hanno rispettato."
)

doc.add_heading("Fase 7 – Esiti", 1)

doc.add_heading("Esito A – I player credono al furto razzista", 2)
doc.add_paragraph(
    "Il caso si chiude male ma plausibile. Borin è amareggiato. Gli uomini di Aulus ottengono ciò che vogliono: la forgia resta rallentata."
)
doc.add_paragraph(
    "Conseguenza:\n"
    "- meno disponibilità di armi semplici nei giorni successivi;\n"
    "- Borin lavora più lentamente;\n"
    "- i player hanno perso un piccolo segnale sul sabotaggio produttivo."
)

doc.add_heading("Esito B – I player recuperano gli attrezzi", 2)
doc.add_paragraph("La forgia torna attiva dopo poco. Borin diventa alleato minore.")
doc.add_paragraph(
    "Conseguenza:\n"
    "- accesso migliore ad armamenti;\n"
    "- possibile fonte futura di informazioni su metallo, armi, sigilli, attrezzi manomessi;\n"
    "- piccolo ostacolo al piano di scarsità tecnica."
)

doc.add_heading("Esito C – I player scoprono Aulus, ma non recuperano gli attrezzi", 2)
doc.add_paragraph("Ottengono una pista criminale ma perdono il risultato pratico. Va bene.")
doc.add_paragraph(
    "Conseguenza:\n"
    "- Aulus sa che i player sono curiosi;\n"
    "- Borin resta danneggiato;\n"
    "- il sospetto aumenta, ma senza beneficio materiale."
)

doc.add_heading("Clues Summary", 1)

table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"
hdr = table.rows[0].cells
hdr[0].text = "Indizio"
hdr[1].text = "CD"
hdr[2].text = "Cosa sembra"
hdr[3].text = "Cosa implica"

rows = [
    ("Scritta anti-nani", "10–12", "furto razzista", "messa in scena"),
    ("Armi rubate a caso", "11", "ladri incompetenti", "copertura"),
    ("Impronte confuse", "12–16", "gruppo rozzo", "pista costruita"),
    ("Oggetti nani rovinati", "12–14", "odio razziale", "teatralità"),
    ("Attrezzi mancanti", "14", "furto strano", "vero obiettivo"),
    ("Attrezzi su misura", "15", "oggetti difficili da usare", "non rubati per profitto"),
    ("Disordine selettivo", "16", "scena caotica", "obiettivo trovato subito"),
    ("Armadio aperto bene", "14–18", "ladro capace", "conoscenza interna"),
    ("Ragazzino vede sacco al pozzo", "13", "pista utile", "attrezzi nascosti"),
    ("Uomini di Aulus recitano movente razziale", "15–18", "bulli razzisti", "copertura deliberata"),
]

for indizio, cd, sembra, implica in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = implica

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve far pensare prima a un furto razzista. Non correggere subito i player se seguono quella pista: è costruita apposta. "
    "Il sospetto vero deve nascere da una domanda pratica: perché rubare attrezzi inutili a quasi tutti?"
)
doc.add_paragraph(
    "Non rendere gli uomini di Aulus troppo competenti. Sono esecutori. Hanno ricevuto istruzioni: far sembrare il furto razziale e far sparire gli attrezzi. "
    "Non sanno il piano di Varro, non sanno la strategia economica."
)
doc.add_paragraph(
    "Non far diventare Borin un povero nano vittima. È orgoglioso e duro. Deve sembrare colpito, non spezzato."
)
doc.add_paragraph("Feeling finale se risolvono:")
doc.add_paragraph("\"Non volevano rubare. Volevano fermare la produzione.\"")
doc.add_paragraph("Feeling finale se falliscono:")
doc.add_paragraph("\"Era solo un furto razzista... forse. Ma qualcosa negli attrezzi non tornava.\"")

doc.save("Day2_Furto_alla_forgia_Torag.docx")
print("Documento creato: Day2_Furto_alla_forgia_Torag.docx")