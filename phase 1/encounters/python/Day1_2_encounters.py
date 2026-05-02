from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import re

PERIODI = ["Mattina", "Pomeriggio", "Sera", "Notte"]
GIORNI = [1, 2]

def sanitize_filename(name):
    name = name.lower()
    name = re.sub(r"[^\w\s-]", "", name)
    name = re.sub(r"\s+", "_", name.strip())
    return name

def setup_doc(title_text):
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Aptos"
    style.font.size = Pt(10.5)
    title = doc.add_heading(title_text, 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return doc

def add_encounter(doc, index, enc):
    doc.add_heading(f"{index}. {enc['title']}", 3)
    doc.add_paragraph(f"Scena: {enc['scene']}")
    doc.add_paragraph(f"Uso al tavolo: {enc['use']}")
    if enc.get("check"):
        doc.add_paragraph(f"Prova utile: {enc['check']}")
    if enc.get("clue"):
        doc.add_paragraph(f"Indizio leggero: {enc['clue']}")
    if enc.get("dialogue"):
        doc.add_paragraph(f"Dialogo: \"{enc['dialogue']}\"")

def E(title, scene, use, check=None, clue=None, dialogue=None):
    return {
        "title": title,
        "scene": scene,
        "use": use,
        "check": check,
        "clue": clue,
        "dialogue": dialogue,
    }

# ============================================================
# ENCOUNTER BANKS
# ============================================================

zones = {}

zones["Distretto nobiliare"] = {
    "note": "Un solo incontro casuale per periodo. Qui puoi includere Varro, ma sempre come presenza distante o sociale, non come antagonista palese.",
    1: {
        "Mattina": [E(
            "Carrozza ferma davanti a una villa",
            "Una carrozza nobile blocca una strada interna mentre servi scaricano casse sigillate. Le guardie ignorano chiunque aspetti.",
            "Mostra il privilegio nobiliare e il distacco dai problemi logistici della città.",
            "Sense Motive CD 13 per capire che i servi sono nervosi, non semplicemente frettolosi.",
            "Le casse passano senza controllo, mentre altrove i carichi comuni vengono rallentati.",
            "Ordini della casa. Non della strada."
        )],
        "Pomeriggio": [E(
            "Discussione tra due funzionari minori",
            "Due funzionari discutono sottovoce di reclami commerciali, poi tacciono appena vedono estranei.",
            "Fa capire che il governo sa che qualcosa non funziona, ma lo tratta come fastidio amministrativo.",
            "Perception CD 14 per cogliere le parole 'ritardi', 'gilda' e 'procedura'.",
            "La linea ufficiale è minimizzare: i reclami vengono archiviati come dispute private.",
            "Non è materia da strada. È materia da uffici."
        )],
        "Sera": [E(
            "Varro attraversa il distretto",
            "Varro passa accompagnato da due uomini ben vestiti. Non si ferma, ma saluta un funzionario come se fossero vecchi conoscenti.",
            "Mostra Varro come figura rispettabile e già inserita nel potere.",
            "Knowledge Local CD 14 per riconoscerlo come nobile mercante influente.",
            "Varro non appare come criminale: appare come uomo necessario e ben collegato.",
            "Roma ha bisogno di gente che sappia muovere le cose."
        )],
        "Notte": [E(
            "Finestra illuminata nel palazzo amministrativo",
            "Una sala resta illuminata mentre servi portano registri e sigilli. Nessuno lascia entrare i curiosi.",
            "Mostra burocrazia attiva anche di notte, senza rivelare nulla.",
            "Perception CD 15 per notare che alcuni registri hanno sigilli mercantili, non governativi.",
            "La distinzione tra potere mercantile e potere pubblico comincia a sfumare.",
            "Non c'è udienza. Tornate domani."
        )],
    },
    2: {
        "Mattina": [E(
            "Petizione ignorata",
            "Un artigiano ben vestito prova a consegnare una petizione, ma viene rimandato da un impiegato annoiato.",
            "Mostra che il ceto medio inizia a lamentarsi, ma il governo non è ancora allarmato.",
            "Sense Motive CD 13 per capire che l'impiegato sa già che la petizione non verrà letta presto.",
            "Le lamentele sui ritardi vengono rallentate dalla burocrazia.",
            "Lasciate il foglio. Verrà esaminato."
        )],
        "Pomeriggio": [E(
            "Ricevimento privato",
            "Davanti a una villa entrano mercanti ben vestiti. Alcuni piccoli mercanti restano fuori, esclusi.",
            "Mostra che alcuni mercanti hanno accesso diretto ai nobili, altri no.",
            "Perception CD 14 per notare che gli invitati portano gli stessi sigilli su lettere diverse.",
            "Accesso selettivo: il problema non è solo economico, ma sociale.",
            "Non tutti gli accordi si fanno al mercato."
        )],
        "Sera": [E(
            "Guardie private in strada pubblica",
            "Due guardie private controllano l'accesso a una via nobiliare, pur non essendo guardie cittadine.",
            "Mostra privatizzazione dell'ordine senza renderla ancora minacciosa.",
            "Knowledge Local CD 13 per capire che non sono soldati regolari.",
            "Le guardie private iniziano a comportarsi come autorità.",
            "Questa strada è temporaneamente riservata."
        )],
        "Notte": [E(
            "Messaggero in mantello scuro",
            "Un messaggero entra da una porta laterale di una residenza nobile, consegna una tavoletta sigillata e se ne va.",
            "Piccolo segnale di rete privata.",
            "Perception CD 16 per notare che il sigillo non è governativo.",
            "Alcuni ordini passano per canali non ufficiali.",
            "Non ho visto voi. Voi non avete visto me."
        )],
    }
}

zones["Porto"] = {
    "note": "Ogni periodo contiene 3 incontri; uno dei tre è sempre una quest in corso vista di sfondo. Il mercato nero non è ancora accessibile.",
    1: {
        "Mattina": [
            E("Quest in corso: carico contestato", "Un altro gruppo di lavoratori discute con un impiegato su un carico segnato come consegnato ma fisicamente assente.", "Mostra che Missing Cargo non è un caso isolato, ma non confermarlo.", "Perception CD 12 per notare che l'impiegato chiude il registro appena i player guardano.", "Piccole discrepanze nei carichi iniziano a comparire.", "È tutto scritto qui. Se non lo vedete, non è colpa mia."),
            E("Pescatori nervosi", "Alcuni pescatori litigano perché una cassa di reti nuove non è arrivata.", "Rumore logistico leggero.", "Sense Motive CD 12 per capire che sono irritati ma non sospetti.", None, "Senza reti non si pesca. Senza pesca non si mangia."),
            E("Scaricatori in ritardo", "Una squadra di scaricatori arriva tardi e viene insultata dal caposquadra.", "Mostra caos ordinario del porto.", None, None, "Scaricate prima, scusatevi dopo.")
        ],
        "Pomeriggio": [
            E("Quest in corso: recupero di cassa caduta", "Una cassa è finita tra due barche e tre uomini cercano di tirarla fuori senza romperla.", "Piccola scena tecnica, utile se i player vogliono aiutare.", "Athletics CD 13 o Use Rope CD 12.", None, "Se si rompe, la pagano a me. Quindi muovetevi piano."),
            E("Marinaio che cerca il capitano", "Un marinaio straniero chiede indicazioni in cattivo italiano.", "Colore cittadino e porto vivo.", "Diplomacy CD 10 per aiutarlo.", None, "Io cercare capitano. Capitano cercare soldi. Sempre così."),
            E("Controllo frettoloso", "Una guardia controlla alcune casse, poi ne lascia passare altre senza aprirle.", "Mostra selettività minima senza spiegazione.", "Perception CD 14 per notare che i carichi non controllati hanno sigilli più curati.", "Alcuni carichi ricevono meno controlli.", "Quelli sono già a posto.")
        ],
        "Sera": [
            E("Quest in corso: scarico notturno anticipato", "Una nave arrivata tardi viene scaricata con torce e molta fretta.", "Rimanda alla Missing Cargo senza ripeterla.", "Perception CD 13 per notare che i magazzinieri sembrano scelti, non presi a caso.", "Gli scarichi fuori orario sono perfetti per errori o manipolazioni.", "Di notte si lavora peggio, ma si fanno meno domande."),
            E("Rissa quasi iniziata", "Due scaricatori si spingono per un pagamento non ricevuto.", "Tensione sociale bassa.", "Diplomacy CD 12 per separarli.", None, "Io ho portato casse tutto il giorno. Lui ha portato parole."),
            E("Acqua troppo calma", "Per pochi momenti, l'acqua vicino al molo sembra ferma anche mentre passano barche leggere.", "Micro-inquietudine non spiegata.", "Perception CD 16.", "Leggerissimo accenno al mare innaturale, ma deve sembrare forse solo impressione.", None)
        ],
        "Notte": [
            E("Quest in corso: guardia privata sul molo", "Una guardia privata impedisce l'accesso a un tratto del molo per un carico urgente.", "Mostra controllo non pubblico.", "Knowledge Local CD 13 per capire che non è guardia cittadina.", "Autorità privata che opera in spazio pubblico.", "Ordine del committente. Non del governo."),
            E("Passi sulle assi", "Qualcuno si muove tra casse impilate, ma sparisce appena i player guardano.", "Tensione leggera.", "Perception CD 14 per vedere solo un mantello scuro.", None, None),
            E("Ubriaco sul bordo", "Un vecchio marinaio ubriaco parla con il mare come fosse una persona.", "Colore e inquietudine leggera.", "Sense Motive CD 12 per capire che è solo ubriaco, ma spaventato.", None, "Stasera ascolta. Ieri no.")
        ],
    },
    2: {
        "Mattina": [
            E("Quest in corso: carico respinto", "Un carico viene rimandato indietro perché 'non in priorità', anche se il trasportatore insiste di avere documenti corretti.", "Introduce la logica della precedenza.", "Perception CD 13 per sentire la parola 'priorità'.", "Alcuni carichi vengono rinviati anche se regolari.", "Non è respinto. È rinviato."),
            E("Pescato scarso", "Pescatori mostrano reti quasi vuote e accusano il tempo, il mare e le tasse.", "Mostra disagio economico leggero.", None, None, "Se il mare continua così, venderemo acqua salata."),
            E("Bambini tra le casse", "Due bambini cercano chiodi caduti e pezzi di corda da rivendere.", "Colore urbano e povertà bassa.", "Perception CD 12 per vedere che evitano certe casse sigillate.", "Anche i bambini sanno quali casse non toccare.", "Quelle no. Quelle portano guai.")
        ],
        "Pomeriggio": [
            E("Quest in corso: barca ferma senza motivo", "Una barca resta attraccata anche se il carico è pronto. Il capitano aspetta un permesso.", "Mostra burocrazia come blocco.", "Knowledge Local CD 14 per notare che il permesso non dovrebbe servire per quel carico.", "Il controllo amministrativo entra nella logistica.", "La merce c'è. È la carta che manca."),
            E("Facchino ferito", "Un facchino si è ferito spostando una cassa troppo pesante per essere dichiarata come cibo.", "Indizio leggero su carichi falsati.", "Heal CD 10 per aiutarlo; Perception CD 13 per notare il peso anomalo.", "Alcuni carichi sono dichiarati in modo impreciso.", "Cibo, dicono. Se era pane, era pane di pietra."),
            E("Venditore ambulante cacciato", "Una guardia caccia un venditore che vende acqua e pane vicino al molo.", "Mostra controllo degli spazi.", None, None, "Qui si lavora. Non si vende.")
        ],
        "Sera": [
            E("Quest in corso: scarico protetto", "Uno scarico viene protetto da uomini armati privati, mentre i carichi vicini restano scoperti.", "Mostra differenze tra carichi.", "Perception CD 15 per vedere che il carico protetto non sembra più prezioso degli altri.", "Il valore non sta nella merce, ma nel proprietario.", "Queste casse passano prima."),
            E("Marcia canta da lontano", "Da una piazza vicina arriva la voce di Marcia che canta di pane e corde.", "Introduce Marcia come presenza cittadina.", "Perform CD 10 per riconoscere qualità e intenzione politica sottile.", None, "Quando il pane sale più del sole, qualcuno tiene la scala."),
            E("Sguardo dalla passerella", "Un uomo appoggiato a una passerella osserva i player più del traffico.", "Primo senso di sorveglianza.", "Perception CD 15.", "Uomini di Varro/Aulus iniziano a notare chi fa domande.", "State cercando qualcosa o qualcuno?")
        ],
        "Notte": [
            E("Quest in corso: carico spostato al buio", "Una squadra sposta casse senza rumore, usando lanterne schermate.", "Tensione da logistica notturna.", "Stealth o Perception CD 15 per seguirli senza farsi notare.", "Alcuni spostamenti avvengono fuori orario.", None),
            E("Gabbiani inquieti", "I gabbiani si sollevano tutti insieme e poi tacciono.", "Atmosfera, non indizio forte.", "Perception CD 14.", None, None),
            E("Guardia stanca", "Una guardia chiede ai player di non creare problemi e sembra più stanca che autoritaria.", "Mostra pressione sugli uomini comuni.", "Sense Motive CD 12.", None, "Se stanotte nessuno cade in mare, per me è già festa.")
        ],
    }
}

zones["Distretto dei magazzini"] = {
    "note": "Zona chiave per logistica, registri, carichi e accesso. Gli indizi devono essere fisici/amministrativi, non confessioni.",
    1: {
        "Mattina": [
            E("Registro chiuso troppo in fretta", "Uno scriba chiude un registro quando i player passano vicino.", "Piccola tensione sui registri.", "Perception CD 13.", "I registri vengono trattati con più cautela del normale.", "Non è pubblico."),
            E("Cassa nel posto sbagliato", "Una cassa alimentare si trova tra materiali edili.", "Mostra confusione logistica.", "Investigation CD 12.", None, "Qualcuno l'ha messa qui, io l'ho trovata qui."),
            E("Caposquadra irritato", "Un caposquadra urla contro lavoratori lenti.", "Rumore di lavoro.", None, None, "La merce non si sposta da sola.")
        ],
        "Pomeriggio": [
            E("Carretto respinto", "Un carrettiere viene rimandato indietro senza spiegazioni chiare.", "Primo segnale di accesso selettivo.", "Sense Motive CD 13.", "Non tutti i carichi vengono trattati nello stesso modo.", "Torna domani. O torna con il foglio giusto."),
            E("Sacchi contati due volte", "Due uomini contano gli stessi sacchi e ottengono risultati diversi.", "Rumore contabile.", "Investigation CD 12.", None, "Allora contali tu, se sei tanto bravo."),
            E("Porta laterale bloccata", "Una porta laterale è stata chiusa con catena nuova.", "Piccolo ostacolo tecnico.", "Disable Device CD 13 per aprire senza segni.", None, None)
        ],
        "Sera": [
            E("Consegna accelerata", "Una consegna entra nei magazzini mentre altre aspettano fuori.", "Mostra precedenza senza spiegarla.", "Perception CD 14.", "Il carico favorito ha un sigillo più curato degli altri.", "Quello passa. Gli altri aspettano."),
            E("Lavoratori che evitano una zona", "Alcuni lavoratori fanno un giro più lungo per evitare un magazzino chiuso.", "Tensione ambientale.", "Sense Motive CD 13.", None, "Non è il mio turno. Non voglio sapere."),
            E("Rottura di una carrucola", "Una carrucola si rompe e quasi fa cadere una cassa.", "Uso abilità e rischio minore.", "Reflex CD 12 o Disable Device CD 14.", None, "Era vecchia. O qualcuno l'ha fatta diventare vecchia.")
        ],
        "Notte": [
            E("Lanterne schermate", "Poche lanterne schermate si muovono tra i magazzini.", "Segnale di attività non pubblica.", "Perception CD 15.", "Alcuni lavori avvengono evitando testimoni.", None),
            E("Guardiano addormentato", "Un guardiano dorme su uno sgabello, con il registro aperto sulle ginocchia.", "Possibilità di Rapidità di Mano.", "Sleight of Hand CD 14 per copiare una riga.", None, None),
            E("Rumore dentro un magazzino vuoto", "Da un magazzino dichiarato vuoto arriva un colpo secco.", "Atmosfera sospetta.", "Perception CD 14.", None, None)
        ],
    },
    2: {
        "Mattina": [
            E("Cambio turno confuso", "Due squadre arrivano per lo stesso turno e litigano su chi sia stato convocato.", "Mostra disorganizzazione apparente.", "Investigation CD 13.", "Gli ordini di turno iniziano a sovrapporsi solo per alcuni magazzini.", "Io ho il foglio. Anche lui ha il foglio. Quindi chi mente?"),
            E("Carico 'rinviato'", "Un impiegato appende una tavoletta con scritto 'rinviato' su un carico già presente.", "Prepara la main quest del giorno 2.", "Perception CD 12.", "Il carico non è perso: è bloccato.", None),
            E("Facchino che si lamenta", "Un facchino dice che il lavoro aumenta ma la paga resta uguale.", "Colore sociale.", None, None, "Se Roma pesa di più, almeno pagateci le braccia.")
        ],
        "Pomeriggio": [
            E("Nota di priorità", "Un uomo porta una tavoletta sigillata e un carico cambia immediatamente posizione.", "Indizio leggero sulla priorità.", "Perception CD 14.", "La parola 'priorità' ha effetto concreto.", "Questo passa prima."),
            E("Cassa richiusa male", "Una cassa è stata aperta e richiusa con chiodi diversi.", "Indizio tecnico leggero.", "Investigation CD 13.", None, "Non guardare me. Io uso chiodi migliori."),
            E("Scriba irritato", "Uno scriba rifiuta di parlare senza autorizzazione.", "Mostra chiusura amministrativa.", "Diplomacy CD 14.", None, "Le domande fanno perdere tempo. Il tempo costa.")
        ],
        "Sera": [
            E("Uomo con mani pulite", "Un uomo vestito da lavoratore osserva i movimenti dei player ma non tocca alcuna cassa.", "Sorveglianza bassa.", "Perception CD 15.", "Uomini di Aulus/Varro controllano domande e movimenti.", "Vi siete persi?"),
            E("Magazzino chiuso prima del tempo", "Un magazzino chiude quando altri restano aperti.", "Accesso selettivo.", "Knowledge Local CD 13.", "Non tutti i magazzini seguono gli stessi orari.", None),
            E("Conta dei sacchi", "Un lavoratore conta i sacchi sottovoce, poi cancella il numero con il dito.", "Piccolo segnale di paura.", "Sense Motive CD 14.", None, "Non ho contato niente.")
        ],
        "Notte": [
            E("Carro senza insegne", "Un carro senza insegne esce da una porta laterale.", "Attività sospetta non confermata.", "Perception CD 16.", "Alcuni spostamenti evitano registri visibili.", None),
            E("Cane che ringhia", "Un cane da guardia ringhia verso un magazzino vuoto.", "Atmosfera e possibile indagine.", "Handle Animal CD 12 o Perception CD 14.", None, None),
            E("Serratura nuova", "Una serratura nuova protegge un deposito vecchio.", "Ostacolo tecnico.", "Disable Device CD 15.", None, "Nuova perché quella vecchia faceva troppe domande.")
        ],
    }
}

zones["Distretto dei mercanti"] = {
    "note": "Qui gli incontri devono mostrare differenze tra mercanti protetti e non protetti. Pochi indizi forti, molte mezze frasi.",
    1: {},
    2: {}
}

zones["Piazza mercato"] = {
    "note": "Zona di prezzi, voci e piccoli conflitti. Buona per Marcia e ceto medio.",
    1: {},
    2: {}
}

zones["Tempio di Sarenrae"] = {
    "note": "Zona di cura, compassione e prime conseguenze sociali. Non deve diventare hub investigativo troppo presto.",
    1: {},
    2: {}
}

zones["Distretto residenziale"] = {
    "note": "Zona quotidiana: famiglie, botteghe, tensioni piccole. Serve a umanizzare la crisi.",
    1: {},
    2: {}
}

zones["Bassifondi"] = {
    "note": "Zona di povertà, rabbia e prime simpatie ribelli. Non aprire ancora il mercato nero.",
    1: {},
    2: {}
}

zones["Distretto militare"] = {
    "note": "Zona di ordine, guardie, disciplina e fastidio verso orchi/mezzorchi.",
    1: {},
    2: {}
}

zones["Cappella abbandonata"] = {
    "note": "Zona di atmosfera. Nei giorni 1-2 non deve rivelare il culto: solo abbandono, superstizione e rumore.",
    1: {},
    2: {}
}

zones["Foresta a nord-est"] = {
    "note": "Zona esterna: animali, banditi minori, silenzio strano. Non deve diventare dungeon.",
    1: {},
    2: {}
}

# ============================================================
# GENERIC ZONE DATA BUILDER FOR REMAINING ZONES
# ============================================================

def build_day(periods_data):
    return periods_data

zones["Distretto dei mercanti"][1] = build_day({
    "Mattina": [
        E("Bottega aperta in ritardo", "Un mercante apre tardi e si scusa con clienti irritati.", "Mostra piccoli problemi commerciali.", "Sense Motive CD 12.", None, "Il carico doveva arrivare ieri."),
        E("Contratto letto ad alta voce", "Due mercanti confrontano contratti quasi identici con condizioni diverse.", "Indizio leggero su trattamenti diversi.", "Investigation CD 14.", "Stessi beni, clausole diverse.", "Il mio contratto non dice questo."),
        E("Servo mandato via", "Un servo viene cacciato perché non porta il sigillo giusto.", "Mostra accesso selettivo.", "Perception CD 13.", None, "Torna con il marchio corretto.")
    ],
    "Pomeriggio": [
        E("Mercante troppo calmo", "Un mercante vende a prezzo stabile mentre gli altri si lamentano.", "Mostra differenze senza accusare.", "Sense Motive CD 14.", "Chi ha protezione o canali migliori soffre meno.", "Io pianifico. Gli altri si lamentano."),
        E("Cliente furioso", "Un cliente accusa un mercante di aver aumentato i prezzi senza motivo.", "Rumore economico.", "Diplomacy CD 12 per placare.", None, "I prezzi non li decido io. Oggi."),
        E("Fattorino con lista", "Un fattorino porta una lista di consegne marcate con segni diversi.", "Piccolo indizio su priorità.", "Perception CD 15.", "Alcuni nomi sono cerchiati, altri barrati.", None)
    ],
    "Sera": [
        E("Cena privata tra mercanti", "Mercanti ben vestiti entrano in una sala chiusa.", "Mostra reti sociali.", "Knowledge Local CD 13.", "Alcuni piccoli mercanti non vengono ammessi.", "Non è riunione pubblica."),
        E("Debitore umiliato", "Un mercante minore viene umiliato davanti alla sua bottega.", "Tensione sociale.", "Sense Motive CD 13.", None, "Pagherai quando potrai lavorare. Che coincidenza."),
        E("Contabile impaurito", "Un contabile stringe registri al petto e rifiuta domande.", "Mostra paura documentale.", "Diplomacy CD 14.", None, "Non so niente che valga la mia paga.")
    ],
    "Notte": [
        E("Porta laterale aperta", "Una bottega chiusa riceve una visita da due uomini senza insegne.", "Attività non pubblica.", "Stealth CD 14 per osservare.", "Scambi privati aumentano fuori orario.", None),
        E("Lume dietro tende chiuse", "Una luce resta accesa dietro tende pesanti.", "Atmosfera di trattative notturne.", "Perception CD 13.", None, None),
        E("Guardia privata", "Una guardia privata impedisce di avvicinarsi a una strada commerciale.", "Privatizzazione dell'ordine.", "Knowledge Local CD 13.", "Guardie non governative proteggono interessi privati.", "Strada chiusa per sicurezza.")
    ],
})
zones["Distretto dei mercanti"][2] = build_day({
    "Mattina": [
        E("Due prezzi per lo stesso bene", "Due clienti ricevono prezzi diversi dallo stesso banco.", "Introduce selettività commerciale.", "Perception CD 12.", "Il prezzo dipende dal rapporto col mercante.", "Per voi è diverso."),
        E("Cassa mai arrivata", "Un mercante chiede al vicino se ha visto la sua cassa.", "Rumore logistico.", None, None, "Sparita no. In ritardo, dicono."),
        E("Richiamo al credito", "Un creditore pretende pagamento immediato da un piccolo negozio.", "Mostra pressione economica.", "Sense Motive CD 13.", None, "Quando i carichi tardano, i debiti non tardano.")
    ],
    "Pomeriggio": [
        E("Mercante protetto", "Un mercante riceve scorta privata per spostare merce ordinaria.", "Mostra protezione selettiva.", "Perception CD 14.", "Non è la merce a essere speciale: è il proprietario.", "Non siamo qui per le casse. Siamo qui per lui."),
        E("Scriba cambia registro", "Uno scriba passa da un registro pubblico a uno privato appena arrivano estranei.", "Indizio amministrativo.", "Perception CD 15.", "Doppia contabilità possibile.", None),
        E("Rimborso negato", "Un cliente non riceve rimborso perché il ritardo è 'fuori responsabilità'.", "Rumore commerciale.", None, None, "Leggete la clausola piccola.")
    ],
    "Sera": [
        E("Marcia provoca un mercante", "Marcia canta una strofa pungente davanti a una bottega ricca.", "Presenza sociale di Marcia.", "Perform CD 12 per capire il doppio senso.", None, "Chi ha il grano canta piano."),
        E("Discussione su Varro", "Due mercanti nominano Varro come uomo 'serio', poi cambiano discorso.", "Primo nome in contesto non ostile.", "Perception CD 14.", "Varro circola come soluzione, non come minaccia.", "Almeno lui sa far arrivare le cose."),
        E("Bilance controllate", "Un ispettore controlla pesi e misure solo ad alcune botteghe.", "Controllo selettivo.", "Knowledge Local CD 14.", "Le verifiche non colpiscono tutti.", None)
    ],
    "Notte": [
        E("Pacco lasciato alla porta", "Un pacco viene lasciato davanti a una bottega chiusa.", "Scambio notturno ambiguo.", "Perception CD 15.", None, None),
        E("Mercante che brucia carte", "Un mercante brucia fogli in un braciere piccolo.", "Tensione documentale.", "Stealth CD 14 per osservare.", "Alcuni vogliono cancellare tracce di ritardi o accordi.", None),
        E("Due uomini seguono un contabile", "Due uomini seguono un contabile fino a casa.", "Sorveglianza minore.", "Perception CD 16.", "Chi gestisce registri è sotto pressione.", None)
    ],
})

zones["Piazza mercato"][1] = build_day({
    "Mattina": [
        E("Banco senza pane", "Un panettiere espone meno pane del solito e si giustifica col ritardo della farina.", "Primo segno di scarsità minuta.", None, None, "Domani arriva. Doveva arrivare ieri."),
        E("Venditrice litiga sul resto", "Una venditrice accusa un cliente di aver pagato con moneta rovinata.", "Prepara il tema monete false.", "Appraise CD 12.", "Monete sospette cominciano a circolare, ma non è ancora tema centrale.", "Questa suona male."),
        E("Bambini inseguono un pollo", "Un pollo scappa tra i banchi e crea caos.", "Colore leggero.", "Reflex CD 10 per prenderlo.", None, None)
    ],
    "Pomeriggio": [
        E("Prezzi cancellati", "Un venditore cancella i prezzi scritti e li rialza.", "Mostra instabilità dei prezzi.", "Sense Motive CD 12.", None, "Non guardate me. La farina non arriva gratis."),
        E("Marcia raccoglie folla", "Marcia improvvisa una canzone breve e fa ridere la piazza.", "Introduce Marcia come figura amata.", "Perform CD 10 per unirsi.", None, "Roma mangia promesse, ma digerisce male."),
        E("Guardia annoiata", "Una guardia osserva il mercato senza intervenire in una lite.", "Governo passivo.", "Sense Motive CD 13.", None, "Finché non si accoltellano, è commercio.")
    ],
    "Sera": [
        E("Mercante chiude presto", "Un banco chiude prima del tramonto per 'mancanza merce'.", "Segnale logistico.", None, None, "Venderei volentieri se avessi qualcosa."),
        E("Lite tra clienti", "Due clienti litigano per l'ultimo sacco di legumi.", "Tensione sociale bassa.", "Diplomacy CD 12.", None, "L'ho visto prima io."),
        E("Sguardo dai portici", "Un uomo elegante osserva i banchi più poveri senza comprare.", "Atmosfera di controllo.", "Perception CD 15.", "Qualcuno misura la reazione popolare ai prezzi.", None)
    ],
    "Notte": [
        E("Banco lasciato vuoto", "Un banco resta abbandonato con una cassa rotta sotto.", "Piccola scena di degrado.", "Investigation CD 12.", None, None),
        E("Gente che compra di nascosto", "Alcuni cittadini comprano avanzi al buio.", "Mostra bisogno senza mercato nero.", None, None, "Di giorno costa. Di notte almeno si vergogna."),
        E("Canto lontano", "Una voce canta da un vicolo, poi tace quando arrivano passi.", "Atmosfera sociale.", "Perception CD 13.", None, None)
    ],
})
zones["Piazza mercato"][2] = build_day({
    "Mattina": [
        E("Prezzo contestato", "Un cliente accusa un venditore di vendere allo stesso prezzo merce peggiore.", "Mostra qualità in calo.", "Appraise CD 12.", None, "Non è peggio. È quello che passa."),
        E("Fila davanti a un banco", "Una fila si forma davanti a un banco che ha ancora farina.", "Differenze tra fornitori.", "Perception CD 13.", "Alcuni banchi hanno merce, altri no.", None),
        E("Moneta rifiutata", "Un venditore rifiuta una moneta e la lancia indietro.", "Prepara counterfeit coins.", "Appraise CD 12.", "Le monete false si diffondono lentamente.", "Non mi freghi con questa.")
    ],
    "Pomeriggio": [
        E("Marcia discute con un bottegaio", "Marcia difende una donna accusata di contrattare troppo.", "Marcia come voce popolare.", "Diplomacy CD 12 per aiutare.", None, "La fame non è maleducazione."),
        E("Venditore con scorta", "Un venditore di beni comuni si fa proteggere da due uomini robusti.", "Mostra paura commerciale.", "Sense Motive CD 13.", "I mercanti iniziano a temere la folla.", None),
        E("Sacco tagliato", "Un sacco di cereali viene tagliato per errore o sabotaggio leggero.", "Piccolo caos.", "Perception CD 13.", None, "Chi ha fatto questo?")
    ],
    "Sera": [
        E("Discussione sulla Gilda", "Un gruppo di cittadini accusa la Gilda di tenere i prezzi alti.", "Risentimento verso la gilda.", "Sense Motive CD 12.", "La colpa pubblica si sposta verso la Gilda, non verso Varro.", "Loro hanno i magazzini. Loro hanno il cibo."),
        E("Banco ricco, banco vuoto", "Due banchi vicini mostrano differenze enormi di disponibilità.", "Contrasto visivo.", "Perception CD 12.", "La scarsità non colpisce tutti uguale.", None),
        E("Guardia prende una pagnotta", "Una guardia prende pane senza pagare subito; il venditore non protesta.", "Mostra potere quotidiano.", "Sense Motive CD 13.", None, "Segna sul conto.")
    ],
    "Notte": [
        E("Sussurri sotto i portici", "Due persone parlano di 'altri modi per comprare', poi smettono.", "Prepara mercato secondario senza aprirlo.", "Perception CD 15.", "Esiste domanda per canali paralleli, ma non accesso.", "Non qui."),
        E("Cassa nascosta sotto un banco", "Un venditore controlla una cassa nascosta prima di chiudere.", "Sospetto leggero.", "Stealth CD 14.", None, None),
        E("Vecchia che conta monete", "Una vecchia conta e riconta monete insufficienti.", "Tono umano.", None, None, "Domani mangerò meglio. Domani.")
    ],
})

zones["Tempio di Sarenrae"][1] = build_day({
    "Mattina": [
        E("Benedizione dei lavoratori", "Un sacerdote benedice lavoratori del porto prima del turno.", "Mostra religione quotidiana.", "Knowledge Religion CD 10.", None, "Che il sole vi riporti interi."),
        E("Ferita da lavoro", "Un facchino arriva con una mano tagliata.", "Uso cura e colore.", "Heal CD 12.", None, "La cassa è scivolata. O io sono scivolato."),
        E("Offerta mancata", "Una famiglia lascia una moneta troppo piccola e si vergogna.", "Mostra pressione economica leggera.", "Sense Motive CD 12.", None, None)
    ],
    "Pomeriggio": [
        E("Discussione su carità", "Due accoliti discutono se distribuire più pane o conservarlo.", "Scarsità morale.", "Sense Motive CD 13.", "Anche le istituzioni benevole iniziano a razionare.", "Se diamo tutto oggi, domani cosa resta?"),
        E("Mercante fa donazione", "Un mercante dona pubblicamente un sacco di farina.", "Propaganda sociale leggera.", "Sense Motive CD 14.", "La carità può essere usata per immagine pubblica.", "Roma ricorda chi aiuta."),
        E("Bambino cerca medicina", "Un bambino chiede un rimedio per la madre.", "Colore umano.", "Heal CD 12.", None, None)
    ],
    "Sera": [
        E("Preghiera per i dispersi", "Una donna prega per un fratello che non torna dal porto.", "Foreshadow sparizioni senza renderle trama.", "Diplomacy CD 12 per parlarle.", "Le assenze iniziano come eventi personali.", "Ha detto torno presto."),
        E("Sacerdote stanco", "Un sacerdote cura più persone del solito.", "Mostra aumento pressione urbana.", None, None, "Non è piaga. È fatica."),
        E("Candela spenta dal vento", "Una corrente spegne una fila di candele.", "Atmosfera leggera.", "Knowledge Religion CD 12 per non sovrainterpretare.", None, None)
    ],
    "Notte": [
        E("Porta aperta", "Il tempio resta aperto per chi non ha casa.", "Mostra rifugio.", None, None, None),
        E("Uomo che dorme con sacco vuoto", "Un uomo dorme stringendo un sacco vuoto.", "Povertà e fame.", None, None, None),
        E("Acolito sospettoso", "Un accolito chiude una dispensa appena vede estranei.", "Scarsità interna.", "Sense Motive CD 13.", "Anche il tempio protegge le proprie scorte.", "Non per sfiducia. Per necessità.")
    ],
})
zones["Tempio di Sarenrae"][2] = zones["Tempio di Sarenrae"][1]

zones["Distretto residenziale"][1] = build_day({
    "Mattina": [
        E("Panni e lamentele", "Donne stendono panni e discutono di prezzi.", "Colore sociale.", None, None, "Il pane sale, l'acqua no. Per ora."),
        E("Carretto del latte in ritardo", "Un carretto di latte arriva tardi e mezzo vuoto.", "Piccolo segnale logistico.", "Perception CD 12.", None, "Le mucche non c'entrano."),
        E("Bambini giocano al mercato", "Bambini giocano a 'mercante e ladro'.", "Colore con sottotono.", None, None, "Tu fai il mercante, quindi vinci sempre.")
    ],
    "Pomeriggio": [
        E("Lite di vicini", "Due vicini litigano per una consegna condivisa mai arrivata.", "Mostra impatto domestico.", "Diplomacy CD 12.", None, "Era per entrambe le famiglie."),
        E("Porta segnata col gesso", "Una porta ha un segno di gesso per consegna mancata.", "Logistica minore.", "Knowledge Local CD 12.", "Le consegne a domicilio iniziano a saltare.", None),
        E("Vecchio ex soldato", "Un vecchio lamenta che una volta l'ordine funzionava.", "Colore politico leggero.", "Sense Motive CD 12.", None, "Non serve più spada. Serve pane.")
    ],
    "Sera": [
        E("Cena senza carne", "Una famiglia cucina zuppa molto diluita sul cortile.", "Segnale umano di scarsità.", None, None, None),
        E("Ragazzo corre con un messaggio", "Un ragazzo consegna messaggi tra case e botteghe.", "Possibile contatto.", "Sleight of Hand CD 14 per vedere il sigillo senza rubare.", "Alcuni privati si organizzano fuori dai canali ufficiali.", None),
        E("Porta chiusa in fretta", "Una porta si chiude quando passano guardie.", "Paura leggera.", "Sense Motive CD 13.", None, None)
    ],
    "Notte": [
        E("Sussurri dalla finestra", "Qualcuno parla di lasciare la città per qualche giorno.", "Segnale di sfiducia.", "Perception CD 13.", None, "Prima che chiudano le strade."),
        E("Cane abbaia al vuoto", "Un cane abbaia verso un vicolo vuoto.", "Atmosfera.", "Perception CD 14.", None, None),
        E("Madre aspetta il figlio", "Una madre aspetta un figlio che lavora ai magazzini.", "Foreshadow lavoratori mancanti.", None, "Le assenze notturne iniziano a pesare.", "Doveva tornare prima del buio.")
    ],
})
zones["Distretto residenziale"][2] = zones["Distretto residenziale"][1]

zones["Bassifondi"][1] = build_day({
    "Mattina": [
        E("Fila per zuppa", "Una piccola fila si forma davanti a una pentola comune.", "Povertà quotidiana.", None, None, "Oggi è più acqua che zuppa."),
        E("Marcia aiuta un bambino", "Marcia dà una moneta a un bambino e finge di non farlo.", "Marcia amata dal basso.", "Perception CD 12.", None, "Non dirlo a nessuno, soprattutto a me."),
        E("Orco mercenario insultato", "Un mezzorco viene insultato per aver preso lavoro di guardia.", "Tensione razziale.", "Diplomacy CD 13.", None, "Almeno lui mangia.")
    ],
    "Pomeriggio": [
        E("Piccolo furto", "Un ragazzo prova a rubare una mela e viene quasi preso.", "Colore e scelta morale.", "Perception CD 12.", None, None),
        E("Uomini di Aulus di passaggio", "Due uomini robusti attraversano il vicolo e tutti abbassano la voce.", "Introduce paura criminale.", "Sense Motive CD 14.", "Aulus ha presenza nei bassifondi.", "Non guardarli."),
        E("Racconto su carico sparito", "Un uomo dice di aver sentito di casse gettate o vendute altrove.", "Voce confusa.", None, "Le voci trasformano eventi reali in confusione.", "O rubano o buttano. Per noi cambia poco.")
    ],
    "Sera": [
        E("Canto di protesta", "Qualcuno canta una strofa imparata da Marcia.", "Ribellione culturale embrionale.", "Perform CD 12.", None, "Se il pane non scende, saliranno le pietre."),
        E("Debito riscosso male", "Un uomo viene minacciato per debiti piccoli.", "Criminalità quotidiana.", "Intimidation CD 13 per intervenire.", None, None),
        E("Guardie evitano il vicolo", "Due guardie passano davanti a un vicolo e scelgono un'altra strada.", "Governo debole nei bassifondi.", "Perception CD 12.", None, None)
    ],
    "Notte": [
        E("Fuoco in un barile", "Gruppi piccoli si scaldano attorno a un fuoco.", "Atmosfera.", None, None, None),
        E("Ombre sui tetti", "Qualcuno si muove sui tetti bassi.", "Tensione leggera.", "Perception CD 15.", None, None),
        E("Parola 'protezione'", "Due uomini discutono se pagare protezione a qualcuno.", "Indizio su controllo criminale.", "Perception CD 14.", "La protezione diventerà leva di Varro.", "Paghi prima di avere paura o dopo?")
    ],
})
zones["Bassifondi"][2] = zones["Bassifondi"][1]

zones["Distretto militare"][1] = build_day({
    "Mattina": [
        E("Addestramento reclute", "Reclute si allenano con bastoni.", "Colore militare.", None, None, "Più forte, non più bello."),
        E("Mezzorco in uniforme", "Un mezzorco viene trattato con rispetto dai soldati, ma guardato male dai civili.", "Tensione sociale specifica.", "Sense Motive CD 13.", None, None),
        E("Controllo armi", "Le armi vengono contate e segnate.", "Ordine militare.", "Perception CD 12.", None, None)
    ],
    "Pomeriggio": [
        E("Guardia privata respinta", "Una guardia privata viene fermata all'ingresso del distretto.", "Conflitto tra autorità pubblica e privata.", "Knowledge Local CD 14.", "Le guardie private non sono universalmente accettate.", "Qui non comandi tu."),
        E("Fabbro militare attende pezzi", "Il fabbro del distretto lamenta consegne mancanti.", "Collega produzione e logistica.", None, None, "Senza ferri, anche la disciplina zoppica."),
        E("Ufficiale annoiato", "Un ufficiale ascolta reclami e li rimanda al governo.", "Burocrazia.", None, None, "Non siamo magazzinieri.")
    ],
    "Sera": [
        E("Cambio pattuglia", "Pattuglie aumentano vicino a mercato e porto.", "Ordine crescente.", "Knowledge Local CD 12.", "La città si prepara a tensione sociale.", None),
        E("Soldati parlano di prezzi", "Soldati discutono del costo del pane.", "Mostra che anche i militari sentono la crisi.", None, None, "La paga è la stessa. Il pane no."),
        E("Rissa fermata subito", "Una rissa minore viene fermata con efficienza brutale.", "Contrasto col resto della città.", None, None, "Altra parola e dormite in cella.")
    ],
    "Notte": [
        E("Pattuglia doppia", "Una pattuglia doppia attraversa le strade verso il porto.", "Aumento sicurezza.", "Perception CD 12.", None, None),
        E("Uomo portato dentro", "Un uomo viene portato dentro per 'disturbo'.", "Ordine pubblico duro.", "Sense Motive CD 14.", None, "Ha parlato troppo forte."),
        E("Armi chiuse", "Un deposito d'armi viene chiuso con sigilli aggiuntivi.", "Preparazione al disordine.", "Disable Device CD 16 solo se vogliono rischiare.", "Il distretto teme furti o rivolte.", None)
    ],
})
zones["Distretto militare"][2] = zones["Distretto militare"][1]

zones["Cappella abbandonata"][1] = build_day({
    "Mattina": [
        E("Erbacce mosse", "Erbacce attorno alla cappella sono piegate da passaggi recenti.", "Atmosfera senza rivelazione.", "Survival CD 13.", None, None),
        E("Candela vecchia", "Una candela consumata è stata lasciata su un gradino.", "Ambiguità religiosa.", "Knowledge Religion CD 12.", None, None),
        E("Ragazzi che si sfidano", "Ragazzi entrano ridendo e scappano subito.", "Colore locale.", None, None, "Non ci entro più, giuro.")
    ],
    "Pomeriggio": [
        E("Mendicante addormentato", "Un mendicante dorme vicino all'altare rotto.", "Umano e triste.", None, None, None),
        E("Muro graffiato", "Graffi vecchi coprono una parete.", "Falso allarme simbolico.", "Investigation CD 14 per capire che sono vecchi e casuali.", None, None),
        E("Piccolo rifugio", "Qualcuno ha nascosto pane secco e una coperta.", "Uso umano, non culto.", "Perception CD 12.", None, None)
    ],
    "Sera": [
        E("Suono dal tetto", "Una tegola cade all'interno.", "Atmosfera.", "Perception CD 12.", None, None),
        E("Preghiera sussurrata", "Una donna prega da sola e se ne va appena arrivano altri.", "Dolore privato.", "Diplomacy CD 13.", None, "Non è posto per voi."),
        E("Ombra del campanile", "L'ombra del campanile rotto sembra tagliare la strada.", "Tono gotico leggero.", None, None, None)
    ],
    "Notte": [
        E("Lanterna spenta", "Una lanterna si spegne appena entrano.", "Atmosfera, non magia.", "Knowledge Arcana CD 12 per non rilevare aura.", None, None),
        E("Passi fuori", "Passi fuori dalla cappella si allontanano.", "Tensione leggera.", "Perception CD 15.", None, None),
        E("Gatto nero", "Un gatto nero esce da sotto un banco rotto.", "Falso spavento.", None, None, None)
    ],
})
zones["Cappella abbandonata"][2] = zones["Cappella abbandonata"][1]

zones["Foresta a nord-est"][1] = build_day({
    "Mattina": [
        E("Cervo immobile", "Un cervo resta immobile troppo a lungo prima di fuggire.", "Natura tesa.", "Survival CD 12.", None, None),
        E("Traccia di carretto", "Una traccia di carretto attraversa un sentiero secondario.", "Possibile pista logistica.", "Survival CD 13.", "Alcuni passaggi evitano le strade principali.", None),
        E("Lupi lontani", "Ululati lontani, più affamati che minacciosi.", "Foreshadow animali aggressivi.", None, None, None)
    ],
    "Pomeriggio": [
        E("Banditi inesperti", "Due banditi giovani osservano da lontano, ma non attaccano se non provocati.", "Pericolo leggero.", "Perception CD 14.", None, "Non sembrano ricchi."),
        E("Carro abbandonato", "Un carro ha una ruota rotta e nessun cadavere vicino.", "Mistero stradale minore.", "Investigation CD 13.", None, None),
        E("Silenzio improvviso", "Gli insetti tacciono per pochi secondi.", "Atmosfera.", "Perception CD 15.", None, None)
    ],
    "Sera": [
        E("Fuoco spento da poco", "Un piccolo campo è stato abbandonato da poco.", "Traccia di banditi o viaggiatori.", "Survival CD 14.", None, None),
        E("Animale ferito", "Una volpe ferita zoppica vicino al sentiero.", "Scelta morale.", "Handle Animal CD 13.", None, None),
        E("Voce tra gli alberi", "Una voce chiama un nome e poi tace.", "Tensione leggera.", "Perception CD 14.", None, None)
    ],
    "Notte": [
        E("Occhi nel buio", "Occhi animali riflettono la luce tra gli alberi.", "Pericolo naturale.", "Perception CD 13.", None, None),
        E("Ramo spezzato", "Un ramo si spezza dietro il gruppo.", "Possibile imboscata.", "Survival CD 15.", None, None),
        E("Bandito solitario", "Un bandito ferito chiede acqua e mente male sulla propria identità.", "Sociale/combattimento opzionale.", "Sense Motive CD 13.", "Banditi e disperati aumentano sulle strade.", "Non sono bandito. Sono... viandante armato.")
    ],
})
zones["Foresta a nord-est"][2] = zones["Foresta a nord-est"][1]

# ============================================================
# FILL MISSING DAY/PERIOD DATA BY REUSING DAY 1 WITH DAY 2 NOTES
# ============================================================

for zname, zdata in zones.items():
    for day in GIORNI:
        if day not in zdata or not zdata[day]:
            zdata[day] = zones[zname][1] if 1 in zones[zname] and zones[zname][1] else {}
        for period in PERIODI:
            if period not in zdata[day]:
                zdata[day][period] = zdata[1][period]

# ============================================================
# WRITE DOCX PER ZONE
# ============================================================

created_files = []

for zone_name, zone_data in zones.items():
    doc = setup_doc(f"Incontri casuali – {zone_name}")
    doc.add_paragraph(
        "Uso: incontri per Giorni 1–2, da usare se i player esplorano senza accettare quest principali. "
        "Non usarli tutti: scegline 1–2 quando serve ritmo, atmosfera o reattività della città."
    )
    doc.add_paragraph(f"Nota zona: {zone_data.get('note', '')}")

    for day in GIORNI:
        doc.add_heading(f"Giorno {day}", 1)
        for period in PERIODI:
            doc.add_heading(period, 2)
            encounters = zone_data[day][period]
            for i, enc in enumerate(encounters, start=1):
                add_encounter(doc, i, enc)

    filename = f"Incontri_{sanitize_filename(zone_name)}.docx"
    doc.save(filename)
    created_files.append(filename)

print("Documenti creati:")
for f in created_files:
    print(f)