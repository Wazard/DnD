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
# QUEST 1 - CONTROLLO SU CONSEGNA NON REGISTRATA
# ============================================================

doc = setup_doc("Giorno 3 – Controllo su consegna non registrata")

h(doc, "Quest Board", 1)
p(doc, "Titolo: Controllo su consegna non registrata")
p(doc, "Emittente: Vibius Ennio, mercante di alimenti e materiali da cucina")
p(doc, "Tipo: false_lead")
p(doc, "Ricompensa: paga bassa-media")
p(doc, "Durata stimata: 3 ore")
p(doc, "Disponibilità: 2 giorni")

h(doc, "Testo sul biglietto", 1)
p(doc,
    "Si cercano persone esterne alla Gilda per assistere a una verifica discreta presso i magazzini. "
    "Un carico regolarmente pagato risulta entrato senza passare dalla normale registrazione di fila. "
    "Il lavoro consiste nel seguire il sottoscritto presso gli uffici di carico, confermare la presenza della merce "
    "e testimoniare eventuali irregolarità senza creare disordine pubblico."
)

h(doc, "Funzione della quest", 1)
p(doc,
    "Questa quest introduce la falsa pista di Brutus Verro. Deve far pensare ai player che un mercante medio-alto stia manipolando "
    "carichi e priorità per arricchirsi durante la crisi. La pista è falsa solo in parte: Brutus Verro è davvero colpevole di accumulo, "
    "falsificazione e favoritismi, ma non è il regista del collasso economico. La quest deve sembrare amministrativa, commerciale e "
    "fastidiosamente plausibile."
)
p(doc,
    "Il punto non è dimostrare subito che Brutus Verro è il cattivo. Il punto è farlo apparire come un uomo che ha qualcosa da nascondere, "
    "abbastanza sporco da attirare l'attenzione dei player, ma ancora troppo piccolo per spiegare tutto."
)

h(doc, "NPC principali", 1)

h(doc, "Vibius Ennio", 2)
p(doc,
    "Mercante di alimenti e materiali da cucina, non fedele a Varro. È largo, pratico, con mani da cuoco e mercante, grembiule spesso macchiato "
    "e volto stanco. Non è un rivoluzionario: vuole solo che la merce pagata arrivi dove deve arrivare."
)
p(doc, "Carattere: preoccupato, diretto, non eroico. Parla perché ha paura di perdere denaro e reputazione, non perché voglia scoperchiare una cospirazione.")

h(doc, "Titus Falco", 2)
p(doc,
    "Magazziniere fedele alla rete di Varro. Robusto, pelle segnata dal lavoro, mani forti, tunica impolverata. In questa quest non deve sembrare "
    "subito un nemico, ma uno che sa come funzionano i magazzini e non ama domande esterne."
)

h(doc, "Brutus Verro", 2)
p(doc,
    "Mercante di grano e falsa pista principale. Non appare per forza di persona in questa quest, ma il suo nome o quello di una sua compagnia "
    "di facciata deve emergere nei registri. È colpevole di favoritismi e accumulo di scorte, ma non conosce il piano completo di Gaius Varro."
)

h(doc, "Fase 1 – Presa in carico al mercato", 1)
p(doc,
    "I player trovano Vibius Ennio vicino al mercato o al Veliero, a seconda di dove raccolgono la quest. Vibius è nervoso ma cerca di restare educato. "
    "Non vuole fare accuse pubbliche perché teme che la Gilda possa isolarlo o che i magazzini smettano di lavorare con lui."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "Vibius Ennio vi aspetta con una tavoletta cerata stretta contro il petto. Ha il grembiule macchiato di farina, olio e qualcosa che sembra salsa secca. "
    "Vi guarda come se stesse decidendo se fidarsi di voi o scappare prima ancora di cominciare. Dietro di lui, il mercato continua a gridare prezzi, "
    "lamentele e promesse. Lui invece parla piano."
)
p(doc, "\"Non voglio accusare nessuno. Voglio solo che qualcuno guardi le carte con me e mi dica che non sono diventato pazzo.\"")

h(doc, "Dialogo utile", 2)
p(doc, "Se i player chiedono cosa è successo:")
p(doc,
    "\"Un carico di grano è entrato. Questo lo so. Ho visto i facchini. Ma non è passato dalla fila normale. Non è stato segnato dove doveva. "
    "E quando ho chiesto, mi hanno detto che forse avevo capito male. Io non capisco male le merci che pago.\""
)
p(doc, "Se i player chiedono chi sospetta:")
p(doc,
    "\"Non scriverei un nome su un biglietto. Non sono stupido. Ma ci sono mercanti che, in questi giorni, sembrano trovare porte aperte dove gli altri trovano muri.\""
)
p(doc, "Se i player lo accusano di voler colpire un rivale:")
p(doc,
    "\"Certo che è un rivale. Siamo mercanti, non monaci. Ma se il rivale bara e io no, allora non è rivalità. È un funerale lento.\""
)

h(doc, "Prove", 2)
add_table(doc,
    ["Prova", "CD", "Risultato"],
    [
        ("Sense Motive", "13", "Vibius è nervoso ma sincero: non sta inventando il problema."),
        ("Profession Merchant / Appraise", "14", "La sua lamentela ha senso commerciale: un carico entrato fuori fila danneggia chi aspettava consegna regolare."),
        ("Knowledge Local", "15", "Vibius è noto come mercante irritabile ma non come bugiardo seriale."),
    ]
)

h(doc, "Fase 2 – Ufficio di carico dei magazzini", 1)
p(doc,
    "Vibius accompagna i player verso il distretto dei magazzini. L'ufficio di carico è una stanza bassa, piena di tavolette cerate, corde, sigilli, "
    "odori di grano e sudore. Qui lavorano magazzinieri che non vogliono essere coinvolti."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "L'ufficio dei carichi non sembra un luogo dove si decide il destino della città. Sembra una stanza troppo piccola piena di uomini stanchi, "
    "tavolette cerate, corde arrotolate e sigilli bruciati nel legno. Eppure ogni cassa che entra, ogni sacco che esce, ogni firma fatta in fretta "
    "ha il peso di una piccola sentenza."
)

h(doc, "Rumore casuale", 2)
bullets(doc, [
    "Un facchino bestemmia perché una corda gli ha bruciato il palmo.",
    "Una mosca cade dentro un calamaio e nessuno se ne accorge.",
    "Un sacco di lenticchie ha un piccolo buco e lascia una scia inutile sul pavimento.",
    "Un vecchio chiodo arrugginito sporge da una trave, ma non nasconde nulla.",
    "Due magazzinieri litigano su chi abbia spostato una sedia."
])

h(doc, "Fase 3 – Controllare i registri", 1)
p(doc,
    "I player devono verificare il registro di ingresso. I dati non devono gridare 'cospirazione'. Devono apparire come discrepanze amministrative: "
    "orari non allineati, una riga corretta in un secondo momento, un sigillo diverso, una nota troppo pulita."
)

h(doc, "Indizi principali", 2)
add_table(doc,
    ["Indizio", "Prova / CD", "Cosa scoprono"],
    [
        (
            "Riga aggiunta dopo",
            "Investigation CD 14",
            "Una riga relativa al carico è stata aggiunta dopo le altre: l'inchiostro è simile, ma la pressione della mano è diversa."
        ),
        (
            "Fila saltata",
            "Profession Merchant CD 15",
            "Il carico è stato registrato come se avesse priorità di consegna, ma non c'è motivo commerciale evidente."
        ),
        (
            "Sigillo non coerente",
            "Perception CD 15",
            "Il sigillo usato non appartiene direttamente a Brutus Verro, ma a una piccola compagnia collegata ai suoi depositi."
        ),
        (
            "Magazziniere evasivo",
            "Sense Motive CD 16",
            "Il magazziniere non sta mentendo su tutto, ma sta evitando di dire chi ha autorizzato la priorità."
        ),
        (
            "Nome della compagnia di facciata",
            "Investigation CD 17",
            "La compagnia indicata è formalmente separata, ma lavora quasi solo con Brutus Verro."
        ),
    ]
)

h(doc, "Fase 4 – Confronto con i magazzinieri", 1)
p(doc,
    "I magazzinieri non devono cedere subito. Alcuni sono corrotti, altri solo stanchi. La scena deve permettere ai player di ottenere informazioni con diplomazia, "
    "pressione, osservazione o piccoli furti."
)

h(doc, "Possibili approcci", 2)
add_table(doc,
    ["Approccio", "Prova", "Risultato"],
    [
        (
            "Diplomazia calma",
            "Diplomacy CD 15",
            "Un magazziniere ammette che certi carichi ricevono istruzioni superiori e non vengono messi in fila."
        ),
        (
            "Pressione diretta",
            "Intimidation CD 15",
            "Il magazziniere parla, ma avvisa Titus Falco appena può."
        ),
        (
            "Corruzione leggera",
            "2-5 mo o Diplomacy CD 13",
            "Un facchino dice che il carico era destinato a un deposito legato a Brutus Verro."
        ),
        (
            "Furto di una nota",
            "Sleight of Hand CD 17",
            "I player ottengono una ricevuta parziale con il nome della compagnia di facciata."
        ),
        (
            "Osservazione silenziosa",
            "Perception CD 16",
            "Notano che Titus Falco viene avvertito prima che la discussione finisca."
        ),
    ]
)

h(doc, "Possibile complicazione – Titus Falco arriva", 1)
p(doc,
    "Se i player fanno troppo rumore, minacciano apertamente o cercano di portare via documenti senza discrezione, Titus Falco arriva con due facchini. "
    "Non deve attaccare subito. Deve provare a chiudere la situazione."
)

p(doc, "Titus Falco:")
p(doc, "\"I registri della Gilda non sono spettacolo per stranieri annoiati.\"")
p(doc, "\"Se Vibius ha un problema, può presentarlo per iscritto come tutti gli altri.\"")
p(doc, "\"E voi potete continuare a respirare fuori dai miei magazzini, che è un posto comodo per respirare.\"")

h(doc, "Gestione del conflitto", 2)
bullets(doc, [
    "Se i player restano calmi, Titus li lascia andare ma li ricorda.",
    "Se lo provocano, può farli cacciare dai magazzini.",
    "Se lo attaccano, parte un fight breve con facchini e magazzinieri, ma questo peggiora la loro reputazione.",
    "Se presentano prove concrete, Titus si irrigidisce e dice che porterà la questione alla Gilda."
])

h(doc, "Fase 5 – Conclusione", 1)
p(doc,
    "La quest si conclude quando i player riportano a Vibius almeno un fatto verificabile: carico entrato fuori fila, compagnia di facciata, priorità non giustificata "
    "o magazzinieri che evitano di parlare. Non devono ancora incastrare Brutus Verro pubblicamente. Devono solo arrivare a sospettarlo."
)

h(doc, "Esiti", 2)
add_table(doc,
    ["Esito", "Risultato"],
    [
        (
            "Successo discreto",
            "Vibius paga interamente. I player ottengono il nome della compagnia collegata a Brutus Verro."
        ),
        (
            "Successo rumoroso",
            "Vibius paga, ma la ricompensa può essere ridotta. Lucius o Titus vengono informati del coinvolgimento dei player."
        ),
        (
            "Fallimento parziale",
            "I player non trovano prove, ma capiscono che i magazzinieri hanno paura o stanno coprendo qualcuno."
        ),
        (
            "Conflitto aperto",
            "La quest si chiude male. Vibius è spaventato, la Gilda diventa più ostile e Brutus Verro si prepara a negare tutto."
        ),
    ]
)

h(doc, "Indizi da non dare ancora", 1)
bullets(doc, [
    "Non collegare Brutus Verro direttamente a Gaius Varro.",
    "Non nominare Aulus.",
    "Non far emergere Cassian in modo diretto.",
    "Non rivelare il piano politico più grande.",
    "Non far sembrare questa quest risolutiva."
])

h(doc, "DM Notes", 1)
p(doc,
    "Questa quest deve far nascere una domanda: 'Perché alcuni carichi passano prima di altri?' La risposta apparente è Brutus Verro. "
    "La risposta vera è più grande, ma non deve ancora emergere. Se i player sospettano Brutus, la quest ha funzionato. Se pensano di aver trovato il responsabile finale, ancora meglio: "
    "la falsa pista sarà più forte quando la crisi continuerà anche dopo il suo eventuale incastro."
)

doc.save("Giorno_3_Controllo_su_consegna_non_registrata.docx")


# ============================================================
# QUEST 2 - VERIFICA DISCRETA SU DOPPIA REGISTRAZIONE
# ============================================================

doc = setup_doc("Giorno 3 – Verifica discreta su doppia registrazione")

h(doc, "Quest Board", 1)
p(doc, "Titolo: Verifica discreta su doppia registrazione")
p(doc, "Emittente: Bobbins McTwist, capo della Gilda dei Mercanti")
p(doc, "Tipo: false_lead")
p(doc, "Ricompensa: paga media")
p(doc, "Durata stimata: 3 ore")
p(doc, "Disponibilità: 1 giorno")

h(doc, "Testo sul biglietto", 1)
p(doc,
    "La Gilda dei Mercanti richiede assistenza esterna per confrontare due registrazioni discordanti relative allo stesso ingresso merci. "
    "Gli incaricati dovranno accompagnare un rappresentante della gilda, controllare le copie dei registri, parlare con i magazzinieri presenti "
    "e riportare alla gilda solo fatti verificabili. Discrezione richiesta."
)

h(doc, "Funzione della quest", 1)
p(doc,
    "Questa quest deve sembrare più ufficiale e meno personale rispetto a 'Controllo su consegna non registrata'. Qui è la Gilda stessa, tramite Bobbins McTwist, "
    "a temere che ci siano registrazioni duplicate o manipolate. La quest introduce Servius Atranus, contabile di Brutus Verro, come figura nervosa e fragile."
)
p(doc,
    "L'obiettivo è dare ai player un secondo punto d'appoggio sulla falsa pista: non solo un mercante si lamenta, ma anche la Gilda trova documenti discordanti. "
    "Brutus Verro deve apparire sempre più colpevole, ma senza diventare ancora il bersaglio pubblico."
)

h(doc, "NPC principali", 1)

h(doc, "Bobbins McTwist", 2)
p(doc,
    "Gnomo, capo della Gilda dei Mercanti. Energico, spettinato, elegante ma sempre stropicciato, pieno di pergamene sotto braccio. È intelligente e sovraccarico. "
    "Sa che qualcosa nella gilda non funziona, ma teme che uno scandalo pubblico possa distruggere la fiducia rimasta."
)
p(doc, "Carattere: irritabile, rapido, onesto a modo suo. Vuole fatti, non urla.")

h(doc, "Servius Atranus", 2)
p(doc,
    "Contabile di Brutus Verro. Uomo magro, mani macchiate d'inchiostro, tunica troppo pulita per un magazzino e troppo povera per una villa. "
    "È vile ma non malvagio. Se pressato troppo, si chiude; se trattato con intelligenza, può lasciare cadere indizi importanti."
)

h(doc, "Impiegato della Gilda", 2)
p(doc,
    "Un funzionario minore che accompagna i player. Puoi chiamarlo Quintilio o lasciarlo anonimo. Serve per dare autorità alla verifica, ma non deve risolvere nulla al posto loro."
)

h(doc, "Fase 1 – Bobbins presenta il problema", 1)
p(doc,
    "Bobbins riceve i player nella sede della Gilda o in un ufficio secondario vicino ai magazzini. Non vuole caos. Non vuole accuse. Vuole capire se qualcuno "
    "sta usando la Gilda per far passare merci sotto nomi diversi."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "Bobbins McTwist è in piedi su uno sgabello dietro una scrivania troppo alta per lui e troppo piena per chiunque. Pergamene, tavolette, corde di sigillo "
    "e piccoli pesi da bilancia occupano ogni spazio libero. Quando entrate, non vi saluta subito: finisce di leggere una riga, la rilegge, sbuffa e solo allora alza gli occhi."
)
p(doc, "\"Bene. Esterni. Perfetto. Se un membro della Gilda guarda queste carte, qualcuno dirà che protegge un amico. Se le guardo io, qualcuno dirà che proteggo la Gilda. Quindi le guardate voi.\"")

h(doc, "Dialogo utile", 2)
p(doc, "Se i player chiedono perché non usa le guardie:")
p(doc,
    "\"Perché appena entrano le guardie, nessuno parla più. E perché Cassian sarebbe felicissimo di avere un altro motivo per mettere le mani nei nostri registri.\""
)
p(doc, "Se chiedono chi è sospettato:")
p(doc,
    "\"Io sospetto le carte. Le persone vengono dopo. Le carte mentono peggio degli uomini, perché non arrossiscono.\""
)
p(doc, "Se chiedono cosa devono fare:")
p(doc,
    "\"Confrontate due registri. Parlate con chi ha scritto le righe. Capite quale copia è nata prima e quale è nata per sembrare vecchia.\""
)

h(doc, "Prove iniziali", 2)
add_table(doc,
    ["Prova", "CD", "Risultato"],
    [
        ("Sense Motive", "14", "Bobbins è davvero preoccupato. Non vuole proteggere Brutus Verro, vuole evitare che la Gilda esploda."),
        ("Knowledge Local", "14", "La Gilda è già sotto pressione per ritardi, carichi mancanti e lamentele sui prezzi."),
        ("Profession Merchant", "15", "Una doppia registrazione può essere errore, frode o copertura per una riassegnazione illegittima."),
    ]
)

h(doc, "Fase 2 – Le due copie del registro", 1)
p(doc,
    "I player ricevono due copie dello stesso ingresso merci. Una è la copia ufficiale ordinaria. L'altra sembra una correzione, ma è stata trattata come se fosse "
    "sempre esistita. La differenza deve essere sottile."
)

h(doc, "Copia A", 2)
p(doc,
    "Indica un ingresso ordinario di grano comune, destinato a deposito temporaneo. La firma del magazziniere è leggibile, il sigillo è regolare, l'orario è compatibile "
    "con la fila dei carichi."
)

h(doc, "Copia B", 2)
p(doc,
    "Indica lo stesso carico come 'fornitura riservata' o 'merce prioritaria'. La firma è simile ma non identica, il sigillo è stato impresso con più forza, "
    "l'orario è spostato abbastanza da giustificare il salto di fila."
)

h(doc, "Indizi sui registri", 2)
add_table(doc,
    ["Indizio", "Prova / CD", "Cosa scoprono"],
    [
        (
            "Pressione diversa della firma",
            "Perception CD 14",
            "La firma sulla seconda copia è stata fatta con mano più lenta, come se imitasse una firma già vista."
        ),
        (
            "Orario corretto",
            "Investigation CD 15",
            "L'orario della seconda copia sembra scritto dopo, ma con la stessa miscela d'inchiostro."
        ),
        (
            "Termine burocratico insolito",
            "Knowledge Government CD 16",
            "La dicitura 'fornitura riservata' è troppo formale per un normale carico di grano."
        ),
        (
            "Vantaggio commerciale",
            "Profession Merchant CD 15",
            "La seconda copia permette al carico di saltare la fila senza dichiarare apertamente un privilegio."
        ),
        (
            "Traccia verso Servius",
            "Investigation CD 17",
            "Una nota marginale rimanda a un contabile esterno: Servius Atranus."
        ),
    ]
)

h(doc, "Fase 3 – Cercare Servius Atranus", 1)
p(doc,
    "Servius non è nascosto in un covo. È in giro tra uffici, magazzini e piccole stanze contabili. Non è un criminale abituato alla pressione: "
    "è un uomo che ha scritto troppe cose sbagliate e spera che nessuno scelga proprio lui come sacrificio."
)

h(doc, "Descrizione da leggere", 2)
p(doc,
    "Servius Atranus non sembra un uomo pericoloso. Sembra un uomo che ha paura degli uomini pericolosi. È magro, con la tunica pulita in modo quasi nervoso, "
    "e le dita macchiate di inchiostro fino alla seconda falange. Quando vede l'impiegato della Gilda, si alza troppo in fretta e urta lo sgabello dietro di sé."
)
p(doc, "\"Se è per le copie, io ho solo ricopiato ciò che mi è stato consegnato.\"")

h(doc, "Interrogare Servius", 2)
add_table(doc,
    ["Approccio", "Prova", "Risultato"],
    [
        (
            "Rassicurarlo",
            "Diplomacy CD 15",
            "Ammette che la seconda copia non gli piaceva e che gli è stata portata già 'corretta'."
        ),
        (
            "Mettergli paura",
            "Intimidation CD 14",
            "Parla più in fretta, ma si contraddice. Dopo la quest potrebbe avvisare Brutus Verro."
        ),
        (
            "Fargli notare le incongruenze",
            "Profession Merchant o Investigation CD 15",
            "Capisce che i player hanno prove e lascia cadere il nome di Brutus Verro indirettamente."
        ),
        (
            "Leggerlo emotivamente",
            "Sense Motive CD 16",
            "È spaventato da Brutus Verro, ma teme anche che la Gilda lo scarichi."
        ),
        (
            "Rubare una nota",
            "Sleight of Hand CD 17",
            "I player ottengono un appunto con una lista di depositi collegati a Brutus Verro."
        ),
    ]
)

h(doc, "Cosa può dire Servius", 2)
p(doc, "Se trattato bene:")
p(doc,
    "\"Le copie non sono nate insieme. Questo posso dirlo. Ma non chiedetemi di dirlo davanti a tutti. Io scrivo. Non comando.\""
)
p(doc, "Se pressato:")
p(doc,
    "\"Volete un nome? I nomi pesano. E quando cadono, schiacciano prima chi li pronuncia.\""
)
p(doc, "Se messo davanti alla prova:")
p(doc,
    "\"Il carico era di Verro. O di una sua compagnia. Non cambia molto. Tutte le strade, quando si parla di grano, finiscono davanti alla sua porta.\""
)

h(doc, "Fase 4 – Verifica sul deposito indicato", 1)
p(doc,
    "La quest può concludersi già con la testimonianza di Servius, ma se i player vogliono controllare oltre, possono seguire la traccia verso un deposito minore. "
    "Qui non devono trovare il grande magazzino pieno di scorte: solo abbastanza per confermare che la doppia registrazione non è un errore."
)

h(doc, "Descrizione del deposito", 2)
p(doc,
    "Il deposito è piccolo, stretto tra due magazzini più grandi, con una porta laterale e un sigillo semplice. Non sembra importante. Proprio per questo funziona. "
    "Dentro ci sono sacchi ordinati, casse coperte e una lavagna con numeri cancellati male."
)

h(doc, "Indizi nel deposito", 2)
add_table(doc,
    ["Indizio", "Prova / CD", "Risultato"],
    [
        (
            "Sacchi spostati",
            "Perception CD 14",
            "I sacchi sono stati ordinati per sembrare meno numerosi di quanto siano."
        ),
        (
            "Numeri cancellati",
            "Investigation CD 15",
            "La lavagna mostrava una quantità più alta, poi ridotta."
        ),
        (
            "Sigillo secondario",
            "Perception CD 16",
            "Il sigillo della compagnia di facciata compare su almeno due casse."
        ),
        (
            "Ricevuta nascosta",
            "Investigation CD 17",
            "Una ricevuta indica pagamento anticipato e riassegnazione di merce."
        ),
        (
            "Traccia di Brutus Verro",
            "Profession Merchant CD 16",
            "La compagnia di facciata è collegata commercialmente a Brutus Verro."
        ),
    ]
)

h(doc, "Possibile complicazione", 1)
p(doc,
    "Se i player perdono tempo, fanno rumore o rompono sigilli senza permesso, arrivano due guardie private di Brutus Verro o due facchini robusti. "
    "Non devono essere uomini di Aulus. Devono sembrare personale pagato da un mercante, non una banda criminale organizzata."
)

p(doc, "Guardia privata:")
p(doc, "\"Questo deposito è privato. Se la Gilda ha domande, manda lettere. Non manda stranieri con le mani lunghe.\"")

h(doc, "Gestione", 2)
bullets(doc, [
    "Diplomacy CD 15: i player ottengono tempo per spiegarsi.",
    "Intimidation CD 16: le guardie arretrano, ma avvisano Brutus Verro.",
    "Bluff CD 16: i player fingono di avere autorizzazione completa.",
    "Fight breve possibile se i player forzano l'accesso o vengono colti a rubare.",
    "Se parte il fight, deve essere breve e sporco, non letale."
])

h(doc, "Fase 5 – Ritorno da Bobbins", 1)
p(doc,
    "Bobbins vuole fatti ordinati: copia A, copia B, nome di Servius, collegamento con Brutus Verro, eventuale ricevuta o testimonianza. "
    "Se i player tornano solo con sospetti, paga meno. Se tornano con prove, paga interamente."
)

h(doc, "Dialogo di Bobbins", 2)
p(doc, "Se i player portano prove concrete:")
p(doc,
    "\"Bene. Malissimo, ma bene. Questo è abbastanza per fare domande scomode senza sembrare un vecchio gnomo paranoico.\""
)
p(doc, "Se i player portano solo accuse:")
p(doc,
    "\"Accuse ne ho già quindici al giorno. Mi servivano fatti. I fatti sono più piccoli, ma tagliano meglio.\""
)
p(doc, "Se i player hanno fatto scandalo:")
p(doc,
    "\"Vi avevo chiesto discrezione. Avete portato tamburi. Ora la Gilda dovrà pagare anche per il rumore.\""
)

h(doc, "Esiti", 1)
add_table(doc,
    ["Esito", "Risultato"],
    [
        (
            "Prove complete",
            "Bobbins paga interamente. I player ottengono una pista chiara verso Brutus Verro."
        ),
        (
            "Prove parziali",
            "Bobbins paga metà o poco più. La pista resta sospetta ma non abbastanza solida."
        ),
        (
            "Scandalo pubblico",
            "Pagamento ridotto. Lucius Livius viene informato e inizia a preparare coperture."
        ),
        (
            "Servius spaventato",
            "Servius potrebbe sparire temporaneamente o chiedere protezione in una quest successiva."
        ),
        (
            "Deposito controllato",
            "I player possono ottenere una ricevuta utile per le quest del giorno 4 o 5."
        ),
    ]
)

h(doc, "Indizi da non dare ancora", 1)
bullets(doc, [
    "Non rivelare che Brutus Verro è solo un pezzo del sistema.",
    "Non collegare direttamente Lucius a Varro in modo definitivo.",
    "Non usare uomini di Aulus in questa quest.",
    "Non far intervenire Cassian.",
    "Non risolvere la falsa pista: deve crescere nei giorni 4-6."
])

h(doc, "Rumore casuale", 1)
bullets(doc, [
    "Un registro ha una macchia di vino secco che sembra sangue, ma non lo è.",
    "Una candela si spegne perché qualcuno passa troppo vicino.",
    "Un facchino canticchia una canzone stonata su un asino e una vedova.",
    "Un sacco cade da solo perché era appoggiato male.",
    "Un gatto magro dorme sopra una cassa vuota e soffia a chi si avvicina.",
    "Un impiegato continua a cercare una penna che ha dietro l'orecchio."
])

h(doc, "DM Notes", 1)
p(doc,
    "Questa quest è più forte se i player sentono di aver fatto un lavoro intelligente, non eroico. Devono guardare registri, parlare con un contabile, "
    "capire una differenza tra due copie e tornare con fatti. È una quest da città, non da dungeon."
)
p(doc,
    "Se i player iniziano a sospettare Brutus Verro, assecondali. Brutus è davvero colpevole. La cosa importante è che la sua colpa non basti a spiegare "
    "la crisi. Quando eventualmente cadrà, il pane non tornerà a costare meno. Questo renderà la rete di Varro più credibile e più frustrante."
)

doc.save("Giorno_3_Verifica_discreta_su_doppia_registrazione.docx")

print("Documenti creati:")
print("- Giorno_3_Controllo_su_consegna_non_registrata.docx")
print("- Giorno_3_Verifica_discreta_su_doppia_registrazione.docx")