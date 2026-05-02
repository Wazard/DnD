from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Marcia's Plan – Phase 1", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione del documento: questo piano definisce il comportamento di Marcia nei primi 10 giorni della campagna. "
    "Marcia non è ancora la capa dei ribelli. Nei primi giorni è una barda popolare, visibile e amata; poi diventa sempre più consapevole "
    "che la crisi non è solo economica, ma politica. La sua fase vera sarà la Fase 2, ma la sua evoluzione deve iniziare organicamente "
    "già nella Fase 1."
)

doc.add_heading("Identità di Marcia", 1)
doc.add_paragraph(
    "Marcia è una donna bardo tiefling sui trent’anni. In questa zona del mondo i tiefling sono rari e guardati con sospetto, "
    "quindi usa un anello magico per apparire umana. Questo dettaglio non deve essere rivelato presto: i player devono prima conoscerla "
    "come persona, non come mistero."
)
doc.add_paragraph(
    "Il suo aspetto umano è elegante ma non ricco. Indossa abiti con stile, tagliati bene, ma di qualità scadente o consumata. "
    "La sua portanza è insolita: parla e si muove come qualcuno cresciuto in un ambiente più alto della strada. Questo crea contrasto "
    "con il fatto che sia amata nei bassifondi e vicina al popolo."
)
doc.add_paragraph(
    "Marcia non è facile da ignorare. Dove passa, la gente reagisce: i bambini la seguono, i poveri le sorridono, alcuni mercanti si irrigidiscono, "
    "i lavoratori abbassano la voce per ascoltarla."
)

doc.add_heading("Ruolo generale nei primi 10 giorni", 1)
doc.add_paragraph(
    "Marcia è il barometro sociale della città. Non risolve quest, non spiega il piano di Varro, non guida i player. "
    "Il suo ruolo è mostrare l’effetto umano della crisi: fame, rabbia, ingiustizia, umiliazione. I player devono poterla incontrare come NPC normale, "
    "farci amicizia o rovinarci il rapporto attraverso le proprie scelte."
)
doc.add_paragraph(
    "La sua traiettoria interna è: Giorni 1–2: la città è ingiusta, ma lo è sempre stata. Giorni 3–5: qualcuno sta usando l’ingiustizia come strumento. "
    "Giorni 6–7: le istituzioni non salveranno la gente. Giorni 8–9: la rabbia arriverà comunque; o la organizziamo, o altri la useranno contro di noi. "
    "Giorno 10: Varro può essere fermato, ma il sistema che lo ha prodotto resta."
)

doc.add_heading("Giorni 1–2: presenza pubblica, carità, ascolto", 1)

doc.add_heading("Giorno 1", 2)
doc.add_paragraph(
    "Marcia canta in piazza, al mercato o vicino al Veliero. La sua musica è popolare, ironica, non ancora apertamente rivoluzionaria. "
    "Fa carità con quello che raccoglie: pane, monete, piccoli favori. Deve sembrare una figura viva della città, non un NPC importante messo lì per spiegare la trama."
)
doc.add_paragraph(
    "Cosa fa: canta per raccogliere offerte; distribuisce parte delle offerte a poveri e bambini; scherza con venditori, scaricatori e passanti; "
    "osserva chi paga, chi non paga, chi ha fame, chi finge di non vedere."
)
doc.add_paragraph("Frase possibile:")
doc.add_paragraph("\"Io canto per chi paga, ma ascolto soprattutto chi non può permetterselo.\"")
doc.add_paragraph(
    "Se i player interagiscono bene, li prende in giro amichevolmente, chiede da dove vengono, li chiama “milanesi” anche se non è preciso, "
    "e li invita a guardare Roma dal basso, non dalle mappe."
)
doc.add_paragraph(
    "Non deve parlare ancora di Varro. Al massimo commenta la città:"
)
doc.add_paragraph("\"Roma è strana: quando i ricchi hanno paura, la chiamano crisi. Quando hanno fame i poveri, la chiamano abitudine.\"")

doc.add_heading("Giorno 2", 2)
doc.add_paragraph(
    "Marcia è ancora visibile. Può comparire durante o dopo la quest Delayed Shipment o in una scena di mercato. Inizia a notare che le lamentele "
    "non sono isolate, ma non sta ancora indagando formalmente."
)
doc.add_paragraph(
    "Cosa fa: parla con piccoli mercanti; ascolta lavoratori; canta battute sui ritardi; aiuta una famiglia a ottenere pane a prezzo più basso. "
    "Raccoglie voci senza ancora chiamarle prove."
)
doc.add_paragraph("Se i player le raccontano qualcosa sui carichi:")
doc.add_paragraph("\"Un ritardo è un ritardo. Due sono sfortuna. Tre sono qualcuno che conta meglio di noi.\"")
doc.add_paragraph(
    "Effetto se i player si mostrano empatici: Marcia li considera forse decenti e sarà più disponibile in futuro. "
    "Effetto se i player trattano male poveri o lavoratori: resta cordiale, ma fredda; li classifica come mercenari."
)

doc.add_heading("Giorni 3–5: sospetto crescente", 1)

doc.add_heading("Giorno 3", 2)
doc.add_paragraph(
    "Marcia sente parlare della scorta ufficiale, del passaggio nel distretto nobiliare e delle prime tensioni visibili. "
    "Se i player partecipano alla quest di Varro, può incrociarli prima o dopo."
)
doc.add_paragraph(
    "Cosa fa: canta nel mercato una canzone più tagliente; osserva la reazione della folla; comincia a capire che alcuni passaggi "
    "sono troppo facili per alcuni e troppo difficili per altri."
)
doc.add_paragraph("Frase possibile:")
doc.add_paragraph("\"Avete mai notato che certi carri sembrano avere gambe, e altri catene?\"")
doc.add_paragraph("Se i player le raccontano di Varro, non lo accusa. Lo inquadra come uomo pericolosamente rispettabile:")
doc.add_paragraph("\"I peggiori non puzzano di vicolo. Profumano di ordine.\"")

doc.add_heading("Giorno 4", 2)
doc.add_paragraph(
    "Marcia inizia a muoversi meno apertamente. Non scompare, ma non è più solo la barda in piazza. "
    "Passa più tempo a parlare con apprendisti, donne dei mercati, carrettieri, scribi minori."
)
doc.add_paragraph(
    "Cosa scopre: alcuni mercanti non subiscono aumenti; i lavoratori hanno paura di nominare certi incaricati; "
    "la parola “priorità” compare troppo spesso."
)
doc.add_paragraph(
    "Comportamento: è ancora visibile la sera, canta meno, ascolta di più, comincia a fare domande mirate."
)
doc.add_paragraph("Se i player le chiedono cosa sta facendo:")
doc.add_paragraph("\"Sto imparando la canzone prima che qualcuno decida chi può cantarla.\"")

doc.add_heading("Giorno 5", 2)
doc.add_paragraph(
    "Questo è il punto di svolta. Con prezzi più alti, monete false e lavoratori che iniziano a rifiutare turni, Marcia capisce "
    "che non è solo disorganizzazione. È pressione."
)
doc.add_paragraph(
    "Cosa fa: sparisce per buona parte del giorno; si vede nei bassifondi la sera; parla con famiglie colpite; "
    "inizia a segnare nomi, luoghi, ripetizioni; evita i mercanti troppo vicini alla Gilda o a Varro."
)
doc.add_paragraph(
    "Da qui in poi non è più solo bardo: è una bardo-investigatrice sociale."
)
doc.add_paragraph("Possibile frase se i player la trovano:")
doc.add_paragraph("\"Quando una città ha fame, tutti cercano il ladro. Io cerco chi ha ancora la dispensa piena.\"")
doc.add_paragraph(
    "Non parla ancora di rivolta. Ma comincia a pensare che la rabbia vada organizzata, altrimenti verrà usata da altri."
)

doc.add_heading("Giorni 6–7: pressione reale, giudizio sui player", 1)

doc.add_heading("Giorno 6", 2)
doc.add_paragraph(
    "Marcia si vede poco. La sua assenza deve notarsi. Qualcuno può dire:"
)
doc.add_paragraph("\"Marcia? Non canta da ieri. Strano. Di solito quando le cose vanno male canta più forte.\"")
doc.add_paragraph(
    "Cosa fa: indaga su lavoratori mancanti; parla con famiglie; collega sparizioni e magazzini; cerca di capire se la Gilda è carnefice, "
    "vittima o entrambe."
)
doc.add_paragraph(
    "In questa fase inizia a formare una rete informale: ragazzi dei vicoli, venditrici, lavoratori, piccoli artigiani, gente che vede cose "
    "ma non parla con le guardie. Non è ancora ribellione. È ascolto organizzato."
)

doc.add_heading("Giorno 7", 2)
doc.add_paragraph(
    "Questo è il giorno chiave per il rapporto con i player, perché c’è Tax Enforcement. Marcia osserva come si comportano. "
    "Non deve necessariamente intervenire in scena, ma può essere presente tra la folla, su un balcone, in fondo alla strada o vicino a una famiglia colpita."
)
doc.add_paragraph(
    "Se i player aiutano Cassian in modo freddo o violento, soprattutto se malmenano qualcuno per riscuotere tasse, "
    "Marcia li considera servi della corruzione, rifiuta aiuto futuro e non li insulta teatralmente: chiude la porta."
)
doc.add_paragraph("Frase se la incontrano dopo:")
doc.add_paragraph("\"Vi ho visti. Non c’è canzone che renda pulito quello che avete fatto.\"")
doc.add_paragraph("Se provano a giustificarsi:")
doc.add_paragraph("\"Lo fanno tutti. È sempre la prima scusa degli uomini con il bastone in mano.\"")
doc.add_paragraph(
    "Se invece i player si oppongono agli abusi, proteggono civili o espongono la selettività, Marcia li rivaluta. "
    "Non si fida del tutto, ma capisce che possono essere utili."
)
doc.add_paragraph("Frase:")
doc.add_paragraph("\"Forse non siete qui solo per essere pagati. O forse siete pagati male per fare la cosa giusta.\"")

doc.add_heading("Giorni 8–9: Marcia vede il disegno politico", 1)

doc.add_heading("Giorno 8", 2)
doc.add_paragraph(
    "Marcia inizia a capire che il problema non è solo economico: è narrativo. Qualcuno sta facendo sembrare la crisi una prova "
    "dell’incapacità della Gilda, del governo e del popolo di gestirsi da soli."
)
doc.add_paragraph(
    "Cosa fa: raccoglie voci su Varro; segue chi parla bene di lui; nota che alcuni cittadini iniziano a dire “almeno lui farebbe qualcosa”; "
    "cerca chi sta diffondendo questa idea."
)
doc.add_paragraph(
    "Se i player hanno ostacolato Varro, Marcia li osserva con più interesse, può mandar loro un messaggio indiretto, ma non rivela la sua rete. "
    "Se i player hanno aiutato troppo il sistema, evita contatti e avverte altri di non parlare con loro."
)

doc.add_heading("Giorno 9", 2)
doc.add_paragraph(
    "Marcia è quasi pronta a diventare una figura politica. Non ancora capo ribelle ufficiale, ma ormai non è più solo una cantante."
)
doc.add_paragraph(
    "Cosa fa: prepara discorsi e canzoni più dure; misura la rabbia della folla; capisce che una rivolta spontanea verrebbe manipolata "
    "o schiacciata; inizia a pensare che serva direzione."
)
doc.add_paragraph(
    "Se c’è Dockside Riot o una scena pubblica di tensione, Marcia può essere presente ma non deve guidare apertamente. "
    "Sta studiando cosa succede quando la folla si muove."
)
doc.add_paragraph("Frase possibile:")
doc.add_paragraph("\"La rabbia senza direzione è una torcia in una stanza piena di paglia. Fa luce per un istante, poi brucia tutto.\"")

doc.add_heading("Giorno 10: conseguenza in base all’ending", 1)

doc.add_heading("Se i player sono in Good End / hanno ostacolato Varro", 2)
doc.add_paragraph(
    "Marcia li avvicina. Non pubblicamente: meglio una strada laterale, il retro del Veliero, un cortile, una piazza ormai vuota. "
    "Li ringrazia, ma non si consegna completamente."
)
doc.add_paragraph(
    "Cosa racconta: cosa ha capito su Varro; che alcune voci combaciano con le loro azioni; che il sistema era più ampio di singoli furti "
    "o singoli mercanti; che loro hanno impedito a Varro di sembrare inevitabile."
)
doc.add_paragraph(
    "Non racconta: di star pensando a una rivolta; la sua rete completa; la sua natura tiefling; i suoi contatti più vulnerabili."
)
doc.add_paragraph("Frase:")
doc.add_paragraph("\"Avete fatto una cosa rara: avete tolto a un uomo potente la parte più preziosa del potere. L’idea che fosse necessario.\"")
doc.add_paragraph("Poi:")
doc.add_paragraph("\"Non vi dirò tutto. Non ancora. Non perché non vi rispetti. Perché le persone che mi parlano hanno più da perdere di voi.\"")
doc.add_paragraph(
    "Il loro operato rafforza la sua visione: non nel senso che rinuncia alla rivolta, ma nel senso opposto. "
    "Capisce che il sistema può essere ferito se qualcuno organizza bene la rabbia."
)

doc.add_heading("Se i player sono in Mid End", 2)
doc.add_paragraph("Marcia li tratta con cautela. Riconosce che hanno fatto qualcosa, ma non abbastanza.")
doc.add_paragraph("Frase:")
doc.add_paragraph("\"Avete spostato il peso della bilancia, non l’avete spezzata.\"")
doc.add_paragraph("Può dare informazioni parziali, ma non piena fiducia.")

doc.add_heading("Se i player sono in Bad End o hanno aiutato Varro", 2)
doc.add_paragraph("Marcia non li cerca. Se loro cercano lei, è fredda.")
doc.add_paragraph("Frase:")
doc.add_paragraph("\"Quando la città ha avuto fame, voi avete camminato accanto a chi teneva le chiavi del granaio.\"")
doc.add_paragraph("Se hanno partecipato violentemente alla riscossione tasse del giorno 7, il rapporto è quasi chiuso.")

doc.add_heading("Quest di Marcia nei Giorni 1–5", 1)
doc.add_paragraph(
    "Le quest di Marcia non hanno paga. La ricompensa è il senso di aver fatto qualcosa di buono, la sua fiducia e una maggiore connessione "
    "con i bassifondi e il ceto medio. Non devono sembrare quest principali, ma occasioni umane."
)

doc.add_heading("Quest già presente – Giorno 1: Voices wanted for public song", 2)
doc.add_paragraph(
    "Marcia cerca persone con voce, presenza o mani capaci per aiutarla a cantare in piazza. È una quest leggera che serve a presentarla. "
    "I player possono aiutarla a raccogliere offerte, tenere lontani disturbatori o attirare pubblico. Se si comportano bene, lei li ricorda."
)

doc.add_heading("Nuova Quest – Giorno 3: Pane prima del tramonto", 2)
doc.add_paragraph(
    "Marcia ha raccolto pane e scarti buoni da alcune botteghe, ma una piccola pattuglia o alcuni uomini pagati da mercanti locali stanno impedendo "
    "la distribuzione nei vicoli, sostenendo che crea disordine. I player possono aiutarla a portare il cibo nei bassifondi, distrarre le guardie, "
    "convincere i mercanti o passare per vie non ufficiali. Non è per forza legale, ma è chiaramente una buona azione. Se i player aiutano senza pretendere controllo "
    "o pagamento, Marcia aumenta la fiducia verso di loro."
)

doc.add_heading("Nuova Quest – Giorno 5: Una stanza per chi non può tornare", 2)
doc.add_paragraph(
    "Dopo i primi rincari e i primi turni rifiutati, alcune famiglie di lavoratori non possono tornare a casa o temono ritorsioni. "
    "Marcia cerca un posto sicuro per una notte: una cantina, il retro di una bottega, una stanza al Veliero, un magazzino non usato. "
    "I player possono convincere qualcuno, mentire a chi fa domande, pagare di tasca propria o coprire gli spostamenti. Questa quest mostra che Marcia "
    "sta passando dalla carità all’organizzazione. Se i player aiutano, lei capisce che possono proteggere persone vulnerabili."
)

doc.add_heading("Tracker semplice Marcia / Player", 1)

doc.add_heading("Fiducia verso i player", 2)
doc.add_paragraph(
    "Aumenta se aiutano poveri senza umiliarli, proteggono lavoratori, rifiutano violenza ingiusta, condividono informazioni senza pretendere controllo. "
    "Diminuisce se picchiano civili, fanno i muscoli per conto di Cassian, trattano la folla come fastidio, aiutano Varro per convenienza evidente."
)

doc.add_heading("Consapevolezza di Marcia", 2)
doc.add_paragraph(
    "Aumenta ogni volta che sente racconti di prezzi selettivi, incontra mercanti colpiti, vede monete false, collega sparizioni a magazzini, "
    "osserva propaganda pro-Varro."
)

doc.add_heading("Radicalizzazione", 2)
doc.add_paragraph(
    "Aumenta se il governo non fa nulla, i player falliscono o ignorano, Cassian abusa del potere, Varro guadagna supporto, la folla viene repressa."
)

doc.add_heading("Nota importante per il DM", 1)
doc.add_paragraph(
    "Non farle rubare spazio ai player. Marcia non deve risolvere le quest, non deve arrivare prima, non deve spiegare tutto. "
    "Deve essere la persona che vede l’impatto umano delle loro scelte."
)
doc.add_paragraph(
    "Il suo ruolo nei primi 10 giorni non è guidare la ribellione. È diventare, davanti agli occhi dei player, il tipo di persona che un giorno potrebbe guidarla."
)

doc.save("Marcia_s_plan_phase_1.docx")
print("Documento creato: Marcia_s_plan_phase_1.docx")