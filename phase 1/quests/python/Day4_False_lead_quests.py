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


def h(doc, text, level=1):
    doc.add_heading(text, level)


def p(doc, text=""):
    doc.add_paragraph(text)


def bullets(doc, items):
    for item in items:
        doc.add_paragraph(item, style="List Bullet")


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    for i, header in enumerate(headers):
        table.rows[0].cells[i].text = header
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value
    return table


# ============================================================
# QUEST 1 - FARINA PROMESSA, FARINA SPARITA
# ============================================================

doc = setup_doc("Giorno 4 – Farina promessa, farina sparita")

h(doc, "Quest Board", 1)
p(doc, "Titolo: Farina promessa, farina sparita")
p(doc, "Emittente: Lartius Vero, panettiere")
p(doc, "Tipo: false_lead")
p(doc, "Ricompensa: paga bassa + pane caldo e pasti")
p(doc, "Durata stimata: 3 ore")
p(doc, "Disponibilità: 2 giorni")

h(doc, "Testo sul biglietto", 1)
p(doc,
    "Cerco aiuto per ritrovare una consegna di farina già pagata e mai arrivata alla mia bottega. "
    "La ricevuta dice che il carico è stato riassegnato, ma nessuno mi ha avvertito e nessuno vuole spiegarmi perché. "
    "Serve qualcuno che venga con me ai magazzini, controlli le carte e mi aiuti a capire dove sia finita la farina. "
    "Posso pagare poco, ma offro pane caldo e pasti per chi mi aiuta."
)

h(doc, "Funzione della quest", 1)
p(doc,
    "Questa quest deve rendere la falsa pista più umana. Il giorno 3 poteva sembrare una quest di carte, registri e priorità commerciali. "
    "Qui invece la conseguenza è concreta: il pane non arriva, la bottega rischia di fermarsi e alcune famiglie del quartiere non potranno comprare cibo a prezzo normale."
)
p(doc,
    "Brutus Verro deve sembrare sempre più colpevole, ma non deve ancora essere smascherato pubblicamente. I player devono trovare ricevute, "
    "riassegnazioni, pressioni e testimonianze che puntano verso i suoi depositi o i suoi intermediari."
)

h(doc, "Ramificazioni dal giorno 3", 1)
add_table(doc,
    ["Situazione precedente", "Effetto sulla quest"],
    [
        (
            "I player hanno completato 'Controllo su consegna non registrata'",
            "Lartius ha già sentito dire che i player hanno guardato registri sospetti e si fida di loro più facilmente. Diplomacy con lui -2 CD."
        ),
        (
            "I player hanno completato 'Verifica discreta su doppia registrazione'",
            "Possono riconoscere subito la stessa compagnia di facciata collegata a Brutus Verro. Investigation su ricevute -2 CD."
        ),
        (
            "I player hanno fatto scandalo nei magazzini",
            "I magazzinieri sono più chiusi. Diplomacy con magazzinieri +2 CD, ma alcuni mercanti indipendenti li riconoscono come gente che non ha paura."
        ),
        (
            "I player hanno spaventato Servius Atranus",
            "Servius non appare, ma un impiegato dice che 'il contabile di Verro oggi non vuole farsi vedere'."
        ),
        (
            "I player hanno ignorato le quest del giorno 3",
            "Questa quest diventa il primo punto di accesso alla falsa pista. Non nominare subito Servius: fai emergere prima il deposito."
        ),
    ]
)

h(doc, "NPC principali", 1)

h(doc, "Lartius Vero", 2)
p(doc,
    "Panettiere non fedele a Varro. Uomo con braccia infarinate, volto buono ma tirato dalla stanchezza, vestiti semplici e mani screpolate. "
    "È arrabbiato, ma non ha abbastanza potere per entrare nei magazzini e pretendere risposte."
)
p(doc,
    "Carattere: onesto, concreto, vicino alla gente comune. Non sta cercando giustizia astratta: vuole farina per lavorare e pane da vendere."
)

h(doc, "Mira, apprendista fornaia", 2)
p(doc,
    "Ragazza giovane, capelli raccolti male, mani ustionate dal forno. Serve per mostrare la pressione quotidiana: la bottega non è un negozio astratto, "
    "ma un posto dove la gente lavora e aspetta farina."
)

h(doc, "Impiegato dei magazzini", 2)
p(doc,
    "Impiegato minore che non vuole essere coinvolto. Può essere corrotto, spaventato o semplicemente stanco. Non conosce il piano, ma sa che alcuni carichi "
    "vengono riassegnati con sorprendente facilità."
)

h(doc, "Fase 1 – La bottega di Lartius", 1)
p(doc,
    "I player trovano Lartius nella sua bottega o al mercato. La quest deve iniziare con odore di pane, forno caldo e scarsità imminente. "
    "Non è ancora carestia piena, ma si sente che qualcosa sta cambiando."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "La bottega di Lartius Vero dovrebbe profumare di pane. E in parte lo fa. Ma sotto l'odore caldo del forno c'è qualcosa di più secco: "
    "scaffali meno pieni, sacchi quasi vuoti, farina raschiata dal fondo di un contenitore. Un bambino aspetta davanti al banco con due monete in mano; "
    "Lartius gli dà una pagnotta più piccola del normale e finge che sia uguale alle altre."
)
p(doc, "Quando vi vede, si pulisce le mani sul grembiule e indica una ricevuta piegata più volte.")
p(doc, "\"Questa dice che la mia farina esiste. Il mio forno dice il contrario.\"")

h(doc, "Dialogo utile", 2)
p(doc, "Se i player chiedono cosa è successo:")
p(doc,
    "\"Ho pagato in anticipo. Non per lusso, per prudenza. La farina doveva arrivare ieri. Oggi mi dicono che è stata riassegnata. "
    "Riassegnata a chi? Per ordine di chi? Nessuno lo sa. O nessuno vuole saperlo.\""
)
p(doc, "Se i player chiedono chi sospetta:")
p(doc,
    "\"Io sospetto chi ha ancora sacchi pieni mentre gli altri raschiano il fondo. Ma se scrivo quel nome su una porta, domani non mi vendono più neanche il sale.\""
)
p(doc, "Se i player offrono di pagare la farina di tasca loro:")
p(doc,
    "\"Vi ringrazio. Davvero. Ma se oggi compro due sacchi e domani me ne spariscono quattro, non avete risolto il problema. Avete solo comprato un giorno.\""
)

h(doc, "Prove iniziali", 2)
add_table(doc,
    ["Prova", "CD", "Risultato"],
    [
        ("Sense Motive", "12", "Lartius è sincero e disperato, non sta usando i player per vendetta personale."),
        ("Profession Merchant / Appraise", "14", "La ricevuta è valida: la farina è stata pagata davvero."),
        ("Knowledge Local", "13", "Lartius è conosciuto come panettiere onesto e non particolarmente politico."),
        ("Perception", "14", "La bottega ha davvero meno farina del necessario: non è una messinscena."),
    ]
)

h(doc, "Fase 2 – Controllo della ricevuta", 1)
p(doc,
    "La ricevuta è il primo indizio. Deve portare a una riassegnazione legale in apparenza, ma sospetta nella sostanza."
)

h(doc, "Dettagli della ricevuta", 2)
add_table(doc,
    ["Elemento", "Prova / CD", "Cosa scoprono"],
    [
        (
            "Firma del magazzino",
            "Investigation CD 14",
            "La firma è autentica, ma è stata aggiunta una nota di riassegnazione successiva."
        ),
        (
            "Nota di riassegnazione",
            "Profession Merchant CD 15",
            "La merce è stata spostata a un 'deposito provvisorio' senza indicare una vera emergenza."
        ),
        (
            "Sigillo secondario",
            "Perception CD 15",
            "Il sigillo non è di Brutus Verro, ma della stessa compagnia di facciata emersa nelle quest del giorno 3."
        ),
        (
            "Data e orario",
            "Investigation CD 16",
            "La riassegnazione è stata fatta dopo che la farina era già destinata alla bottega di Lartius."
        ),
        (
            "Prezzo bloccato",
            "Appraise CD 15",
            "Lartius aveva pagato a prezzo vecchio. Riassegnare quel carico permette a qualcun altro di rivenderlo più caro."
        ),
    ]
)

h(doc, "Fase 3 – Magazzini: la fila dei piccoli", 1)
p(doc,
    "Lartius accompagna i player ai magazzini. Qui si vede la differenza tra piccoli operatori e mercanti protetti. La scena deve essere viva: persone che aspettano, "
    "facchini stanchi, impiegati irritati, voci che rimbalzano."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "Davanti agli uffici dei magazzini non c'è una rivolta, ma c'è qualcosa che le somiglia da lontano: gente in fila, braccia incrociate, ricevute strette in mano, "
    "sguardi duri. Nessuno urla davvero. Urlare qui significa essere segnati come problema. Ma ogni parola è più secca della precedente."
)
p(doc,
    "Un facchino passa con un sacco sulle spalle e non guarda nessuno. Un impiegato ripete per la terza volta che bisogna attendere. Lartius stringe la ricevuta "
    "come se potesse trasformarla in pane con la forza."
)

h(doc, "Rumore casuale", 2)
bullets(doc, [
    "Un uomo in fila continua a contare le stesse sei monete.",
    "Una ruota di carro cigola ogni volta che nessuno la tocca.",
    "Un cane randagio dorme sotto un bancale e ringhia nel sonno.",
    "Un sacco di farro cade e nessuno vuole prendersene la responsabilità.",
    "Una macchia sul muro sembra un simbolo, ma è solo umidità e polvere."
])

h(doc, "Parlare con la fila", 2)
add_table(doc,
    ["Approccio", "Prova", "Risultato"],
    [
        (
            "Raccogliere voci",
            "Diplomacy CD 14",
            "Altri piccoli venditori dicono che anche i loro carichi sono stati riassegnati o rallentati."
        ),
        (
            "Capire il pattern",
            "Sense Motive CD 16",
            "I piccoli mercanti sono arrabbiati; quelli legati a Brutus Verro sono stranamente tranquilli."
        ),
        (
            "Controllare ricevute altrui",
            "Profession Merchant CD 15",
            "Almeno due ricevute hanno la stessa formula di riassegnazione."
        ),
        (
            "Cercare nomi ricorrenti",
            "Investigation CD 17",
            "Compare più volte un deposito collegato a Brutus Verro."
        ),
    ]
)

h(doc, "Fase 4 – L'impiegato e la riassegnazione", 1)
p(doc,
    "L'impiegato non deve sembrare un villain. È una persona sotto pressione, forse ha preso una piccola mazzetta, forse ha solo obbedito a un ordine. "
    "La sua funzione è confermare che il carico è stato spostato verso un deposito collegato a Brutus Verro."
)

h(doc, "Dialogo dell'impiegato", 2)
p(doc, "\"La merce non è sparita. È stata riassegnata. C'è una differenza.\"")
p(doc, "Se Lartius si arrabbia:")
p(doc, "\"Se ogni panettiere che perde un sacco venisse qui a gridare, il porto non scaricherebbe più nulla.\"")
p(doc, "Se i player mostrano prove del giorno 3:")
p(doc, "\"Io non ho scritto quella formula. Io l'ho copiata da un ordine ricevuto. E no, non ricordo da chi. Oggi nessuno ricorda niente.\"")

h(doc, "Approcci possibili", 2)
add_table(doc,
    ["Approccio", "Prova", "Risultato"],
    [
        (
            "Diplomazia",
            "Diplomacy CD 15",
            "L'impiegato ammette che il carico è stato spostato a un deposito privato."
        ),
        (
            "Pressione",
            "Intimidation CD 15",
            "Parla, ma chiama un supervisore dopo la scena."
        ),
        (
            "Corruzione",
            "3-6 mo",
            "Mostra una nota interna con il nome del deposito."
        ),
        (
            "Argomento tecnico",
            "Profession Merchant CD 15",
            "I player dimostrano che la riassegnazione non ha senso commerciale."
        ),
        (
            "Furto della nota",
            "Sleight of Hand CD 17",
            "Ottengono una copia o frammento della nota di riassegnazione."
        ),
    ]
)

h(doc, "Fase 5 – Deposito sbagliato", 1)
p(doc,
    "Il deposito non deve essere il grande covo di Brutus Verro. Deve essere un deposito provvisorio con abbastanza prove da far capire che il carico di Lartius "
    "non è semplicemente sparito. È stato assorbito da una rete più ampia."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "Il deposito indicato non ha nulla di memorabile: porta scura, serratura comune, odore di farina e legno secco. Proprio per questo sembra peggio. "
    "Non è una tana criminale. È una stanza normale, usata per fare una cosa sporca con la faccia pulita."
)

h(doc, "Indizi nel deposito", 2)
add_table(doc,
    ["Indizio", "Prova / CD", "Risultato"],
    [
        (
            "Sacchi di farina marcati",
            "Perception CD 13",
            "Alcuni sacchi hanno segni compatibili con la consegna di Lartius."
        ),
        (
            "Quantità maggiore del dichiarato",
            "Profession Merchant CD 15",
            "Il deposito contiene più farina di quanto indicato nella nota."
        ),
        (
            "Lista di riassegnazioni",
            "Investigation CD 17",
            "Lartius non è l'unico: altri piccoli venditori sono stati colpiti."
        ),
        (
            "Nome di Brutus Verro",
            "Investigation CD 18",
            "Il nome non appare come proprietario diretto, ma come destinatario finale tramite intermediario."
        ),
        (
            "Prezzi corretti a mano",
            "Appraise CD 16",
            "I prezzi sono stati aggiornati verso l'alto dopo la riassegnazione."
        ),
    ]
)

h(doc, "Possibile complicazione – Braccianti pagati", 1)
p(doc,
    "Se i player entrano senza permesso, fanno troppo rumore o provano a portare via sacchi, arrivano due o tre braccianti pagati da un intermediario di Brutus Verro. "
    "Non devono essere uomini di Aulus. Sono lavoratori duri, poveri, pagati per fare paura."
)

p(doc, "Bracciante:")
p(doc, "\"La farina non è vostra. La porta nemmeno. Uscite prima che qualcuno decida di chiudervi dentro.\"")

h(doc, "Gestione", 2)
bullets(doc, [
    "Diplomacy CD 15: i braccianti esitano, soprattutto se Lartius parla di famiglie e pane.",
    "Intimidation CD 16: si tirano indietro, ma avvisano chi li paga.",
    "Bluff CD 16: i player fingono di essere autorizzati dalla Gilda.",
    "Fight possibile ma evitabile. Se parte, deve essere breve e non letale.",
    "Se i player feriscono gravemente i braccianti, Marcia potrebbe disapprovare se lo scopre."
])

h(doc, "Fase 6 – Conclusione alla bottega", 1)
p(doc,
    "La conclusione deve riportare la quest al suo cuore: non le carte, ma il pane. Lartius può recuperare parte della farina o almeno ottenere una prova utile. "
    "Se i player fanno bene, lui paga poco ma offre pane e pasti veri."
)

h(doc, "Esiti", 2)
add_table(doc,
    ["Esito", "Risultato"],
    [
        (
            "Farina recuperata",
            "Lartius paga quanto può e offre pasti. I player guadagnano reputazione tra panettieri e piccoli venditori."
        ),
        (
            "Prove recuperate, farina no",
            "Lartius è amareggiato ma grato. La prova sarà utile contro Brutus Verro nei giorni 5-6."
        ),
        (
            "Solo sospetti",
            "Lartius paga poco o in pane. La falsa pista resta viva ma debole."
        ),
        (
            "Scena violenta",
            "La ricompensa può essere ridotta. I magazzini diventano più ostili ai player."
        ),
    ]
)

h(doc, "Quest nuove sbloccabili", 1)
add_table(doc,
    ["Condizione", "Quest sbloccata"],
    [
        (
            "I player trovano la lista di riassegnazioni",
            "Giorno 5: Deposito da ispezionare - presenza neutrale richiesta"
        ),
        (
            "I player parlano bene con Lartius e aiutano famiglie colpite",
            "Giorno 5: Pane comprato due volte, da Marcia"
        ),
        (
            "I player spaventano un impiegato o rubano carte",
            "Giorno 6: Protezione per testimonianza riservata, da Servius Atranus"
        ),
    ]
)

h(doc, "DM Notes", 1)
p(doc,
    "Questa quest deve far sembrare Brutus Verro sempre più centrale. Non far comparire Varro, Cassian o Aulus. Se i player chiedono chi guadagna da tutto questo, "
    "la risposta superficiale è Brutus. La risposta vera arriverà più avanti."
)

doc.save("Giorno_4_Farina_promessa_farina_sparita.docx")


# ============================================================
# QUEST 2 - GUARDIE RICHIESTE PER TRASPORTO BREVE
# ============================================================

doc = setup_doc("Giorno 4 – Guardie richieste per trasporto breve")

h(doc, "Quest Board", 1)
p(doc, "Titolo: Guardie richieste per trasporto breve")
p(doc, "Emittente: Borin Martelferro")
p(doc, "Tipo: false_lead")
p(doc, "Ricompensa: paga media + piccolo sconto futuro")
p(doc, "Durata stimata: 4 ore")
p(doc, "Disponibilità: 1 giorno")

h(doc, "Testo sul biglietto", 1)
p(doc,
    "Richiesta scorta per trasporto breve di materiali da lavoro. Il percorso passa vicino a depositi dove ultimamente girano facce poco raccomandabili. "
    "Non cerco eroi, cerco gente che sappia tenere gli occhi aperti e le mani pronte. Il carico deve arrivare intero e senza deviazioni. "
    "Pagamento alla consegna. Sconto futuro per chi lavora bene."
)

h(doc, "Funzione della quest", 1)
p(doc,
    "Questa quest serve a dare alla falsa pista una componente fisica: non solo carte, ma anche pressione sul territorio. Alcuni braccianti e facchini pagati da "
    "intermediari di Brutus Verro cercano di deviare o intimidire trasporti indipendenti. Non devono sembrare uomini di Aulus: sono lavoratori corrotti o disperati, "
    "non criminali organizzati."
)
p(doc,
    "Il tono deve essere da scorta urbana breve, con tensione, possibili imboscate leggere e opportunità di capire che alcuni depositi sono diventati zone di controllo informale."
)

h(doc, "Ramificazioni dal giorno 3 e dalla quest di Lartius", 1)
add_table(doc,
    ["Condizione precedente", "Effetto"],
    [
        (
            "I player hanno già collegato un deposito a Brutus Verro",
            "Borin nomina quel deposito o dice che il suo percorso passa vicino a quella stessa zona."
        ),
        (
            "I player hanno fatto casino nei magazzini",
            "I braccianti li riconoscono e sono più aggressivi. Intimidation contro di loro -2 CD, Diplomacy +2 CD."
        ),
        (
            "I player hanno aiutato Lartius",
            "Borin è più disposto a fidarsi e offre lo sconto senza dover essere convinto."
        ),
        (
            "I player non hanno seguito la falsa pista",
            "La quest introduce per la prima volta la zona dei depositi di Brutus tramite tensione fisica."
        ),
    ]
)

h(doc, "NPC principali", 1)

h(doc, "Borin Martelferro", 2)
p(doc,
    "Ferramenta nano indipendente, non fedele a Varro. Robusto, barba intrecciata, mani enormi, grembiule da lavoro, sguardo duro e diretto. "
    "È brusco, ma affidabile. Non ama dover chiedere aiuto, e si vede."
)
p(doc, "Carattere: orgoglioso, pratico, diretto. Paga quello che promette e odia essere preso in giro.")

h(doc, "Doria", 2)
p(doc,
    "Conducente del carro. Donna del ceto medio-basso, capelli raccolti, occhi stanchi, braccia forti. Non è una combattente, ma non è fragile. "
    "Serve per dare una voce al trasporto e per far reagire il carro alla tensione."
)

h(doc, "Braccianti pagati", 2)
p(doc,
    "Due o tre uomini robusti, vestiti come lavoratori, non come banditi. Sono stati pagati per rallentare, deviare o spaventare il carico. "
    "Non sanno molto: solo che alcuni depositi non devono essere disturbati e che Borin deve imparare a 'non passare da certe strade'."
)

h(doc, "Fase 1 – Alla ferramenta di Borin", 1)
p(doc,
    "La quest parte dalla bottega di Borin. La scena deve mostrare un artigiano sotto pressione, ma ancora orgoglioso. Non vuole protezione per paura: "
    "la vuole perché qualcuno sta iniziando a trasformare le strade in proprietà private."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "La ferramenta di Borin è calda, rumorosa e troppo ordinata per essere davvero tranquilla. Armi, chiodi, ferri, cerniere e strumenti pendono da pareti annerite. "
    "Il nano non vi saluta subito: finisce di martellare un pezzo di metallo, lo immerge nell'acqua e solo quando il vapore si alza vi guarda."
)
p(doc, "\"Ho un carro da far passare per tre strade, non per tre regni. Eppure pare che ormai anche una strada abbia bisogno di un permesso non scritto.\"")

h(doc, "Dialogo utile", 2)
p(doc, "Se i player chiedono cosa trasporta:")
p(doc,
    "\"Materiali da lavoro. Ferri, cerniere, lame grezze, pezzi per serrature, qualche attrezzo. Roba che serve a chi lavora, non a chi fa teatro.\""
)
p(doc, "Se chiedono chi lo minaccia:")
p(doc,
    "\"Non si presentano con stemmi. Si presentano con spalle larghe e frasi corte. Dicono che certi passaggi sono complicati. Io dico che la strada è strada.\""
)
p(doc, "Se chiedono perché non chiama le guardie:")
p(doc,
    "\"Per farmi chiedere tre moduli, due testimoni e una tassa? No. Mi bastano occhi buoni e mani ferme.\""
)

h(doc, "Prove iniziali", 2)
add_table(doc,
    ["Prova", "CD", "Risultato"],
    [
        ("Sense Motive", "12", "Borin è arrabbiato ma sincero."),
        ("Knowledge Local", "14", "La strada scelta passa vicino a depositi collegati a Brutus Verro o suoi intermediari."),
        ("Appraise / Craft", "13", "Il carico è reale e utile, non una copertura criminale."),
        ("Perception", "15", "Borin tiene una balestra carica sotto il banco, segno che si aspetta problemi."),
    ]
)

h(doc, "Fase 2 – Preparare il trasporto", 1)
p(doc,
    "I player possono controllare il carico, scegliere la formazione, parlare con Doria e decidere se passare dalla strada più breve o da una deviazione."
)

h(doc, "Scelte di percorso", 2)
add_table(doc,
    ["Percorso", "Vantaggio", "Rischio"],
    [
        (
            "Strada breve vicino ai depositi",
            "Risparmiano tempo e rispettano il piano di Borin.",
            "Probabile confronto con braccianti pagati."
        ),
        (
            "Deviazione per mercato",
            "Più testimoni, meno rischio di aggressione diretta.",
            "Più folla, più possibilità di borseggio o blocchi."
        ),
        (
            "Strada secondaria stretta",
            "Meno occhi addosso.",
            "Se avviene un agguato, c'è meno spazio per manovrare."
        ),
    ]
)

h(doc, "Prove di preparazione", 2)
add_table(doc,
    ["Azione", "Prova", "Risultato"],
    [
        (
            "Controllare il carro",
            "Perception CD 14",
            "Notano che una ruota è stata allentata leggermente durante la notte."
        ),
        (
            "Riparare/preparare il carro",
            "Craft CD 14",
            "Evitano che la ruota dia problemi durante il confronto."
        ),
        (
            "Organizzare formazione",
            "Knowledge Tactics o Perception CD 15",
            "Ottengono vantaggio narrativo se parte un fight o un blocco."
        ),
        (
            "Parlare con Doria",
            "Diplomacy CD 13",
            "Doria avvisa che la strada dei depositi è diventata 'stranamente stretta' negli ultimi giorni."
        ),
    ]
)

h(doc, "Fase 3 – Il tragitto", 1)
p(doc,
    "Durante il tragitto, mostra la città che continua a funzionare ma con attrito crescente. Non è ancora caos aperto, ma ogni passaggio sembra più complicato del necessario."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "Il carro avanza lentamente tra pietre sconnesse, facchini, animali nervosi e gente che si sposta solo all'ultimo momento. Doria tiene le redini corte. "
    "Borin cammina accanto al carico, una mano vicino al martello. Sopra le ruote, il ferro batte piano contro il legno, come una piccola campana stonata."
)

h(doc, "Rumore casuale", 2)
bullets(doc, [
    "Una gallina scappa da una cesta e attraversa la strada davanti al carro.",
    "Un bambino ride perché ha disegnato baffi su una statua minore.",
    "Un vecchio urla contro una finestra chiusa, ma nessuno risponde.",
    "Una corda appesa tra due edifici gocciola acqua sporca.",
    "Un gatto nero segue il carro per due strade e poi sparisce senza motivo."
])

h(doc, "Fase 4 – Il blocco vicino ai depositi", 1)
p(doc,
    "Due o tre braccianti pagati bloccano la strada. Non estraggono subito armi. Cercano di far deviare il carro con la scusa di lavori, controlli o pericolo. "
    "Devono sembrare abbastanza sospetti da creare tensione, ma non abbastanza organizzati da ricordare Aulus."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "Davanti a uno dei depositi, tre uomini stanno spostando casse vuote con molta lentezza e poca convinzione. Uno di loro alza una mano quando il carro si avvicina. "
    "Non ha uniforme, non ha stemma, non ha autorità. Ha solo spalle larghe e il tono di chi è stato pagato per non spostarsi."
)
p(doc, "\"Strada chiusa. Passate da dietro.\"")

h(doc, "Dialoghi dei braccianti", 2)
p(doc, "Se i player chiedono chi l'ha chiusa:")
p(doc, "\"Gente che lavora. Voi provateci, ogni tanto.\"")
p(doc, "Se chiedono un ordine scritto:")
p(doc, "\"La strada non legge.\"")
p(doc, "Se Borin si arrabbia:")
p(doc, "\"Nano, il ferro lo vendi. Le strade no.\"")
p(doc, "Se i player nominano Brutus Verro:")
p(doc, "\"Non so chi vi ha insegnato quel nome, ma vi conviene scordarlo in fretta.\"")

h(doc, "Gestione del blocco", 2)
add_table(doc,
    ["Approccio", "Prova", "Risultato"],
    [
        (
            "Diplomazia",
            "Diplomacy CD 16",
            "I braccianti si spostano dopo aver ottenuto promessa di non creare problemi, ma qualcuno corre ad avvisare il deposito."
        ),
        (
            "Intimidazione",
            "Intimidation CD 15",
            "Si spostano, ma ricordano i player. Se li incontrano dopo, saranno ostili."
        ),
        (
            "Bluff autorità della Gilda",
            "Bluff CD 16",
            "Credono che Borin abbia mandato formale e lasciano passare."
        ),
        (
            "Aggirare il blocco",
            "Handle Animal / Drive CD 14",
            "Il carro passa stretto, ma rischia danni se la ruota non è stata controllata."
        ),
        (
            "Attaccare",
            "Nessuna prova",
            "Parte un fight breve con 2-3 braccianti. Non usare tattiche criminali raffinate."
        ),
    ]
)

h(doc, "Fase 5 – Se parte il fight", 1)
p(doc,
    "Il fight deve essere breve e sporco. I braccianti usano mazze, coltelli da lavoro, leve, casse rovesciate. Non combattono fino alla morte: se uno cade o se capiscono "
    "che non vale la paga, provano a fuggire."
)

h(doc, "Tattiche dei braccianti", 2)
bullets(doc, [
    "Provano a rovesciare una cassa davanti al carro.",
    "Uno cerca di tagliare una cinghia o danneggiare una ruota.",
    "Uno minaccia Doria per costringere il carro a fermarsi.",
    "Se feriti seriamente, si ritirano.",
    "Se catturati, sanno solo che un uomo di Brutus Verro li ha pagati tramite intermediario."
])

h(doc, "Interrogatorio dopo il fight", 2)
add_table(doc,
    ["Prova", "CD", "Risultato"],
    [
        ("Intimidation", "14", "Ammettono che sono stati pagati per far deviare il carro."),
        ("Diplomacy", "16", "Dicono che non volevano ferire nessuno, solo impedire il passaggio."),
        ("Sense Motive", "15", "Non mentono quando dicono di non conoscere Aulus o Varro."),
        ("Perception", "15", "Uno ha una moneta o ricevuta proveniente da un deposito collegato a Brutus Verro."),
    ]
)

h(doc, "Fase 6 – Consegna e conclusione", 1)
p(doc,
    "Se il carico arriva intero, Borin paga. Se i player hanno gestito bene la situazione, offre anche uno sconto futuro su armi, armature o strumenti. "
    "Se hanno usato violenza inutile o lasciato danneggiare il carico, paga meno."
)

h(doc, "Dialogo finale di Borin", 2)
p(doc, "Successo pulito:")
p(doc, "\"Bene. Il ferro è arrivato, io sono intero, il carro pure. Raro giorno fortunato. Venite da me quando vi serve roba seria.\"")
p(doc, "Se c'è stato fight:")
p(doc, "\"Non amo pagare gente per fare rumore. Ma almeno il rumore l'avete fatto nella direzione giusta.\"")
p(doc, "Se il carico è danneggiato:")
p(doc, "\"Mi avete portato metà lavoro e il doppio dei problemi. Vi pago metà. E già sto facendo il gentile.\"")

h(doc, "Esiti", 2)
add_table(doc,
    ["Esito", "Risultato"],
    [
        (
            "Carico integro, conflitto evitato",
            "Paga piena + sconto futuro. Borin rispetta i player."
        ),
        (
            "Carico integro, fight contenuto",
            "Paga piena o quasi. Borin accetta che fosse necessario."
        ),
        (
            "Carico danneggiato",
            "Pagamento ridotto. Borin resta disponibile, ma meno favorevole."
        ),
        (
            "Braccianti catturati",
            "I player ottengono un collegamento indiretto a Brutus Verro."
        ),
        (
            "Violenza eccessiva",
            "Borin paga meno e Marcia potrebbe reagire male se la voce arriva nei bassifondi."
        ),
    ]
)

h(doc, "Quest nuove sbloccabili", 1)
add_table(doc,
    ["Condizione", "Quest sbloccata"],
    [
        (
            "I player catturano un bracciante e ottengono il nome del deposito",
            "Giorno 5: Deposito da ispezionare - presenza neutrale richiesta"
        ),
        (
            "I player evitano il fight e convincono i braccianti a parlare",
            "Giorno 6: Protezione per testimonianza riservata può avere Servius già più spaventato."
        ),
        (
            "Il carico viene danneggiato o rubato",
            "Quest opzionale: Attrezzi e ferri da recuperare, postabile giorno 5 o 6."
        ),
    ]
)

h(doc, "DM Notes", 1)
p(doc,
    "Questa quest deve differenziarsi da Aulus. I braccianti non sono criminali professionisti: sono uomini pagati, poveri o corrotti, disposti a fare pressione "
    "per conto di qualcuno più ricco. Questo mantiene Brutus Verro come falsa pista commerciale, senza anticipare troppo la rete violenta."
)

doc.save("Giorno_4_Guardie_richieste_per_trasporto_breve.docx")


# ============================================================
# QUEST OPZIONALE RAMIFICATA - RICEVUTE SPORCHE
# ============================================================

doc = setup_doc("Giorno 4 – Quest ramificata opzionale: Ricevute sporche")

h(doc, "Quest Board / Attivazione", 1)
p(doc, "Titolo: Ricevute sporche")
p(doc, "Emittente: Mercante minore anonimo oppure impiegato spaventato")
p(doc, "Tipo: false_lead / branch")
p(doc, "Ricompensa: bassa, oppure informazione")
p(doc, "Durata stimata: 2 ore")
p(doc, "Disponibilità: 1 giorno")
p(doc,
    "Questa quest non deve apparire sempre. Usala solo se i player, nel giorno 3, hanno recuperato documenti, spaventato Servius, fatto domande pesanti nei magazzini "
    "o creato abbastanza rumore da far muovere qualcuno che teme di essere sacrificato."
)

h(doc, "Testo sul biglietto", 1)
p(doc,
    "Ho visto nomi scritti due volte e merci sparire tre volte. Non voglio parlare con la Gilda e non voglio parlare con le guardie. "
    "Cerco qualcuno che sappia leggere una ricevuta, tenere la bocca chiusa e accompagnarmi in un posto sicuro. Pagamento modesto. "
    "Le carte valgono più delle monete."
)

h(doc, "Funzione della quest", 1)
p(doc,
    "Questa è una quest ponte. Serve se i player hanno già mostrato interesse per i registri e tu vuoi dare loro un modo extra per ottenere prove contro Brutus Verro. "
    "Non deve sostituire le quest principali del giorno 4: deve esistere come conseguenza del comportamento dei player."
)

h(doc, "Possibile emittente", 1)
add_table(doc,
    ["Emittente", "Quando usarlo", "Tono"],
    [
        (
            "Impiegato spaventato",
            "Se i player hanno fatto molte domande nei magazzini",
            "Vile, ansioso, vuole solo non finire nei guai."
        ),
        (
            "Mercante minore anonimo",
            "Se i player hanno aiutato Vibius o Bobbins",
            "Arrabbiato, ma non abbastanza coraggioso da esporsi."
        ),
        (
            "Facchino testimone",
            "Se i player hanno osservato carichi o inseguito facchini",
            "Povero, pratico, vuole soldi subito."
        ),
    ]
)

h(doc, "Fase 1 – Incontro discreto", 1)
p(doc,
    "L'incontro avviene in un luogo di passaggio: vicolo dietro una bottega, retro del mercato, taverna minore, portico vicino ai magazzini. "
    "L'NPC non vuole restare a lungo."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "La persona che vi aspetta continua a guardare oltre le vostre spalle. Tiene una piccola custodia di cuoio sotto il mantello e la stringe così forte "
    "che le nocche diventano bianche. Quando vi avvicinate, non vi saluta. Vi misura."
)
p(doc, "\"Se siete qui per fare gli eroi, me ne vado. Se siete qui per leggere, ascoltare e non urlare, allora forse parliamo.\"")

h(doc, "Fase 2 – Le ricevute", 1)
p(doc,
    "Le ricevute mostrano piccole riassegnazioni, carichi trattenuti e depositi provvisori. Non sono prove complete, ma fanno massa con gli indizi delle altre quest."
)

add_table(doc,
    ["Indizio", "Prova / CD", "Risultato"],
    [
        (
            "Tre ricevute con stessa formula",
            "Investigation CD 14",
            "La stessa dicitura di riassegnazione appare su merci diverse."
        ),
        (
            "Nome cancellato",
            "Perception CD 15",
            "Sotto una raschiatura si intravede parte del nome Verro o della compagnia di facciata."
        ),
        (
            "Prezzi corretti",
            "Appraise CD 15",
            "Le merci sono state rivalutate verso l'alto dopo il passaggio di deposito."
        ),
        (
            "Firma di Servius",
            "Investigation CD 16",
            "Una delle ricevute è stata copiata o validata da Servius Atranus."
        ),
    ]
)

h(doc, "Fase 3 – Qualcuno segue l'incontro", 1)
p(doc,
    "Questa quest deve avere tensione breve. Non serve un fight obbligatorio. Può bastare un pedinatore, una figura all'angolo o un facchino che riconosce l'emittente."
)

add_table(doc,
    ["Evento", "Prova", "Risultato"],
    [
        (
            "Pedinatore nei pressi",
            "Perception CD 16",
            "I player notano un uomo che finge di comprare frutta secca ma guarda sempre verso di loro."
        ),
        (
            "Seminare il pedinatore",
            "Stealth o Knowledge Local CD 15",
            "Riescono a spostarsi senza essere seguiti."
        ),
        (
            "Bloccarlo",
            "Intimidation CD 15",
            "Ammette di essere stato pagato per vedere chi incontrava l'emittente."
        ),
        (
            "Pedinatore scappa",
            "Acrobatics / Athletics CD 15",
            "I player possono inseguirlo per ottenere un collegamento a un deposito."
        ),
    ]
)

h(doc, "Esiti", 1)
add_table(doc,
    ["Esito", "Risultato"],
    [
        (
            "Ricevute ottenute senza rumore",
            "I player hanno un bonus narrativo o -2 CD nella quest del giorno 5 sul deposito."
        ),
        (
            "Pedinatore catturato",
            "Ottengono un nome intermedio collegato a Brutus Verro."
        ),
        (
            "Emittente spaventato",
            "Parla meno, ma lascia comunque una ricevuta incompleta."
        ),
        (
            "Scena rumorosa",
            "Brutus Verro viene avvisato che qualcuno sta raccogliendo carte."
        ),
    ]
)

h(doc, "DM Notes", 1)
p(doc,
    "Usa questa quest solo se serve dare ai player una conseguenza del loro stile investigativo. Se hanno ignorato la falsa pista, non forzarla. "
    "Se invece si stanno muovendo bene, questa quest li premia con prove aggiuntive senza anticipare troppo il confronto pubblico."
)

doc.save("Giorno_4_Ricevute_sporche_Quest_Ramificata.docx")

print("Documenti creati:")
print("- Giorno_4_Farina_promessa_farina_sparita.docx")
print("- Giorno_4_Guardie_richieste_per_trasporto_breve.docx")
print("- Giorno_4_Ricevute_sporche_Quest_Ramificata.docx")