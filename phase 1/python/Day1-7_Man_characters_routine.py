from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH


doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Routine NPC principali – Fase 1, giorni 1–7", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER


def h(text, level=1):
    doc.add_heading(text, level)


def p(text=""):
    doc.add_paragraph(text)


def add_table(headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, header in enumerate(headers):
        hdr[i].text = header
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value
    return table


h("Funzione del documento", 1)
p(
    "Questo documento raccoglie le routine dei principali NPC della fase 1 della campagna, cioe i giorni 1–7. "
    "Serve per permettere ai player di investigare liberamente, pedinare NPC, rubare piccoli oggetti, ascoltare conversazioni, "
    "intercettare incontri e collegare gradualmente i movimenti di Varro, Cassian, Aulus, Lucius Livius e Marcia."
)
p(
    "L’obiettivo non e creare binari, ma creare una citta viva. Se i player non seguono le quest, possono comunque ottenere informazioni osservando le routine. "
    "Le CD sono pensate per un party di basso livello: CD 12 facile, CD 15 media, CD 18 difficile, CD 21+ molto difficile."
)

h("Nota di coerenza generale", 1)
p(
    "Aulus non dovrebbe incontrare Varro direttamente in luoghi pubblici, altrimenti il collegamento diventa troppo evidente. "
    "Quando serve uno scambio, usa mercanti fedeli, servitori, messaggeri o passaggi indiretti. "
    "Cassian e Lucius Livius possono invece incontrarsi una volta in modo ufficiale al palazzo, perche entrambi operano dentro strutture formalmente legittime."
)
p(
    "Lucius Livius e il secondo in carica della Gilda dei Mercanti. Vive nel ceto medio, coordina mercanti corrotti insieme al fratello, "
    "e cerca di non apparire mai come il vero centro operativo. Non incontra mai Aulus. Incontra Varro una sola volta e Cassian una sola volta, "
    "entrambe le volte con coperture plausibili."
)

h("Gaius Varro – nobile mercante e regista politico", 1)
p(
    "Varro deve sembrare la persona piu normale tra i colpevoli. Il suo potere e proprio questo: si muove alla luce del sole, parla con mercanti, "
    "visita il tempio, cena con funzionari. I player devono poterlo vedere piu volte senza avere una prova vera."
)

add_table(
    ["Giorno", "Luogo e azione", "Cosa possono notare i player", "CD / prove"],
    [
        (
            "G1 mattina",
            "Casa nel distretto nobiliare. Colazione lunga, visite di servitori, contabile privato, abiti impeccabili.",
            "Sembra un nobile ricco ma ordinario. La servitu e sempre la stessa e molto addestrata.",
            "Knowledge Nobility CD 13: Varro e molto ricco. Sense Motive CD 16: i servitori sono troppo attenti a non parlare."
        ),
        (
            "G1 pomeriggio",
            "Piazza del mercato. Passeggia, parla con mercanti fedeli, finge interesse per i prezzi. Lascia messaggi brevi tramite strette di mano, biglietti piegati, frasi in codice.",
            "Alcuni mercanti si irrigidiscono o diventano piu rispettosi. Varro non compra quasi nulla: osserva.",
            "Perception CD 15: passaggio di biglietto. Sense Motive CD 17: non sono conversazioni casuali. Stealth CD 16 per pedinarlo senza essere notati."
        ),
        (
            "G1 sera",
            "Casa di Cassian. Cena tra nobili. Ufficialmente visita sociale.",
            "Se spiati da fuori, si sentono solo argomenti nobiliari: tasse, ordine, instabilita del porto.",
            "Perception CD 18 da esterno: 'i mercanti piccoli sono gia nel panico'. Stealth CD 18 per restare nei pressi."
        ),
        (
            "G2 mattina",
            "In casa. Riceve un sarto, un servo, forse un mercante fedele.",
            "Normale routine nobiliare.",
            "Perception CD 16: un servitore esce con una busta cerata."
        ),
        (
            "G2 pomeriggio/sera",
            "Fuori dalle mura, in viaggio. Probabile ispezione di proprieta, strada commerciale o contatto indiretto.",
            "Se seguito, sembra viaggio privato.",
            "Survival/Stealth CD 18 per seguirlo fuori citta. Fallimento: le guardie si accorgono."
        ),
        (
            "G3 mattina",
            "Rientro a casa. Stanco ma composto.",
            "Arriva prima che la citta sia pienamente attiva.",
            "Perception CD 15: carrozza con poca scorta, non eccessiva per un nobile."
        ),
        (
            "G3 pomeriggio/sera",
            "In casa, in attesa della consegna di Cassian/Marcus Livius. Non si espone.",
            "La casa sembra piu chiusa del solito.",
            "Perception CD 18: ingresso secondario usato da un uomo di fiducia. Sense Motive CD 16 sui servi: tensione."
        ),
        (
            "G4 mattina",
            "Casa. Controllo lettere, conti, ospiti minori.",
            "Prepara immagine pubblica.",
            "Knowledge Local CD 15: sta crescendo la sua presenza pubblica."
        ),
        (
            "G4 pomeriggio",
            "Tempio di Sarenrae. Fa donazione visibile ma non eccessiva. Parla con chierici e nobili devoti.",
            "Costruisce immagine da nobile responsabile.",
            "Sense Motive CD 18: la donazione e performativa. Religion CD 14: sa come comportarsi al tempio, ma non e devoto in modo caloroso."
        ),
        (
            "G4 sera",
            "Casa. Riceve notizie sui prezzi.",
            "Nulla di provabile.",
            "Perception CD 17: messaggero entra senza passare dalla porta principale."
        ),
        (
            "G5 mattina",
            "Casa. Prepara fase successiva.",
            "Routine blindata.",
            "Stealth CD 19 per avvicinarsi senza essere visti."
        ),
        (
            "G5 pomeriggio",
            "Piazza del mercato. Incontra Cassian in modo apparentemente casuale. Preparano fase giorni 6–7.",
            "Parlano in pubblico, ma molto poco. La parte vera e nei gesti e nei tempi.",
            "Perception CD 16: scambio di frase breve. Sense Motive CD 18: incontro non casuale. Perception CD 20: 'domani si stringe'."
        ),
        (
            "G5 sera",
            "Ceto medio, visita a un piccolo proprietario o referente del ceto medio da convincere.",
            "Varro inizia a cercare supporto fuori dalla nobiltà.",
            "Knowledge Local CD 15: quella famiglia ha influenza su artigiani/mercanti minori. Sense Motive CD 17: Varro offre protezione politica."
        ),
        (
            "G6 mattina",
            "Casa. Controlla reazioni al caos.",
            "Nessuna esposizione diretta.",
            "Nessuna prova speciale."
        ),
        (
            "G6 pomeriggio",
            "Piazza mercato, osserva il caos. Lascia messaggio a mercanti fedeli.",
            "Non appare preoccupato. Sembra quasi studiare il panico.",
            "Sense Motive CD 17: la sua calma e strana. Perception CD 16: messaggio passato a mercante fedele."
        ),
        (
            "G6 sera",
            "Casa. Riceve aggiornamenti.",
            "Entrano servitori non abituali.",
            "Perception CD 18: due servitori non abituali portano documenti o messaggi."
        ),
        (
            "G7 mattina",
            "Tempio di Sarenrae. Cerca immagine pubblica di pieta mentre Cassian prepara tax enforcement.",
            "Varro si mostra lontano dalla violenza fiscale.",
            "Sense Motive CD 18: sta costruendo alibi sociale."
        ),
        (
            "G7 pomeriggio",
            "Piazza mercato. Osserva effetti della tassazione selettiva.",
            "I mercanti fedeli sembrano meno spaventati.",
            "Knowledge Local CD 16: pattern tra chi viene colpito e chi no."
        ),
        (
            "G7 sera",
            "Casa, ospita Cassian.",
            "Chiusura del ciclo.",
            "Perception CD 19: Cassian arriva tardi, con documenti."
        ),
    ]
)

h("Discorsi ascoltabili di Varro", 2)
for line in [
    "\"In tempi instabili, la citta ha bisogno di mani ferme.\"",
    "\"I piccoli mercanti soffrono perche nessuno coordina il flusso delle merci.\"",
    "\"Un uomo solo non puo salvare Roma, certo. Ma un uomo con i giusti alleati puo evitare il peggio.\"",
    "\"Non tutti meritano protezione allo stesso modo. Alcuni la sprecano.\"",
    "\"La carita non basta. Serve ordine.\"",
]:
    p(line)


h("Cassian Luro – funzionario nobile e braccio istituzionale", 1)
p(
    "Cassian e il volto istituzionale sporco. Deve sembrare meno carismatico di Varro, ma piu pericoloso perche ha timbri, guardie, documenti e accesso al governo."
)

add_table(
    ["Giorno", "Luogo e azione", "Cosa possono notare", "CD / prove"],
    [
        (
            "G1 mattina/pomeriggio",
            "Palazzo del governo. Atti, registri, colloqui con funzionari minori.",
            "E un funzionario rispettato, non un mercante.",
            "Knowledge Nobility/Government CD 13: Cassian ha potere reale."
        ),
        (
            "G1 sera",
            "Casa sua, ospita Varro. Cena nobile.",
            "Ufficialmente normale.",
            "Perception CD 18: si parla di pressioni sui magazzini."
        ),
        (
            "G2 mattina",
            "Piazza mercato. Lascia messaggio a mercante fedele.",
            "Sembra controllo amministrativo.",
            "Perception CD 15: scambio biglietto. Sense Motive CD 16: il mercante lo teme."
        ),
        (
            "G2 pomeriggio",
            "Il Veliero. Posta quest per giorno 3 o parla con intermediari.",
            "Strano, ma plausibile: il Veliero e luogo strategico per quest board.",
            "Knowledge Local CD 14: comprende che il luogo scelto da Cassian massimizza visibilita."
        ),
        (
            "G2 sera",
            "Casa. Scrive o riceve documenti.",
            "Nessuna esposizione diretta.",
            "Stealth CD 18 per sorveglianza."
        ),
        (
            "G3 mattina",
            "Palazzo del governo. Prepara copertura burocratica.",
            "Firma documenti per trasporto.",
            "Disable Device/Sleight of Hand CD 20 per rubare copia."
        ),
        (
            "G3 pomeriggio/sera",
            "Consegna/trasporto. Coordina passaggi e documenti; Marcus Livius esegue l’incarico operativo.",
            "La catena di comando e volutamente confusa.",
            "Sense Motive CD 17: Cassian vuole comandare abbastanza da dirigere, ma non abbastanza da essere accusato."
        ),
        (
            "G4 mattina",
            "Palazzo del governo. Sistema tracce del giorno 3.",
            "Documenti protocollati in modo frettoloso.",
            "Knowledge Government CD 16: documenti ordinati in modo sospetto."
        ),
        (
            "G4 pomeriggio",
            "Tempio di Sarenrae. Si mostra in parallelo a Varro.",
            "Cerca rispettabilita.",
            "Religion CD 13: comportamento formale ma freddo."
        ),
        (
            "G4 sera",
            "Distretto militare. Parla con ufficiali/guardie.",
            "Prepara futura enforcement.",
            "Perception CD 17: 'servono uomini affidabili, non idealisti'."
        ),
        (
            "G5 mattina",
            "Palazzo del governo. Raccoglie lamentele e le gira contro la gilda.",
            "Sa gia cosa vuole sentire.",
            "Sense Motive CD 16: orienta le risposte degli altri."
        ),
        (
            "G5 pomeriggio",
            "Piazza mercato, incontro con Varro.",
            "Molto breve, apparentemente casuale.",
            "Perception CD 16, Sense Motive CD 18."
        ),
        (
            "G5 sera",
            "Casa. Prepara atti.",
            "Nessuna esposizione diretta.",
            "Nessuna prova speciale."
        ),
        (
            "G6 mattina",
            "Palazzo: incolpa la gilda per monete false e negligenza.",
            "Crea narrativa ufficiale.",
            "Knowledge Local CD 16: sta scaricando colpe. Sense Motive CD 17: parla come se il verdetto fosse gia deciso."
        ),
        (
            "G6 pomeriggio",
            "Porto, parla con marinai corruttibili.",
            "Usa intermediari, non minaccia direttamente.",
            "Diplomacy/Perception CD 16: marinai ricevono denaro o promessa."
        ),
        (
            "G6 sera",
            "Palazzo, introduce la Verifica Straordinaria di Regolarita Commerciale.",
            "Misura ufficiale che di fatto diventa tassazione selettiva.",
            "Knowledge Government CD 18: misure colpiscono solo certi operatori."
        ),
        (
            "G7 mattina",
            "Il Veliero, posta tax enforcement.",
            "Si mostra ufficiale e legittimo.",
            "Sense Motive CD 15: il testo e legale ma intimidatorio."
        ),
        (
            "G7 pomeriggio",
            "Tax enforcement. Supervisiona o appare brevemente.",
            "Evita mercanti protetti.",
            "Perception CD 16: pattern nella scelta dei bersagli."
        ),
        (
            "G7 sera",
            "Ospite da Varro.",
            "Fine coordinamento.",
            "Stealth CD 19 per osservare."
        ),
    ]
)

h("Discorsi ascoltabili di Cassian", 2)
for line in [
    "\"La legge non e crudele. E precisa.\"",
    "\"Chi e in regola non ha nulla da temere.\"",
    "\"La gilda ha avuto troppe liberta.\"",
    "\"Il porto e diventato una bocca senza denti: entra tutto, si perde tutto.\"",
    "\"L’ordine costa. Chi non paga, non lo merita.\"",
]:
    p(line)


h("Aulus – capo operativo criminale e intermediario sporco", 1)
p(
    "Aulus e il ponte tra criminalita, minacce e operazioni sporche. Non deve sembrare subito il braccio di Varro. "
    "Riceve messaggi da mercanti fedeli, Cassian o intermediari, ma non incontra Varro direttamente in modo evidente."
)

add_table(
    ["Giorno", "Luogo e azione", "Cosa possono notare", "CD / prove"],
    [
        (
            "G1 mattina",
            "Bassifondi. Controlla bande, debiti e uomini locali.",
            "Ha autorita criminale.",
            "Knowledge Local CD 14: e temuto. Sense Motive CD 15: chi parla di lui abbassa la voce."
        ),
        (
            "G1 pomeriggio",
            "Bassifondi, da istruzioni alla banda.",
            "Prepara piccoli incarichi, sorveglianza, minacce.",
            "Stealth CD 17: 'non fate casino al porto, solo occhi aperti'."
        ),
        (
            "G1 sera",
            "Piazza mercato, ritira messaggio tramite mercante fedele o servo.",
            "Collegamento indiretto.",
            "Perception CD 18: scambio. Sense Motive CD 17: non e compravendita."
        ),
        (
            "G2 mattina",
            "Fuori mura, controlla movimenti mercantili.",
            "Sembra bandito o contrabbandiere.",
            "Survival CD 16 per seguire tracce."
        ),
        (
            "G2 pomeriggio",
            "Mercato nero, prende monete false e tasta territorio.",
            "Conosce gia gente sotto, ma non e padrone del luogo.",
            "Knowledge Local CD 18: non e residente, e cliente pericoloso."
        ),
        (
            "G2 sera",
            "Bassifondi, pianifica.",
            "Distribuisce incarichi.",
            "Stealth CD 17: 'domani le monete devono sembrare gia in giro'."
        ),
        (
            "G3 mattina",
            "Vicino al tempio o strada verso palazzo. Intercetta il flusso della consegna tramite intermediario.",
            "Borsa o pacco passato di mano, non incontro diretto con Varro.",
            "Perception CD 19: borsa passata di mano. Appraise CD 18 su monete se intercettate."
        ),
        (
            "G3 pomeriggio",
            "Piazza mercato, fa circolare monete false.",
            "Compra piccoli oggetti, paga troppo in fretta.",
            "Appraise CD 16: monete sospette. Sense Motive CD 15: non gli interessa cio che compra."
        ),
        (
            "G3 sera",
            "Bassifondi, distribuisce monete false e insegna a riconoscerle.",
            "Addestra i suoi a non restare fregati dalle false.",
            "Stealth CD 18: 'queste le date, non le prendete'."
        ),
        (
            "G4 mattina",
            "Bassifondi.",
            "Controllo uomini.",
            "Nessuna prova speciale."
        ),
        (
            "G4 pomeriggio",
            "Distretto magazzini, minaccia magazzinieri.",
            "Non ruba: mette pressione.",
            "Perception CD 15: magazziniere tremante. Sense Motive CD 16: paura di Aulus."
        ),
        (
            "G4 sera",
            "Bassifondi.",
            "Rientra.",
            "Nessuna prova speciale."
        ),
        (
            "G5 mattina/pomeriggio",
            "Fuori mura, ronda e controlla passaggi.",
            "Si prepara a mosse piu violente.",
            "Survival CD 15: tracce di uomini armati."
        ),
        (
            "G5 sera",
            "Bassifondi.",
            "Riunione breve.",
            "Stealth CD 17: 'dal giorno dopo si offre protezione'."
        ),
        (
            "G6 mattina",
            "In citta, offre protezione ai mercanti.",
            "Estorsione mascherata.",
            "Sense Motive CD 14: protezione significa minaccia."
        ),
        (
            "G6 pomeriggio",
            "Porto, assicura che nessuno veda Cassian.",
            "Uomini piazzati a guardia dei punti ciechi.",
            "Perception CD 17: troppi uomini fermi senza motivo."
        ),
        (
            "G6 sera",
            "Bassifondi.",
            "Resoconto.",
            "Nessuna prova speciale."
        ),
        (
            "G7 mattina",
            "Bassifondi.",
            "Prepara pressioni.",
            "Nessuna prova speciale."
        ),
        (
            "G7 pomeriggio",
            "Piazza mercato, offre protezione a mercanti non fedeli con minacce.",
            "E ormai piu visibile.",
            "Sense Motive CD 14. Intimidation CD 15 per opporsi senza far partire fight."
        ),
        (
            "G7 sera",
            "Bassifondi, incontro con agenti.",
            "Decide chi colpire dopo.",
            "Stealth CD 19: nomi di mercanti o quartieri."
        ),
    ]
)

h("Discorsi ascoltabili di Aulus", 2)
for line in [
    "\"Protezione non e una tassa. E un favore che ti conviene accettare.\"",
    "\"Le monete false sono quelle che ti restano in mano. Quelle buone sono quelle che dai via.\"",
    "\"Non fate gli eroi al porto. Guardate, ricordate, poi tornate.\"",
    "\"Se qualcuno chiede troppo, gli dite che gli ordini vengono dall’alto. Non dite quale alto.\"",
    "\"La fame rende la gente educata. Basta aspettare.\"",
]:
    p(line)


h("Lucius Livius – secondo in carica della Gilda dei Mercanti", 1)
p(
    "Lucius Livius vive nel ceto medio ed e il secondo in carica della Gilda dei Mercanti. Non e un nobile, ma sa parlare con i nobili. "
    "Non e un criminale di strada, ma coordina mercanti corrotti e copre parte delle irregolarita della gilda. "
    "Il suo ruolo e mantenere la gilda apparentemente funzionale mentre alcuni mercanti fedeli a Varro ricevono protezione, precedenza o copertura."
)
p(
    "Lucius incontra Varro una sola volta, in modo privato e plausibile. Incontra Cassian una sola volta al palazzo, dopo le accuse di negligenza. "
    "Non incontra mai Aulus. Questo e importante: Lucius deve sembrare il lato pulito/corporativo della corruzione, non il lato violento."
)

add_table(
    ["Giorno", "Luogo e azione", "Cosa possono notare", "CD / prove"],
    [
        (
            "G1 mattina",
            "Casa nel ceto medio. Colazione rapida, poi controllo di registri personali prima di uscire.",
            "Vive bene, ma non da nobile. La casa e ordinata, piena di carte e piccole sicurezze.",
            "Perception CD 15: messaggero della gilda arriva presto. Knowledge Local CD 13: Lucius e rispettato tra i mercanti medi."
        ),
        (
            "G1 pomeriggio",
            "Sede della Gilda dei Mercanti, distretto magazzini. Coordina turni, carichi e venditori minori.",
            "Sembra un amministratore efficiente.",
            "Sense Motive CD 16: evita di rispondere su certi carichi. Profession Merchant/Appraise CD 15: alcune priorita non sono normali."
        ),
        (
            "G1 sera",
            "Taverna del ceto medio con due mercanti corrotti.",
            "Incontro informale, non criminale in apparenza.",
            "Perception CD 17: 'non fatevi trovare con scorte scoperte'. Sense Motive CD 16: stanno pianificando copertura, non commercio."
        ),
        (
            "G2 mattina",
            "Gilda dei Mercanti. Riceve lamentele da mercanti colpiti dai ritardi.",
            "Ascolta tutti, ma prende seriamente solo alcuni.",
            "Sense Motive CD 15: finge imparzialita. Knowledge Local CD 16: i mercanti fedeli a Varro ricevono risposte piu rapide."
        ),
        (
            "G2 pomeriggio",
            "Magazzini. Controlla registri e ordini di scarico. Parla con il capo magazziniere.",
            "Cerca di rendere gli errori logistici plausibili.",
            "Investigation CD 16: registri ordinati troppo bene. Perception CD 15: un foglio viene nascosto."
        ),
        (
            "G2 sera",
            "Casa. Incontro breve con il fratello, altro coordinatore dei mercanti corrotti.",
            "Si dividono nomi, compiti e coperture.",
            "Stealth CD 18 per ascoltare. Perception CD 18: 'i fedeli non devono sembrare immuni'."
        ),
        (
            "G3 mattina",
            "Sede della Gilda. Gestisce tensioni per la quest di mediazione/trasporto.",
            "Non partecipa direttamente al piano di Cassian, ma lo rende amministrativamente possibile.",
            "Knowledge Local CD 16: alcune autorizzazioni passano dalla gilda troppo in fretta."
        ),
        (
            "G3 pomeriggio",
            "Magazzini. Parla con mercanti corrotti e piccoli venditori.",
            "Distribuisce istruzioni mascherate da consigli commerciali.",
            "Sense Motive CD 17: sta coordinando versioni comuni. Perception CD 16: un mercante gli consegna una lista."
        ),
        (
            "G3 sera",
            "Ceto medio, cena privata con il fratello e un mercante fedele a Varro.",
            "Si parla di danni controllati e colpe da scaricare.",
            "Stealth CD 18: 'gli errori devono sembrare errori'. Fallimento: una guardia privata li nota."
        ),
        (
            "G4 mattina",
            "Sede della Gilda. Prepara risposta ufficiale a lamentele sui prezzi.",
            "Tono burocratico e difensivo.",
            "Profession Merchant CD 15: i numeri non giustificano tutti gli aumenti. Sense Motive CD 16: Lucius sa di mentire parzialmente."
        ),
        (
            "G4 pomeriggio",
            "Mercato e magazzini. Controlla che i venditori corrotti mantengano una linea comune.",
            "Parla poco, ascolta molto.",
            "Perception CD 15: tre mercanti ripetono la stessa frase: 'sono solo ritardi'."
        ),
        (
            "G4 sera",
            "Casa nel ceto medio. Riceve messaggio da un servo o uomo della gilda.",
            "Si preoccupa delle prime voci su monete e carichi.",
            "Perception CD 17: brucia un biglietto nel braciere."
        ),
        (
            "G5 mattina",
            "Gilda dei Mercanti. Riunione interna. Lucius spinge per non accusare apertamente nessuno.",
            "Cerca di tenere unita la gilda mentre alcuni membri sono corrotti.",
            "Sense Motive CD 17: sta proteggendo alcuni nomi. Diplomacy CD 16: un mercante non fedele può lamentarsi con i player."
        ),
        (
            "G5 pomeriggio",
            "Incontro unico con Varro nel ceto medio o in un ufficio privato di un mercante. Deve sembrare consultazione commerciale.",
            "Varro non lo tratta da servo, ma da ingranaggio utile. Lucius e rispettoso ma teso.",
            "Stealth CD 19 per ascoltare. Perception CD 18: scambio di lista. Sense Motive CD 18: Lucius teme il fallimento piu della colpa."
        ),
        (
            "G5 sera",
            "Casa. Discussione col fratello. Preparano copertura per fase giorni 6–7.",
            "Si concentrano su quali mercanti sacrificare come capri espiatori.",
            "Perception CD 18: 'due nomi bastano a calmare Cassian'."
        ),
        (
            "G6 mattina",
            "Palazzo del governo. Incontro unico con Cassian dopo le accuse di negligenza alla gilda.",
            "Lucius difende la gilda, ma concede abbastanza da sembrare collaborativo.",
            "Sense Motive CD 17: Cassian lo sta schiacciando politicamente. Knowledge Government CD 16: l’incontro crea base per tassazione selettiva."
        ),
        (
            "G6 pomeriggio",
            "Gilda dei Mercanti. Riporta ai mercanti la pressione del governo.",
            "Usa la minaccia di Cassian per spingere i mercanti corrotti a obbedire meglio.",
            "Perception CD 16: 'o vi allineate, o vi usano come prova'."
        ),
        (
            "G6 sera",
            "Taverna del ceto medio. Incontro con il fratello e due mercanti fedeli a Varro.",
            "Decidono come presentare pubblicamente la gilda.",
            "Stealth CD 18: 'la gilda deve sembrare vittima, non complice'."
        ),
        (
            "G7 mattina",
            "Gilda dei Mercanti. Riceve notizia della tax enforcement.",
            "Finge indignazione, ma non sorpresa.",
            "Sense Motive CD 16: indignazione preparata. Knowledge Local CD 16: alcuni mercanti erano gia pronti."
        ),
        (
            "G7 pomeriggio",
            "Piazza mercato e magazzini. Cerca di calmare mercanti colpiti e proteggere quelli fedeli.",
            "Si muove tra caos e controllo.",
            "Perception CD 17: visita prima i mercanti fedeli. Diplomacy CD 15 con mercanti colpiti: possono parlare male di lui."
        ),
        (
            "G7 sera",
            "Casa nel ceto medio. Con il fratello, fa bilancio dei danni.",
            "Non e felice: capisce che la situazione sta diventando instabile.",
            "Sense Motive CD 18 se incontrato: teme che Aulus e Cassian rendano la situazione troppo violenta."
        ),
    ]
)

h("Il fratello di Lucius Livius", 2)
p(
    "Il fratello di Lucius non deve necessariamente avere lo stesso livello di dettaglio, ma e utile come estensione operativa. "
    "Si occupa dei contatti con mercanti corrotti di livello piu basso, mentre Lucius mantiene faccia pubblica e legami istituzionali."
)
p("Nome consigliato: Decimus Livius.")
p("Ruolo: coordinatore secondario dei mercanti corrotti, piu pratico e meno elegante di Lucius.")
p("Descrizione breve: uomo del ceto medio ben vestito ma senza lusso, mani sempre macchiate d’inchiostro, sguardo stanco, voce bassa.")
p(
    "Carattere: pragmatico, nervoso, meno ideologico di Lucius. Non crede nel grande piano politico di Varro; crede solo che stare dalla parte del vincitore "
    "sia meglio che essere schiacciati."
)

h("Discorsi ascoltabili di Lucius Livius", 2)
for line in [
    "\"La gilda non puo permettersi panico. Il panico costa piu del grano.\"",
    "\"Un ritardo e un errore. Dieci ritardi sono una storia da raccontare bene.\"",
    "\"Non proteggo nessuno. Coordino priorita.\"",
    "\"Se Cassian vuole colpevoli, gliene daremo di abbastanza piccoli da non far tremare il tavolo.\"",
    "\"Varro capisce una cosa che molti mercanti ignorano: la paura va amministrata, non subita.\"",
]:
    p(line)


h("Marcia – bardo, tiefling nascosta e coscienza sociale nascente", 1)
p(
    "Marcia deve essere il cuore morale della fase 1: presente, visibile, utile, ma non ancora capo ribelle. "
    "Sta diventando consapevole. Il trucco e farla comparire spesso senza sembrare che stia aspettando i player."
)

add_table(
    ["Giorno", "Luogo e azione", "Cosa possono notare", "CD / prove"],
    [
        (
            "G1 mattina",
            "Il Veliero, posta quest; poi piazza mercato, performa.",
            "E carismatica e non facile da ignorare. Sembra umana grazie all’anello.",
            "Perception CD 18: anello insolito. Arcana CD 19: illusione minore o alterazione."
        ),
        (
            "G1 pomeriggio",
            "Ceto medio, aiuta bisognosi.",
            "Fa carita concreta, non prediche.",
            "Sense Motive CD 13: e sincera."
        ),
        (
            "G1 sera",
            "Mercato nero, casa.",
            "Non facile da seguire.",
            "Stealth/Survival CD 18 per seguirla fino al pozzo; senza accesso si fermano."
        ),
        (
            "G2 mattina",
            "Piazza mercato, performa.",
            "Canzoni piu leggere, ma con taglio sociale.",
            "Knowledge Local CD 14: prende in giro ricchi senza nominarli."
        ),
        (
            "G2 pomeriggio",
            "Chiede cibo buttato ai banchi.",
            "Alcuni la aiutano, altri la scacciano.",
            "Diplomacy CD 12 per aiutarla."
        ),
        (
            "G2 sera",
            "Quest Pane prima del tramonto.",
            "Test morale per i player.",
            "Se aiutano senza chiedere troppo, +fiducia."
        ),
        (
            "G3 mattina",
            "Piazza mercato.",
            "Osserva prezzi e reazioni.",
            "Sense Motive CD 15: sta raccogliendo piu di quanto sembri."
        ),
        (
            "G3 pomeriggio",
            "Bassifondi, aiuta chi non ha riparo.",
            "Si espone tra poveri e criminali minori.",
            "Knowledge Local CD 13: e conosciuta e rispettata."
        ),
        (
            "G3 sera",
            "Quest Una stanza per chi non puo tornare.",
            "Morale/legalita.",
            "Se i player scelgono soluzione umana, +fiducia."
        ),
        (
            "G4 mattina",
            "Piazza mercato, parla con mercanti.",
            "Non tutti le danno retta; alcuni si.",
            "Diplomacy/Perception CD 15: alcuni mercanti le raccontano prezzi strani."
        ),
        (
            "G4 pomeriggio",
            "Bassifondi.",
            "Verifica effetti della fame.",
            "Heal/Medicine CD 13: nota malnutrizione crescente."
        ),
        (
            "G4 sera",
            "Continua quest/rifugi.",
            "Puo incontrare player.",
            "Nessuna prova speciale."
        ),
        (
            "G5 mattina",
            "Distretto magazzini, parla con magazzinieri.",
            "Comincia vera indagine.",
            "Stealth CD 16 per notare che anche lei indaga. Sense Motive CD 14: i magazzinieri si fidano piu di lei che dei player."
        ),
        (
            "G5 pomeriggio",
            "Indaga sul mercato strano.",
            "Controlla chi vende, chi non vende, chi ha scorte.",
            "Knowledge Local CD 16: sta cercando pattern."
        ),
        (
            "G5 sera",
            "Mercato nero, casa.",
            "Rientra.",
            "Seguirla e pericoloso senza permesso."
        ),
        (
            "G6 mattina",
            "Raccoglie voci in citta.",
            "E meno performativa, piu seria.",
            "Sense Motive CD 15: sta cambiando tono."
        ),
        (
            "G6 pomeriggio",
            "Ceto medio, prega o si raccoglie fuori da un luogo minore, non al tempio.",
            "Non entra al tempio perche l’anello magico e la sua natura la mettono a rischio.",
            "Arcana CD 18 sull’anello. Religion CD 15: non e divieto ufficiale, ma rischio sociale/magico."
        ),
        (
            "G6 notte",
            "Bassifondi, carita e conferma sospetti.",
            "Piu rischioso.",
            "Se i player la aiutano, molta fiducia."
        ),
        (
            "G7 mattina",
            "Pedina Varro ma si blocca prima del tempio.",
            "Non puo seguirlo al tempio senza esporsi.",
            "Perception CD 16: lei osserva Varro. Arcana CD 18: paura legata all’anello."
        ),
        (
            "G7 pomeriggio",
            "Pedina Varro in piazza mercato.",
            "Comincia a collegare Varro ai mercanti.",
            "Stealth CD 16 per notare lei; Sense Motive CD 17: e arrabbiata ma controllata."
        ),
        (
            "G7 sera",
            "Bassifondi, distribuisce cibo.",
            "Sempre piu politica.",
            "Se i player hanno malmenato gente nella tax enforcement, qui puo tagliare i ponti."
        ),
    ]
)

h("Discorsi ascoltabili di Marcia", 2)
p("Giorni 1–2, tono da bardo:")
for line in [
    "\"Una citta che butta pane non e povera. E stupida.\"",
    "\"Cantare costa meno che mangiare, quindi oggi canto io e mangiate voi.\"",
    "\"Se il mare porta pesce e il porto porta grano, qualcuno mi deve spiegare perche i bambini mangiano acqua calda.\"",
]:
    p(line)

p("Giorni 3–5, tono piu serio:")
for line in [
    "\"Non e fame. Non ancora. E il rumore che fa la fame quando si sta avvicinando.\"",
    "\"I mercanti mentono, i nobili sorridono, i poveri contano le briciole. Qualcuno sta vincendo.\"",
    "\"Non mi interessa se e legale. Mi interessa chi resta fuori stanotte.\"",
]:
    p(line)

p("Giorni 6–7, tono politico nascente:")
for line in [
    "\"Quando la legge arriva solo nei bassifondi, non e legge. E bastone.\"",
    "\"Se Varro aiuta tanto la citta, perche la citta peggiora ogni volta che lui sorride?\"",
    "\"Ci sono uomini che vendono protezione dopo aver rotto le porte.\"",
]:
    p(line)


h("Routine incrociate e opportunita per i player", 1)
add_table(
    ["Giorno", "Opportunita principale", "Possibile scoperta", "Rischio"],
    [
        ("G1", "Pedinare Varro al mercato", "passa messaggi ai mercanti fedeli", "guardie private notano i player"),
        ("G1", "Spiare cena Varro-Cassian", "parole vaghe su pressione economica", "arresto sociale se scoperti nel distretto nobiliare"),
        ("G1", "Seguire Lucius nella gilda", "alcuni mercanti ricevono trattamento preferenziale", "la gilda li identifica come ficcanaso"),
        ("G2", "Seguire Cassian al Veliero", "quest giorno 3 non e neutra", "Cassian li ricorda"),
        ("G2", "Seguire Aulus al mercato nero", "Aulus compra monete false", "ingresso troppo pericoloso senza contatto"),
        ("G2", "Osservare Lucius ai magazzini", "registri troppo ordinati e fogli nascosti", "magazzinieri corrotti avvisano Lucius"),
        ("G3", "Osservare Marcus Livius", "alcune casse non sono in lista", "Marcus si chiude se pressato"),
        ("G3", "Controllare monete in mercato", "false gia in circolo", "accusare la persona sbagliata"),
        ("G3", "Pedinare Lucius la sera", "il fratello coordina mercanti corrotti", "guardia privata o mercante li nota"),
        ("G4", "Tempio: Varro e Cassian", "immagine pubblica coordinata", "nessuna prova vera"),
        ("G4", "Magazzini: Aulus", "minacce ai lavoratori", "fight/agguato"),
        ("G4", "Seguire Lucius tra mercato e magazzini", "frase ricorrente tra mercanti: 'sono solo ritardi'", "i mercanti iniziano a mentire ai player"),
        ("G5", "Marcia nei magazzini", "anche lei sta investigando", "puo diffidare se i player sembrano servi dei nobili"),
        ("G5", "Varro-Cassian al mercato", "preparano stretta successiva", "alta sorveglianza"),
        ("G5", "Incontro unico Varro-Lucius", "la gilda e parte della copertura", "prova difficile, rischio alto"),
        ("G6", "Incontro unico Cassian-Lucius", "la gilda diventa capro espiatorio parziale", "palazzo del governo, rischio legale"),
        ("G7", "Lucius durante tax enforcement", "finge sorpresa, ma protegge mercanti fedeli", "i mercanti colpiti possono reagire male"),
    ]
)

h("CD generali per investigazione libera", 1)
add_table(
    ["Azione", "CD base", "Successo", "Fallimento"],
    [
        ("Pedinare NPC in zona affollata", "15", "seguono senza essere visti", "l’NPC cambia strada o una guardia nota"),
        ("Pedinare NPC importante", "18", "vedono incontro o destinazione", "vengono ricordati/segnati"),
        ("Ascoltare conversazione pubblica", "14", "frase utile ma incompleta", "solo rumore"),
        ("Ascoltare conversazione privata", "18", "frase concreta", "rischio scoperta"),
        ("Rubare biglietto/oggetto piccolo", "17", "ottengono indizio", "sospetto o inseguimento"),
        ("Capire se incontro e casuale", "16", "notano pattern", "sembra normale"),
        ("Capire paura di un NPC", "14", "capiscono che mente per paura", "NPC si chiude"),
        ("Capire di chi ha paura", "18", "Varro/Cassian/Aulus/gilda", "informazione parziale"),
        ("Corrompere testimone povero", "12–15", "parla", "chiede protezione o altri soldi"),
        ("Corrompere funzionario", "18–22", "accesso serio", "possibile ricatto"),
        ("Analizzare registri mercantili", "15–18", "pattern di precedenze e carichi", "interpretazione incompleta o dati falsati"),
        ("Confrontare prezzi tra mercanti", "14–16", "alcuni sembrano protetti", "sembra solo crisi economica"),
    ]
)

h("Note finali per il DM", 1)
p(
    "Queste routine non devono essere recitate tutte. Servono come base se i player decidono di indagare liberamente. "
    "Se seguono le quest, usa solo i pezzi che emergono naturalmente. Se pedinano, rubano, ascoltano o interrogano, scegli la routine del giorno e mostra loro un frammento coerente."
)
p(
    "Lucius Livius deve sembrare meno colpevole di Aulus e meno potente di Cassian, ma piu centrale nella copertura mercantile. "
    "La sua colpa e amministrativa, commerciale e politica: rende plausibile l’ingiustizia. Non minaccia direttamente, non picchia, non incontra Aulus. "
    "Proprio per questo puo essere piu difficile da accusare."
)
p(
    "La cosa importante e mantenere livelli diversi di corruzione: Varro muove il disegno politico, Cassian lo rende istituzionale, Lucius lo rende commerciale, "
    "Aulus lo rende violento, Marcia lo osserva dal basso e comincia a trasformare rabbia in coscienza politica."
)

doc.save("Routine_NPC_Fase_1_Giorni_1_7.docx")
print("Documento creato: Routine_NPC_Fase_1_Giorni_1_7.docx")