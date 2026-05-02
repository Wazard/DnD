from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def add_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )

    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)

    new_run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")

    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    r_pr.append(color)

    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.append(underline)

    new_run.append(r_pr)

    text_element = OxmlElement("w:t")
    text_element.text = text
    new_run.append(text_element)

    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)

    return hyperlink


doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 3 Quest – Escort Required: Official Transport", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è la quest principale del Giorno 3 e la prima apparizione diretta di Varro. "
    "Deve sembrare una scorta amministrativa noiosa ma ben pagata, con un tragitto stranamente agevole dentro la città "
    "e un assalto casuale fuori dalle mura. Il vero obiettivo di Varro è triplo: introdurre monete false nel mercato, "
    "far arrivare documenti al palazzo governativo, caricare merci extra nei magazzini e far perdere parte del carico fuori città "
    "tramite un assalto simulato. I player devono chiedersi: “Perché ci hanno assunti dall’inizio se in città tutto fila così liscio?”"
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Escort required – official transport")
doc.add_paragraph(
    "Si richiedono guardie affidabili per accompagnare un trasporto mercantile autorizzato attraverso più distretti cittadini "
    "e oltre il Cancello Nord. Pagamento alto a consegna completata. Discrezione richiesta."
)
doc.add_paragraph("Postata da: Marcus Livius, incaricato del carico.")
doc.add_paragraph("Pagamento: alto.")
doc.add_paragraph("Durata: giornata intera + notte fuori mura.")
doc.add_paragraph("Tono: formale, ordinato, troppo liscio.")

doc.add_heading("Fase 1 – Presa in carico nel distretto mercantile", 1)

doc.add_heading("Scena iniziale", 2)
doc.add_paragraph(
    "I player arrivano nel distretto mercantile. Qui tutto è più controllato rispetto al porto: meno caos, più registri, "
    "più facchini autorizzati, più gente che guarda le mani degli altri. Marcus Livius li aspetta con una lista cerata "
    "e una tavoletta di carico."
)

doc.add_heading("NPC – Marcus Livius", 2)
doc.add_paragraph(
    "Fratello di Lucius Livius, mercante comune ma ben inserito. È educato, nervoso in modo controllato, molto attento ai dettagli. "
    "Non sembra un criminale: sembra uno che ha paura di sbagliare davanti a persone più importanti."
)
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Il lavoro è semplice: accompagnare il carro, aiutare con i carichi, non fare domande inutili.\"")
doc.add_paragraph("\"Attraverseremo zone dove un trasporto senza guardie farebbe cattiva impressione.\"")
doc.add_paragraph("\"Non siete qui per combattere. Siete qui perché tutto resti ordinato.\"")

doc.add_heading("Lista del carico", 2)
doc.add_paragraph(
    "Marcus consegna ai player una lista. Devono aiutarlo a trovare e caricare le merci corrette nei magazzini."
)
doc.add_paragraph(
    "Carico previsto:\n"
    "- grano, leggermente più del solito;\n"
    "- attrezzi da giardino, destinati al tempio di Sarenrae;\n"
    "- metalli lavorati, destinati al tempio;\n"
    "- riso, ufficialmente destinato a scorte extra fuori città;\n"
    "- una cassa già caricata prima del loro arrivo, chiusa e marchiata con sigillo mercantile; sotto la cassa, se spostata o controllata con attenzione, c’è un segno a carboncino molto debole."
)

doc.add_heading("Indizi nella fase di carico", 2)

doc.add_heading("1. Lista troppo precisa", 3)
doc.add_paragraph("Linguistics / Professione mercante / Knowledge local CD 13:")
doc.add_paragraph(
    "La lista non è scritta come una normale lista di consegna. È più simile a una sequenza di autorizzazioni: ogni carico ha una destinazione e un ordine preciso."
)

doc.add_heading("2. Grano e riso in quantità anomala", 3)
doc.add_paragraph("Professione mercante / Knowledge local CD 14:")
doc.add_paragraph(
    "La quantità di grano è leggermente superiore a quella che servirebbe per una consegna ordinaria. "
    "Il riso, invece, è abbastanza raro da non essere un carico casuale da perdere lungo strada."
)

doc.add_heading("3. Cassa già caricata", 3)
doc.add_paragraph("Perception CD 13:")
doc.add_paragraph(
    "Una cassa è già sul carro prima che i player inizino il lavoro. Marcus la tratta come se fosse parte normale della consegna, "
    "ma non chiede mai ai player di toccarla."
)

doc.add_heading("4. Sigillo mercantile e carboncino", 3)
doc.add_paragraph("Perception CD 17:")
doc.add_paragraph(
    "Il sigillo sulla cassa è marchiato a fuoco, normale. Però sotto un bordo, quasi nascosto dal legno del carro, "
    "c’è una traccia debole di carboncino."
)
doc.add_paragraph("Investigation CD 19:")
doc.add_paragraph(
    "La traccia potrebbe essere ciò che resta di un simbolo disegnato, ma è troppo parziale per capirlo."
)
doc.add_paragraph(
    "Importante: non dire “culto”. Qui deve sembrare sporco, nota di scarico o segno da magazzino."
)

doc.add_heading("5. Magazzino corretto", 3)
doc.add_paragraph("Per ogni carico, i player possono usare prove per trovare il magazzino corretto.")
doc.add_paragraph("Knowledge local / Diplomacy con facchini CD 12: trovano il magazzino giusto.")
doc.add_paragraph("Investigation CD 14: capiscono se il carico è già stato preparato prima del loro arrivo.")
doc.add_paragraph("Sense Motive CD 15 su Marcus: è sinceramente preoccupato che la lista venga rispettata, non improvvisa.")

doc.add_heading("Fase 2 – Partenza verso il distretto nobiliare", 1)

doc.add_heading("Tragitto: distretto dei magazzini → distretto nobiliare", 2)
doc.add_paragraph(
    "La carovana parte dai magazzini. Durante il tragitto tutto fila stranamente bene: i facchini si spostano, "
    "i carri fanno spazio, le guardie guardano i sigilli e lasciano passare."
)

doc.add_heading("Controllo al distretto nobiliare", 2)
doc.add_paragraph(
    "Per entrare nel distretto nobiliare, solitamente i carichi vengono controllati. Questa volta no. Basta mostrare il sigillo."
)
doc.add_paragraph("Personaggio con background nobiliare: sa automaticamente che questo è insolito.")
doc.add_paragraph("Knowledge Nobility / Local CD 14: normalmente i carichi vengono almeno ispezionati superficialmente.")
doc.add_paragraph("Sense Motive CD 15 su una guardia: la guardia non è rilassata; sta seguendo un ordine già ricevuto.")
doc.add_paragraph("Dialogo guardia:")
doc.add_paragraph("\"Sigillo visto. Proseguite.\"")
doc.add_paragraph("Se i player chiedono perché non controlla:")
doc.add_paragraph("\"Non serve.\"")
doc.add_paragraph("Se insistono:")
doc.add_paragraph("\"Ho detto che non serve.\"")

doc.add_heading("Descrizione del distretto nobiliare", 2)
doc.add_paragraph(
    "Appena superate il varco, Roma cambia volto. Le strade sono più larghe, pulite, lastricate con pietra chiara. "
    "L’acqua scorre in canali ordinati, piccole fontane decorano gli incroci e gli alberi gettano ombra su muri alti "
    "e ville in pietra. Vedete pozzi privati, giardini interni, statue lucidate e perfino un piccolo teatro con colonne chiare. "
    "Qui il rumore del porto sembra lontano, quasi volgare. La città che fuori suda e contratta, qui respira piano."
)

doc.add_heading("Fase 3 – Prima apparizione di Varro", 1)

doc.add_heading("Magione di Varro", 2)
doc.add_paragraph(
    "La carovana si ferma davanti a una magione ampia, in pietra chiara, con dettagli in metallo lucidato e vetri alle finestre. "
    "Il vetro deve colpire: è raro, costoso, quasi arrogante."
)
doc.add_paragraph(
    "Descrizione: la casa non è solo ricca: è controllata. Le siepi sono tagliate alla stessa altezza, la ghiaia è rastrellata, "
    "le guardie non parlano tra loro. Alle finestre vedete vetro vero, spesso e leggermente ondulato, un lusso che molti templi "
    "non potrebbero permettersi. Nulla è fuori posto."
)

doc.add_heading("Varro", 2)
doc.add_paragraph(
    "Varro esce o riceve Marcus nel cortile. Non deve sembrare villain. Deve sembrare una risposta alla crisi."
)
doc.add_paragraph(
    "Descrizione: l’uomo che vi raggiunge è vestito con sobrietà costosa. Nessun gioiello inutile, nessun colore urlato. "
    "Ogni dettaglio sembra scelto per dire la stessa cosa: controllo. Ha lo sguardo di qualcuno abituato a essere ascoltato "
    "senza alzare la voce."
)

doc.add_heading("Conversazione breve", 2)
doc.add_paragraph("Varro parla prima a Marcus, poi nota i player.")
doc.add_paragraph("Varro:")
doc.add_paragraph("\"Marcus. Puntuale. Apprezzo la puntualità quando il resto della città sembra averla dimenticata.\"")
doc.add_paragraph("A uno dei player:")
doc.add_paragraph("\"Venite da Milano, mi dicono. Una città che comprende il valore delle rotte, almeno quando non si perde nella propria superbia.\"")
doc.add_paragraph("Se i player rispondono bene:")
doc.add_paragraph("\"Bene. Allora sapete che una città non muore quando perde oro. Muore quando perde ordine.\"")
doc.add_paragraph("A Marcus:")
doc.add_paragraph("\"Il pacco per il palazzo. E il sacchetto per le spese lungo il tragitto. Non voglio ritardi.\"")

doc.add_heading("Carico affidato da Varro", 2)
doc.add_paragraph(
    "Vengono aggiunti:\n"
    "- una piccola cassa sigillata, destinata al palazzo governativo;\n"
    "- un sacchetto di monete d’oro lasciato sul carro, ufficialmente per spese, donazioni o pedaggi."
)
doc.add_paragraph(
    "Le monete sono contraffatte: pirite e piombo, ben fatte abbastanza da ingannare un controllo superficiale."
)

doc.add_heading("Possibilità di rubare il sacchetto", 2)
doc.add_paragraph("Il sacchetto viene lasciato incustodito per brevi momenti.")
doc.add_paragraph("Sleight of Hand CD 14: rubarne alcune monete.")
doc.add_paragraph("Sleight of Hand CD 17: rubare l’intero sacchetto senza essere notati subito.")
doc.add_paragraph("Appraise CD 18 / Professione mercante CD 18: qualcosa nel peso è leggermente sbagliato.")
doc.add_paragraph("Detect Magic: nessuna aura. Sono falsi materiali, non magici.")
doc.add_paragraph("Se i player rubano le monete, aiutano involontariamente a metterle in circolo.")

doc.add_heading("Fase 4 – Uscita dal distretto nobiliare: piccola folla", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Appena la carovana esce dal distretto nobiliare, una piccola folla blocca la strada. Non sono briganti. "
    "Sono cittadini, lavoratori, piccoli venditori, poveri urbani. Sono arrabbiati per la disparità evidente."
)
doc.add_paragraph(
    "Descrizione: la folla non è grande, ma è compatta. Non hanno armi vere, solo bastoni, ceste, mani vuote e facce stanche. "
    "Guardano il carro, poi guardano il cancello nobiliare alle vostre spalle."
)

doc.add_heading("Richiesta della folla", 2)
doc.add_paragraph("\"Se avete così tanto da portare ai ricchi, potete lasciare qualcosa anche qui.\"")
doc.add_paragraph("\"Pane o monete. Altrimenti il carro resta fermo.\"")
doc.add_paragraph("\"Là dentro hanno fontane. Qui contiamo le croste.\"")

doc.add_heading("Possibili risoluzioni", 2)

doc.add_heading("Dare il sacchetto di monete false", 3)
doc.add_paragraph("I player possono usare il sacchetto di Varro. La folla lo accetta, almeno inizialmente.")
doc.add_paragraph("Effetto nascosto: le monete false iniziano a circolare più facilmente.")
doc.add_paragraph("Sense Motive CD 14 su Marcus: se i player propongono di usare quel sacchetto, Marcus è teso ma non protesta troppo.")
doc.add_paragraph("Questo deve essere sospetto solo dopo.")

doc.add_heading("Dare cibo", 3)
doc.add_paragraph("Possono dare parte del grano o del riso. Marcus protesta:")
doc.add_paragraph("\"Quel carico ha destinazione registrata.\"")
doc.add_paragraph("Se insistono, lui cede ma annota mentalmente.")

doc.add_heading("Intimidire", 3)
doc.add_paragraph("Intimidation CD 14: la folla si apre, ma li odia.")
doc.add_paragraph("Fallimento: tensione, spintoni, possibile danno minore al carro.")

doc.add_heading("Diplomacy / Perform", 3)
doc.add_paragraph("Diplomacy CD 15 o Perform/Oratory CD 15: convincono la folla a lasciar passare con promessa o piccola offerta.")

doc.add_heading("Combattimento", 3)
doc.add_paragraph(
    "Da evitare se possibile. Se parte, deve essere breve e sgradevole. La folla non vuole uccidere, vuole prendere qualcosa."
)

doc.add_heading("Fase 5 – Tempio di Sarenrae", 1)

doc.add_heading("Descrizione", 2)
doc.add_paragraph(
    "Il tempio di Sarenrae domina la piazza con pietra chiara, archi alti e simboli solari scolpiti sopra le porte. "
    "La luce del pomeriggio si posa sulle pareti come se il tempio la trattenesse più a lungo del resto della città. "
    "Ci sono giardini interni, vasche d’acqua pulita, bracieri profumati e fedeli in silenzio. Qui la ricchezza non è ostentata "
    "come nel distretto nobiliare: è trasformata in maestosità, ordine e fede."
)

doc.add_heading("Accoglienza", 2)
doc.add_paragraph(
    "I chierici accolgono la carovana. Ringraziano per:\n"
    "- attrezzi da giardino;\n"
    "- metalli per manutenzione/ornamenti/lavori sacri;\n"
    "- razioni alimentari."
)

doc.add_heading("Alto chierico / Oracolo", 2)
doc.add_paragraph(
    "È una figura importante. Non deve sembrare malvagio. Deve sembrare carismatico, spirituale, abituato a ricevere donazioni."
)
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Ogni carico che arriva a questo tempio non appartiene solo al tempio. Appartiene a chi verrà qui affamato, malato o perduto.\"")
doc.add_paragraph("\"Chi porta, può anche offrire. Chi offre, viene ricordato dalla luce.\"")

doc.add_heading("Carità mistica", 2)
doc.add_paragraph(
    "Qui la meccanica non deve sembrare un furto automatico ai player. Rendila una pressione sacra/sociale con possibile effetto mentale leggero. "
    "I player devono poter resistere o accorgersi che qualcosa li sta spingendo."
)
doc.add_paragraph("L’oracolo pronuncia una benedizione-orazione. Chi ascolta sente un impulso a donare.")
doc.add_paragraph("Will Save CD 18: resistono completamente.")
doc.add_paragraph("Will Save CD 15: sentono pressione, ma possono scegliere di donare solo una piccola parte simbolica.")
doc.add_paragraph("Will Save CD 12: forte senso di colpa; tendono a donare circa il 10% dei beni liquidi o del cibo trasportabile.")
doc.add_paragraph(
    "Fallimento grave / fallimento critico: sono spinti a donare di più, fino al 25%, ma un altro player può interromperli con Diplomacy, "
    "scossa fisica o richiamo personale."
)
doc.add_paragraph(
    "Non usare 50–75% dei possedimenti: per un party di livello 2 è troppo punitivo e rischia di trasformare il tempio in un antagonista immediato. "
    "Se vuoi mantenere il rischio alto, applicalo solo al cibo o alle monete facilmente accessibili, non a tutto l’equipaggiamento."
)

doc.add_heading("Marcus dona", 2)
doc.add_paragraph(
    "Marcus lascia:\n"
    "- un sacchetto da 500 monete d’oro contraffatte;\n"
    "- una cassa di grano."
)
doc.add_paragraph("Questo è importante: sembra generoso, ma introduce monete false nel circuito del tempio.")
doc.add_paragraph("Appraise CD 18 sulle monete: qualcosa non torna nel peso o nella lucentezza.")
doc.add_paragraph("Sense Motive CD 15 su Marcus: non sembra particolarmente religioso; sta eseguendo una parte prevista del tragitto.")

doc.add_heading("Benedizione", 2)
p = doc.add_paragraph()
p.add_run("L’alto chierico ringrazia e concede una ")
add_hyperlink(p, "benedizione", "https://golarion.altervista.org/wiki/Benedizione")
p.add_run(".")
doc.add_paragraph(
    "Effetto consigliato:\n"
    "- +1 morale ai tiri per colpire e ai TS contro paura per una durata breve;\n"
    "- oppure una benedizione narrativa per il viaggio, se vuoi evitare boost meccanici lunghi."
)
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Che la luce illumini la strada che non vedete e vi trattenga dal diventare ciò che temete.\"")

doc.add_heading("Fase 6 – Palazzo governativo", 1)

doc.add_heading("Tragitto", 2)
doc.add_paragraph(
    "La carovana si dirige verso il palazzo governativo. La città cambia di nuovo: meno fede, più potere. Più marmo, meno colore."
)

doc.add_heading("Descrizione del palazzo", 2)
doc.add_paragraph(
    "Il palazzo governativo si alza sopra la strada come qualcosa costruito per essere guardato dal basso. Il marmo è chiaro, "
    "quasi innaturale rispetto alla pietra comune della città. Colonne alte sorreggono un portico ampio, e le guardie davanti "
    "all’ingresso restano immobili come statue. Se il tempio dava l’idea della fede, questo posto dà l’idea della legge: fredda, costosa, pesante."
)

doc.add_heading("Le guardie reali", 2)
doc.add_paragraph(
    "Fermano la carovana. Marcus scende, prende la piccola cassa di Varro o la fa consegnare da un servitore autorizzato. "
    "I player non possono entrare facilmente."
)
doc.add_paragraph("Dialogo guardia:")
doc.add_paragraph("\"Il mercante entra. Le guardie restano fuori.\"")
doc.add_paragraph("Se insistono:")
doc.add_paragraph("\"Non è una richiesta.\"")

doc.add_heading("Marcus entra da solo", 2)
doc.add_paragraph("Resta dentro poco tempo. Quando torna, la carovana riparte.")

doc.add_heading("Indizio: cassa mancante", 2)
doc.add_paragraph("Perception CD 14:")
doc.add_paragraph("Notate che una delle casse piccole non è più sul carro.")
doc.add_paragraph("Investigation CD 16 sulla lista:")
doc.add_paragraph("La cassa non era indicata con una merce specifica. Era registrata solo come “documenti sigillati”.")
doc.add_paragraph("Sense Motive CD 15 su Marcus:")
doc.add_paragraph("Se gli chiedete della cassa, risponde troppo velocemente.")
doc.add_paragraph("Dialogo Marcus:")
doc.add_paragraph("\"Documenti consegnati. Non riguardano voi.\"")

doc.add_heading("Fase 7 – Cancello Nord e uscita fuori mura", 1)

doc.add_heading("Verso il cancello", 2)
doc.add_paragraph(
    "Si sta facendo sera. La luce cala, le strade interne si svuotano e la carovana prende la via del Cancello Nord."
)

doc.add_heading("Controllo al cancello", 2)
doc.add_paragraph(
    "A differenza del distretto nobiliare, qui le guardie sono più pratiche e meno eleganti. Guardano il sigillo, parlano con Marcus, lasciano passare."
)
doc.add_paragraph("Knowledge local CD 13: uscire con carichi alimentari verso sera è scomodo ma non illegale.")
doc.add_paragraph("Sense Motive CD 15 su una guardia: sa già che deve lasciarli passare.")

doc.add_heading("Domanda implicita", 2)
doc.add_paragraph(
    "A questo punto i player dovrebbero chiedersi: “Perché ci hanno fatto scortare tutto il tragitto cittadino se nessuno ha davvero controllato "
    "o ostacolato il carro?” Non rispondere."
)

doc.add_heading("Fase 8 – Accampamento fuori mura", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "La carovana si ferma fuori dalle mura, lungo una strada secondaria o vicino a un campo asciutto. È quasi notte."
)
doc.add_paragraph("Marcus propone una sosta.")
doc.add_paragraph("\"Proseguire al buio sarebbe stupido. Montiamo campo e ripartiamo all’alba.\"")
doc.add_paragraph("I player dovrebbero avere giacigli, a meno che non li abbiano donati o persi.")

doc.add_heading("Cosa resta sul carro", 2)
doc.add_paragraph(
    "Dovrebbero restare:\n"
    "- parte del grano;\n"
    "- riso;\n"
    "- eventuali carichi non consegnati;\n"
    "- merci che Varro vuole far perdere fuori città."
)

doc.add_heading("Turni di guardia", 2)
doc.add_paragraph("Chiedi chiaramente se fanno turni di guardia.")
doc.add_paragraph("Se nessuno fa turni, i briganti agiscono silenziosamente.")
doc.add_paragraph("Se fanno turni, è molto più facile accorgersi dell’assalto.")

doc.add_heading("Fase 9 – Assalto simulato dei briganti", 1)

doc.add_heading("Verità", 2)
doc.add_paragraph(
    "I briganti sono uomini collegati ad Aulus o bande pagate. L’assalto è simulato: devono rubare/perdere il carico selezionato, "
    "non massacrare i player."
)

doc.add_heading("Se i player dormono", 2)
doc.add_paragraph("Perception CD 13 per svegliarsi al rumore di ruote, corde o passi.")
doc.add_paragraph("Perception CD 15 per capire subito che stanno prendendo solo certe casse.")
doc.add_paragraph("Se falliscono:")
doc.add_paragraph("Al mattino, parte del carico è sparita. Non tutto. Solo grano e riso in quantità precise.")

doc.add_heading("Se ci sono turni di guardia", 2)
doc.add_paragraph("Perception CD 9 per sentire movimento.")
doc.add_paragraph("Perception CD 11 per vedere figure vicino al carro.")
doc.add_paragraph("Sense Motive CD 14 durante lo scontro: non sembrano interessati a uccidere; vogliono il carico.")

doc.add_heading("Inizio scena", 2)
doc.add_paragraph(
    "Nel buio, sentite un colpo secco contro il legno del carro. Poi una corda che scivola. Poi una voce bassa: “Solo quelle. Muoviti.”"
)

doc.add_heading("Combattimento possibile", 2)
doc.add_paragraph(
    "Nemici:\n"
    "- 4–5 briganti;\n"
    "- 1 capo brigante più competente;\n"
    "- morale media;\n"
    "- se messi male, fuggono con ciò che possono."
)
doc.add_paragraph(
    "Comportamento:\n"
    "- prendono grano e riso;\n"
    "- evitano la cassa già consegnata perché non c’è più;\n"
    "- non cercano il sacchetto di monete se è ancora presente;\n"
    "- non combattono fino alla morte."
)
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Il carro, non loro!\"")
doc.add_paragraph("\"Prendete i sacchi segnati!\"")
doc.add_paragraph("\"Non era parte del lavoro!\"")
doc.add_paragraph("Queste frasi sono indizi, ma in combattimento possono passare come caos.")

doc.add_heading("Se catturati", 2)
doc.add_paragraph("Non sanno tutto.")
doc.add_paragraph("\"Ci hanno pagati per prendere certi sacchi. Fine.\"")
doc.add_paragraph("Se chiedono chi:")
doc.add_paragraph("\"Uno che non dà il nome a gente come noi.\"")
doc.add_paragraph("Intimidation CD 16:")
doc.add_paragraph("\"Il lavoro veniva dai bassifondi. Gente di Aulus, forse. Non so altro.\"")
doc.add_paragraph("Non nominare Varro.")

doc.add_heading("Fase 10 – Conclusione", 1)

doc.add_heading("Se il carico viene rubato", 2)
doc.add_paragraph("Marcus è agitato, ma non disperato quanto dovrebbe.")
doc.add_paragraph("Sense Motive CD 15:")
doc.add_paragraph("Marcus sembra più preoccupato di come scrivere il rapporto che della perdita reale.")
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Un incidente spiacevole. La strada non è sicura, ormai.\"")

doc.add_heading("Se i player impediscono il furto", 2)
doc.add_paragraph("Marcus è più nervoso del previsto.")
doc.add_paragraph("\"Bene. Ottimo. Avete... fatto il vostro lavoro.\"")
doc.add_paragraph("Sense Motive CD 16:")
doc.add_paragraph("Non sembra solo soddisfatto. Sembra contrariato che qualcosa non sia andato secondo una previsione.")

doc.add_heading("Ricompensa", 2)
doc.add_paragraph(
    "Marcus paga comunque, ma:\n"
    "- pagamento pieno se completano il viaggio;\n"
    "- bonus minimo se salvano il carico;\n"
    "- nessun ringraziamento emotivo."
)

doc.add_heading("Conseguenze leggere", 2)
doc.add_paragraph(
    "Se le monete false vengono donate alla folla o al tempio:\n"
    "- iniziano a circolare prima;\n"
    "- Giorno 5 la quest Counterfeit Coins può avere più casi."
)
doc.add_paragraph(
    "Se il grano/riso viene perso:\n"
    "- scarsità cresce;\n"
    "- alcuni mercanti accusano banditi e insicurezza stradale."
)
doc.add_paragraph(
    "Se il carico viene salvato:\n"
    "- Varro deve compensare in altro modo;\n"
    "- Aulus potrebbe essere incaricato di colpire più duramente nei giorni successivi."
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
    ("Lista troppo precisa", "13", "buona organizzazione", "percorso già pianificato"),
    ("Grano/riso anomali", "14", "consegna abbondante", "merci da perdere"),
    ("Cassa già caricata", "13", "carico normale", "elemento sensibile"),
    ("Carboncino sotto cassa", "17–19", "sporco/segno", "traccia cultuale minima"),
    ("Nessuna perquisizione dai nobili", "auto / 14", "favore nobiliare", "accesso privilegiato"),
    ("Monete troppo leggere/pesanti", "18", "oro strano", "contraffazione"),
    ("Folla fuori dal distretto", "nessuna", "rabbia sociale", "occasione per diffondere falsi"),
    ("Marcus dona 500 monete", "15–18", "generosità", "immissione monete false"),
    ("Cassa mancante al governo", "14–16", "consegna documenti", "Varro contatta governo"),
    ("Assalto prende solo certi sacchi", "13–15", "briganti organizzati", "perdita programmata"),
    ("Marcus non è abbastanza turbato", "15–16", "sangue freddo", "sapeva del rischio"),
]

for indizio, cd, sembra, implica in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = implica

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve sembrare troppo liscia dentro la città e pericolosa solo fuori. È quello il contrasto importante. "
    "I player devono chiedersi perché servisse una scorta se tutti i cancelli si aprono e nessuno controlla davvero."
)
doc.add_paragraph(
    "Varro deve uscire benissimo dalla scena: educato, intelligente, potente, quasi ragionevole. Non farlo minacciare. "
    "Non farlo mentire in modo ovvio. Deve sembrare uno che potrebbe davvero salvare la città."
)
doc.add_paragraph(
    "Non rendere Marcus troppo sospetto. È il tipo di uomo che segue istruzioni e si convince che tutto sia normale perché il sistema lo premia."
)
doc.add_paragraph(
    "La folla fuori dal distretto nobiliare è importante: non è nemica. È la città che reagisce alla disuguaglianza. "
    "Se i player la trattano come banditi, segna mentalmente la cosa."
)
doc.add_paragraph(
    "La scena del tempio è potente, ma non deve sembrare che Sarenrae stia truffando i player. Se usi la pressione mistica, "
    "descrivila come atmosfera sacra, senso di colpa, carisma dell’oracolo. Non come magia cattiva evidente."
)
doc.add_paragraph("Feeling finale:")
doc.add_paragraph(
    "\"In città tutto era troppo facile. Fuori città, il pericolo sembrava aspettarci esattamente nel punto giusto.\""
)

doc.save("Day3_Escort_Required_Official_Transport.docx")
print("Documento creato: Day3_Escort_Required_Official_Transport.docx")