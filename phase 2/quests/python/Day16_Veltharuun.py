from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 16 – Quest finale necromante: Persone scomparse dopo la veglia", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER


def h(text, level=1):
    doc.add_heading(text, level)


def p(text=""):
    doc.add_paragraph(text)


def bullets(items):
    for item in items:
        doc.add_paragraph(item, style="List Bullet")


h("Funzione della quest", 1)
p(
    "Questa è la conclusione della sottotrama di Vaeltharuun il Senza Eco. Deve iniziare facendo credere ai player di essere arrivati "
    "al centro di una piaga enorme: simboli, corpi mancanti, cappella vecchia, non morti, Arthemol, esperimenti. Tutto sembra portare qui. "
    "In parte è vero, ma non è la soluzione al culto né la soluzione alla città. È una tragedia privata che ha prodotto orrore pubblico."
)
p(
    "I player devono avere due grandi scelte: lasciare morire i volontari e permettere il rituale, venendo ricompensati dal necromante; "
    "oppure fermare/uccidere Vaeltharuun, salvando i volontari e ottenendo due sfere di energia. Entrambe le scelte devono sembrare sbagliate "
    "per ragioni diverse."
)
p("Feeling finale desiderato:")
p("\"Abbiamo scelto. Non sono sicuro che abbiamo scelto bene.\"")

h("Hook sulla Quest Board", 1)
p("Persone scomparse dopo veglia privata – ricerca urgente")
p(
    "Quattro persone non sono tornate dopo una veglia tenuta presso la cappella vecchia del quartiere medio-basso. "
    "Si richiede aiuto discreto per ritrovarle prima che la questione diventi di dominio pubblico. "
    "Chiunque abbia informazioni si presenti al custode Orenzio o a Madre Elenia."
)
p("Postata da: Orenzio e Madre Elenia, con timbro minore del quartiere.")
p("Pagamento ufficiale: basso/medio, quasi simbolico.")
p("Vera ricompensa: dipende dalla scelta finale.")
p("Durata: mezza giornata o più.")
p("Tono: gotico, morale, investigativo, bossfight difficile.")

h("Premessa reale per il DM", 1)
p(
    "Vaeltharuun ha finalmente trovato ciò che crede necessario per riportare in vita Serena Valeria: non semplici corpi, non sangue, "
    "non necromanzia grezza, ma quattro anime offerte volontariamente."
)
p(
    "I quattro volontari non sono stati rapiti nel senso classico. Sono stati cercati, ascoltati, spezzati e convinti. Alcuni sono stati manipolati. "
    "Alcuni credono davvero nella scelta. Alcuni hanno paura ma non vogliono tornare indietro. Nessuno di loro è completamente libero. "
    "Nessuno di loro è completamente costretto."
)
p(
    "Vaeltharuun non vuole distruggere la città. Non vuole potere politico. Non vuole un esercito. Vuole riportare indietro l’unica persona "
    "che lo abbia mai trattato come una creatura degna di essere chiamata per nome. Però, per farlo, ha profanato morti poveri, creato orrori, "
    "manipolato disperati e tradito tutto ciò che Serena amava."
)

h("Fase 1 – Ritorno alla cappella vecchia", 1)
h("Scena", 2)
p(
    "I player arrivano alla cappella nel giorno 16. Deve sembrare che finalmente tutto stia convergendo. "
    "La cappella non appare più solo abbandonata: sembra un luogo consumato da troppe storie."
)
h("Descrizione da leggere", 2)
p(
    "La cappella vecchia è ancora lì, schiacciata tra le case come una cosa che la città non ha mai avuto il coraggio di demolire. "
    "Il piccolo sole di Sarenrae sopra la porta è quasi invisibile sotto polvere, sale e fumo. Ma oggi c’è altro. "
    "Sul legno basso della porta, sulle pietre vicino alla soglia, su una panca rotta all’interno, vedete segni tracciati a carboncino: "
    "linee, curve, forme quasi familiari. Alcuni ricordano la bilancia vista altrove in città. Altri sembrano solo graffi. "
    "Per un istante, tutto sembra collegarsi."
)
p(
    "Importante: qui devi farli pensare che stanno per risolvere la grande piaga dei simboli. Non confermare. Lasciali credere."
)

h("Indizi iniziali", 2)
p("Perception CD 13:")
p("La porta laterale è stata aperta di recente. I cardini sono stati oliati, non forzati.")
p("Investigation CD 15:")
p("Alcuni segni a carboncino sono recenti. Altri sono solo sporco, cera o graffi vecchi. Non tutti hanno la stessa mano.")
p("Occult / Religion CD 17:")
p(
    "I segni non formano un rito coerente. Alcuni sembrano legati a equilibrio, giudizio o transizione. "
    "Altri sembrano imitazioni, forse copiati da qualcuno che non li capiva."
)
p(
    "Questa prova è importante: il necromante non è il culto. Però i player non devono capirlo del tutto. "
    "Devono solo sentire che qualcosa non torna."
)

h("Rumore casuale senza significato", 2)
bullets([
    "Una candela vecchia è piegata in modo strano perché il calore l’ha ammorbidita.",
    "Un topo corre dietro l’altare e sparisce.",
    "Un pezzo di stoffa verde è impigliato a una scheggia della porta.",
    "Una macchia d’umidità sul muro sembra una mano aperta.",
    "Una panca ha tre chiodi disposti quasi a triangolo. Non significa nulla.",
    "Una bottiglia vuota è nascosta dietro una statua rotta."
])
p("Se i player si fissano, normalizza.")

h("Fase 2 – I quattro scomparsi", 1)
p("Prima di scendere, i player devono capire chi stanno cercando. Non sono quattro componenti rituali. Sono persone.")

h("I quattro volontari", 2)
h("1. Livia Drusa, madre in lutto", 3)
p("Ha perso un figlio per fame e febbre. Serena Valeria, anni prima, aveva aiutato la sua famiglia.")
p("Frase trovata in una lettera:")
p("\"Se lei tornasse, forse altre madri non dovrebbero seppellire figli piccoli.\"")

h("2. Marius Lentulo, vecchio malato", 3)
p("Malato terminale. Crede di non avere più valore per nessuno.")
p("Frase riferita da un vicino:")
p("\"Diceva che almeno così la sua morte avrebbe avuto peso.\"")

h("3. Cinna, ex ladro", 3)
p("Ha derubato poveri e pellegrini per anni. Serena lo aveva difeso una volta da un linciaggio.")
p("Frase scritta su un pezzo di pergamena:")
p("\"Ho preso abbastanza. Una volta posso pagare.\"")

h("4. Flavia, giovane devota di Serena", 3)
p("Non ha mai conosciuto Serena direttamente, ma è cresciuta ascoltando storie su di lei. La vede come una santa popolare, non ufficiale.")
p("Frase lasciata a Madre Elenia:")
p("\"Roma ha più bisogno di lei che di me.\"")

h("Testimoni", 2)
h("Madre Elenia", 3)
p("È sconvolta. Si sente colpevole.")
p("\"Pensavo volessero pregare. Pensavo che una veglia fosse solo una veglia. Ho aperto io la porta.\"")
p("Se i player la accusano:")
p(
    "\"Sì. Ho sbagliato. Ma non sono stata io a insegnare ai disperati che la loro vita vale meno di quella di una morta amata.\""
)

h("Orenzio", 3)
p("Ha visto due dei volontari nei giorni precedenti vicino alle fosse.")
p("\"Non sembravano rapiti. Sembravano decisi. Che è peggio, se mi chiedete.\"")

h("Fase 3 – Apertura della botola", 1)
p("I player devono tornare all’altare e aprire il passaggio visto o intuito nel giorno 11.")

h("Prove", 2)
p("Investigation CD 14:")
p("I graffi sotto l’altare sono più profondi. È stato spostato più volte di recente.")
p("Disable Device CD 16:")
p("Il meccanismo non è una trappola complessa, ma è stato bloccato dall’interno con un contrappeso improvvisato.")
p("Strength CD 18:")
p("Possono forzare l’altare o la lastra, facendo molto rumore.")
p("Religion CD 15:")
p("L’altare è stato desacralizzato non con odio, ma con indifferenza. Come se per Vaeltharuun fosse solo una porta.")
p(
    "Se aprono con delicatezza, ottengono vantaggio narrativo: possono sentire voci prima di scendere. "
    "Se aprono con forza, i non morti sotto sono già allertati."
)

h("Fase 4 – Discesa nell’ossario", 1)
h("Descrizione", 2)
p(
    "La scala sotto l’altare non è stata costruita per essere vista. Scende stretta, umida, con pietra antica e odore di alcool, calce, carne fredda e cera consumata. "
    "Più in basso, il rumore della città sparisce. Non perché sia lontana. Perché qui sotto sembra non avere diritto di entrare."
)

h("Segni che fanno pensare al culto", 2)
p("Lungo il passaggio ci sono altri simboli: bilance, linee, carboncino, graffi. Ma molti sono copiati male.")
p("Occult CD 17:")
p("Alcuni simboli sono troppo simili a quelli visti in città per essere ignorati.")
p("Occult CD 21:")
p("Però non sembrano tutti parte dello stesso rito. Alcuni sembrano copiati, reinterpretati o usati come appunti personali.")
p("Sense Motive CD 16, osservando gli appunti sui muri:")
p(
    "Chi li ha tracciati non sembra un cultista organizzato. Sembra qualcuno che ha visto simboli altrove e li ha piegati alla propria ossessione."
)
p(
    "Questo è fondamentale: Vaeltharuun può aver copiato alcuni segni del culto perché li ha interpretati come simboli di bilanciamento vita/morte, "
    "perdita/restituzione, giorno/notte. I player possono crederlo responsabile dei simboli, ma in realtà lui è solo un altro uomo che ha visto pattern e li ha usati."
)

h("Rumore casuale senza significato", 2)
bullets([
    "Una goccia cade ogni dieci secondi circa, poi smette.",
    "Un vecchio bottone è incastrato tra due pietre.",
    "Un teschio ha una crepa a forma di sorriso.",
    "Un filo rosso pende da una trave.",
    "Un insetto bianco attraversa una mandibola.",
    "Una piccola campanella rotta è appesa a un chiodo, ma non suona."
])

h("Fase 5 – Primo laboratorio", 1)
p("Prima del confronto, i player devono vedere l’orrore.")

h("Descrizione", 2)
p(
    "La stanza oltre la scala non è una cripta. È un laboratorio costruito dentro una cripta. Tavoli di pietra, ferri chirurgici, candele basse, "
    "bacinelle di calce, fiale scure, aghi, filo nero, pergamene macchiate. Alcuni corpi sono coperti. Altri no. "
    "La cosa peggiore non è la violenza. È la cura. Ogni taglio sembra fatto da mani che credevano di lavorare con amore."
)

h("Indizi", 2)
p("Medicine CD 14:")
p("Molti corpi sono stati studiati, non solo mutilati.")
p("Medicine CD 18:")
p("Gli esperimenti non puntavano a creare zombie. Puntavano a capire come preservare identità, memoria, struttura del corpo.")
p("Arcana / Occult CD 17:")
p("C’è necromanzia, ma mescolata a tentativi quasi disperati di imitare guarigione, resurrezione o trasmutazione.")
p("Religion CD 16:")
p("Questo posto non è un tempio profanato per odio. È una preghiera sbagliata diventata macelleria.")

h("Dialogo a distanza di Vaeltharuun", 2)
p("Mentre esplorano, sentono la voce da più avanti. Non urla.")
p("\"Non toccate ciò che non capite.\"")
p("Se i player rispondono:")
p("\"Avete visto gli scarti. Non il lavoro.\"")
p("Se lo accusano:")
p("\"Sì. Ho rubato ai morti. Ho spezzato corpi già spezzati. Non vi offrirò una menzogna più comoda.\"")

h("Fase 6 – La camera di Serena", 1)
p("Prima del primo fight, devono vedere il motivo.")

h("Descrizione", 2)
p(
    "La stanza successiva è diversa. Pulita. Troppo pulita. Al centro, su un letto basso circondato da vetro, rame e candele bianche, giace il corpo di una donna. "
    "Non sembra viva. Non sembra marcia. Sembra trattenuta in un istante che il mondo ha dimenticato di concludere."
)
p("È Serena Valeria.")
p("Attorno:")
bullets([
    "lettere di poveri;",
    "piccoli giocattoli donati da bambini;",
    "pezzi di stoffa cuciti;",
    "medicine vecchie;",
    "una ciotola da minestra scheggiata;",
    "fiori freschi;",
    "una frase scritta da Serena a Vael."
])
p("Frase:")
p("\"Non sei ciò che il mondo teme.\"")

h("Prove", 2)
p("Knowledge Local CD 14:")
p("Serena era davvero amata nei bassifondi. Non era una nobile che faceva carità per reputazione.")
p("Religion CD 15:")
p("La stanza è blasfema e devota allo stesso tempo. È amore trasformato in sacrilegio.")
p("Sense Motive CD 16:")
p("Tutto qui è disposto non per possesso, ma per memoria. Questo non lo rende giusto.")

h("Fase 7 – Primo confronto con Vaeltharuun", 1)

h("Apparizione", 2)
p("Vaeltharuun non deve apparire come un necromante urlante. Deve essere elegante, quasi consumato, con una presenza sbagliata.")
p(
    "L’uomo che esce dall’ombra ha abiti nobili ma vecchi, curati più del suo corpo. È pallido in un modo che non appartiene alla malattia. "
    "Sembra che la luce fatichi a decidere dove finisca il suo contorno. Quando vi guarda, avete l’impressione assurda che per un istante contiate meno nella stanza. "
    "Non perché vi disprezzi. Perché la sua esistenza pesa male sul mondo."
)

h("Dialogo iniziale", 2)
p("\"Siete arrivati tardi per fermare il dolore. Ma forse in tempo per giudicare cosa ne ho fatto.\"")
p("Se i player lo chiamano mostro:")
p("\"Sì.\"")
p("Pausa.")
p("\"La differenza tra noi è che io so da quanto tempo.\"")
p("Se parlano di Serena:")
p("\"Lei mi chiamava Vael. Non il Senza Eco. Non abominio. Non errore. Vael.\"")

h("I quattro volontari sono presenti", 2)
p(
    "Sono disposti in quattro cerchi attorno alla camera rituale, coscienti, pallidi, deboli ma vivi. "
    "Legati non solo fisicamente: ci sono rune, fili d’argento, candele basse."
)
p("Vaeltharuun:")
p("\"Non li ho rapiti.\"")
p("Livia:")
p("\"È vero.\"")
p("Marius:")
p("\"Sono venuto io.\"")
p("Cinna:")
p("\"Ho firmato. Non con inchiostro, ma ho firmato.\"")
p("Flavia:")
p("\"Se lei torna, noi non siamo morti. Siamo stati usati bene.\"")
p("Questa frase deve fare male.")

h("Fase 8 – La scelta viene proposta", 1)
p("Vaeltharuun non attacca subito. Offre una scelta.")

h("Scelta 1 – Lasciare completare il rituale", 2)
p("Vaeltharuun:")
p(
    "\"Lasciatemi terminare. Nessun altro morirà stanotte. Quattro anime, offerte. Una vita restituita. "
    "Una donna che ha salvato più persone di quante voi ne abbiate mai incontrate.\""
)
p("Se i player dicono che è omicidio:")
p(
    "\"Sì. E anche la guerra. Anche la fame. Anche lasciare un malato a marcire perché non ha abbastanza monete per un chierico. "
    "Ma quelle morti hanno firme più rispettabili.\""
)

h("Scelta 2 – Fermarlo", 2)
p("Vaeltharuun:")
p(
    "\"Fermatemi, allora. Salvate quattro persone che hanno scelto di morire. Lasciate morta l’unica che avrebbe saputo cosa fare di questa città.\""
)
p("Se i player dicono che Serena non vorrebbe:")
p("Vaeltharuun si incrina.")
p("\"Non usate la sua voce. Non vi appartiene.\"")

h("Dialoghi dei volontari", 2)
h("Livia", 3)
p("\"Mio figlio è morto chiamandomi. Serena dava pane prima che la gente chiedesse. Se torna, forse altre madri non sentiranno quel suono.\"")
h("Marius", 3)
p("\"Io non arrivo all’inverno. Lui mi ha dato una fine che serve.\"")
h("Cinna", 3)
p("\"Voi salvate gente e vi chiamano eroi. Io provo a salvare qualcuno morendo e mi chiamate vittima?\"")
h("Flavia", 3)
p("\"La città consuma poveri ogni giorno. Almeno questa volta qualcuno importante torna indietro.\"")
p("Nessuna risposta deve essere comoda.")

h("Fase 9 – Se i player scelgono di lasciar morire i volontari", 1)
p(
    "Il rituale procede. Non c’è fight con Vaeltharuun, ma ci può essere tensione: i volontari soffrono, Serena respira, la stanza si altera."
)

h("Descrizione rituale", 2)
p(
    "Le quattro candele basse iniziano a bruciare verso il basso, come se la fiamma stesse scavando nella cera. I volontari non urlano subito. "
    "Prima tremano. Poi piangono. Poi, uno alla volta, sembrano perdere peso nel mondo. Sul letto di vetro, Serena inspira."
)
p("I volontari muoiono davvero.")
p("Non renderlo pulito.")
p(
    "Quando l’ultima anima lascia il cerchio, la stanza non si illumina. Si svuota. Come se qualcosa avesse preso quattro vite e, per un istante, "
    "non sapesse ancora se restituirne una."
)

h("Serena torna?", 2)
p("Sì, ma non trionfalmente.")
p("Serena apre gli occhi. È viva, o abbastanza viva da parlare. La prima cosa che vede sono i corpi dei volontari.")
p("Serena:")
p("\"Vael…\"")
p("Lui crolla quasi.")
p("\"Sei tornata.\"")
p("Serena:")
p("\"Cosa hai fatto con le mani che io avevo tenuto?\"")
p("Questa frase è la condanna morale.")

h("Ricompensa del necromante", 2)
p("Vaeltharuun mantiene la promessa, ma la ricompensa deve essere potente e sporca.")

h("Ricompensa: Quattro Lacrime di Ritorno", 3)
p("In realtà ne consegna una per ogni player, o due se vuoi tenerla più controllata.")
p("Descrizione:")
p(
    "Vaeltharuun vi consegna piccole ampolle di vetro scuro, fredde all’esterno e tiepide al centro. Dentro non c’è liquido. "
    "C’è qualcosa che si muove come un respiro."
)
p("Effetto consigliato:")
bullets([
    "Una volta, quando un personaggio dovrebbe morire o fallire un TS contro morte/energia negativa/paura estrema, può rompere l’ampolla.",
    "L’effetto stabilizza immediatamente, cura una quantità moderata, o permette di ritirare il TS.",
    "Dopo l’uso, chi l’ha usata sente per una notte le ultime parole di uno dei volontari."
])
p("Alternativa più semplice:")
p(
    "Ogni ampolla funziona come una pozione superiore/effetto di revivify narrativo limitato: se usata entro 1 round dalla morte, "
    "riporta il bersaglio a 1 PF, ma lascia una cicatrice necromantica."
)
p("Vaeltharuun:")
p("\"Non è una benedizione. Non chiamatela così. È un debito che ho imparato a comprimere nel vetro.\"")

h("Conseguenze morali", 2)
bullets([
    "I quattro volontari sono morti.",
    "Serena è tornata e odia ciò che è stato fatto.",
    "Vaeltharuun è spezzato, non felice.",
    "I player hanno permesso un miracolo mostruoso.",
    "Se Marcia o il tempio lo scoprono, la reazione può essere durissima."
])
p("Feeling:")
p("\"Avete lasciato morire quattro persone che avevano scelto di morire. Avete riportato indietro una donna che non voleva essere comprata così.\"")

h("Fase 10 – Se i player scelgono di fermarlo", 1)
p(
    "Il combattimento parte. Non deve essere mortale quanto Arthemol, ma deve essere difficile. Obiettivo di design: atterrare 1–2 player, "
    "forse ucciderne uno se giocano male o se Vaeltharuun arriva alla fase finale molto forte. Non TPK."
)

h("Primo fight: Vaeltharuun controllato", 2)
p("Vaeltharuun non combatte subito per uccidere. Combatte per guadagnare tempo e completare il rituale.")

h("Tono", 3)
bullets([
    "Usa controllo, paura, muri, mani necromantiche, gelo, ossa.",
    "Non spreca azioni in danni inutili se può rallentare.",
    "Parla molto.",
    "I volontari parlano durante il fight."
])
p("Vaeltharuun:")
p("\"Non state salvando loro. State salvando la vostra immagine di voi stessi.\"")
p("\"Chiedete a Livia se vuole vivere. Guardatela. Chiedeteglielo.\"")
p("Livia, debole:")
p("\"Non decidete per me…\"")
p("Marius:")
p("\"Lasciatemi finire almeno una cosa.\"")

h("Quando Vaeltharuun scende sotto il 50%", 2)
p("Si teletrasporta lontano, verso la camera rituale o dietro una barriera di ossa, e interrompe il combattimento diretto.")
p("Descrizione:")
p(
    "Il colpo lo piega. Per la prima volta, Vaeltharuun sembra davvero presente, davvero feribile. Poi il suo volto si indurisce. "
    "\"No. Non ora.\" La sua ombra si stacca dal corpo prima di lui. Quando il corpo la raggiunge, non è più lì."
)

h("Evocazione degli 8 zombie", 2)
p(
    "Vaeltharuun evoca o libera 8 zombie/scheletri. Non devono essere fortissimi singolarmente; il pericolo è il numero, il blocco, "
    "il tempo che passa."
)
p("Descrizione:")
p(
    "Le pareti dell’ossario rispondono prima del pavimento. Nicchie, teli, mucchi di ossa: tutto si muove. "
    "Otto corpi si sollevano insieme, alcuni con pelle, altri solo con ossa e brandelli di stoffa. Non avanzano come soldati. "
    "Avanzano come porte che si chiudono."
)

h("Obiettivo della fase zombie", 2)
p("Non è solo uccidere zombie. È raggiungere Vaeltharuun prima che il rituale completi una soglia.")
p("Usa un timer semplice:")
bullets([
    "dopo 3 round, un volontario inizia a morire;",
    "dopo 5 round, il primo volontario muore;",
    "dopo 7 round, il secondo muore;",
    "dopo 9 round, il rituale è quasi irreversibile."
])
p("Puoi modificare in base al tavolo.")

h("Dialoghi durante la fase zombie", 2)
p("Vaeltharuun, da lontano:")
p("\"Ogni secondo che perdete qui è una scelta. Non fingete che sia solo colpa mia.\"")
p("Flavia:")
p("\"Non fermatelo! Non adesso!\"")
p("Cinna:")
p("\"Se dovete salvarmi, almeno guardatemi in faccia mentre mi rubate la morte.\"")
p("Livia, piangendo:")
p("\"Io non so più cosa voglio.\"")
p("Questa frase è importante: incrina la certezza dei volontari.")

h("Fase 11 – Secondo fight: Vaeltharuun furioso", 1)
p(
    "Quando i player superano gli zombie/scheletri e arrivano a lui, parte il secondo fight. Ora Vaeltharuun non è più controllato. "
    "È arrabbiato, ferito e disperato."
)

h("Tono", 2)
p(
    "Ora punta a uccidere almeno un player, se non lo ha già fatto. Non perché sia tatticamente ottimale soltanto, ma perché sente che gli stanno togliendo Serena una seconda volta."
)
p("Vaeltharuun:")
p("\"Mi avete seguito nella tomba e ora vi stupite che io sappia seppellire.\"")
p("Se il paladino lo affronta:")
p("\"La tua luce arriva sempre dopo. È questo il problema della luce.\"")
p("Se lo stregone usa magia distruttiva:")
p("\"Sì. Bruciate pure. È quello che fanno i vivi quando non sanno guarire.\"")
p("Se il ladro/stregone lo colpisce alle spalle:")
p("\"Almeno tu non fingi che questo sia giustizia.\"")
p("Se il bardo/guerriero prova a parlare:")
p("\"Le parole sono state il primo rituale. Non credere che le tue siano più pure delle mie.\"")

h("I volontari durante il secondo fight", 2)
p("I volontari possono implorare di non interrompere, chiedere aiuto, cambiare idea o morire se il rituale è avanzato.")
h("Possibili battute", 3)
p("Livia:")
p("\"Voglio mio figlio… ma non così… non lo so… non lo so…\"")
p("Marius:")
p("\"Non fatemi tornare inutile.\"")
p("Cinna:")
p("\"Se mi salvate, poi cosa? Mi perdonate anche voi?\"")
p("Flavia:")
p("\"Serena avrebbe scelto noi. Serena avrebbe scelto Roma.\"")

h("Possibile svolta", 2)
p("Se i player riescono a parlare mentre combattono, possono incrinare Vaeltharuun.")
p("Diplomacy CD 20 durante il fight, solo con argomento forte legato a Serena.")
p("Successo:")
p("Vaeltharuun perde un’azione offensiva o esita per un round.")
p("Frasi efficaci:")
bullets([
    "Serena proteggeva i poveri. Tu li hai usati.",
    "Lei ti chiamava Vael. Non ti avrebbe chiesto questo.",
    "Se torna e vede il prezzo, ti odierà.",
    "Non stai riportando lei. Stai riportando il tuo bisogno."
])
p("Non deve fermarsi completamente, ma può esitare. Questo premia roleplay.")

h("Fase 12 – Fermare o uccidere Vaeltharuun", 1)
p("I player possono fermarlo in vari modi.")

h("Opzione A – Ucciderlo", 2)
p("Il rituale collassa. I volontari sopravvivono se non sono già morti nel timer.")
p("Descrizione:")
p(
    "Quando Vaeltharuun cade, il laboratorio non esplode. Peggio. Si spegne. Le candele diventano fumo. I fili d’argento cadono senza peso. "
    "Per un istante, il corpo di Serena sembra quasi inspirare. Poi torna immobile."
)

h("Opzione B – Spezzare il rituale senza ucciderlo", 2)
p("Serve una combinazione difficile:")
bullets([
    "Religion CD 18;",
    "Arcana / Occult CD 19;",
    "Medicine CD 15 per stabilizzare i volontari;",
    "qualcuno deve tenere Vaeltharuun occupato;",
    "eventualmente sacrificare oggetti, componenti o una ricompensa."
])
p("Esito:")
bullets([
    "Vaeltharuun sopravvive ma è sconfitto;",
    "Serena non torna;",
    "i volontari vivono;",
    "Vaeltharuun può essere consegnato, imprigionato, lasciato fuggire o finito."
])

h("Opzione C – Distruggere il corpo di Serena", 2)
p("È la scelta più brutale e più efficace.")
p("Se lo fanno, Vaeltharuun perde lucidità.")
p("\"No.\"")
p("Non urlato. Detto come se il mondo fosse appena finito.")
p("Poi attacca con tutto.")
p(
    "Questa scelta ferma il rituale, ma deve sembrare moralmente sporca. Hanno distrutto un corpo amato, forse l’unica cosa che teneva Vaeltharuun ancora ragionevole."
)

h("Ricompensa se fermano/uccidono il necromante: le due sfere di energia", 1)
p("Quando Vaeltharuun viene fermato o ucciso, il rituale collassa. Non tutta l’energia si disperde. Due nuclei restano sospesi nell’aria.")

h("Descrizione delle sfere", 2)
p(
    "Quando l’ultimo filo rituale si spezza, l’energia non esplode. Si raccoglie. Due sfere grandi quanto un cuore umano restano sospese sopra il pavimento. "
    "Non fanno luce come fuoco. Fanno luce come memoria. Dentro ognuna si vedono frammenti impossibili: una mano che offre pane, un bambino che ride, "
    "una tomba richiusa, un volto che quasi prende forma e poi svanisce. Il colore cambia lentamente dal bianco caldo al grigio, poi all’oro pallido."
)
p("Non sembrano monete, gemme o oggetti comuni. Sembrano vite non spese.")

h("Cosa fanno", 2)
p("Ogni sfera può essere assorbita da un personaggio consenziente.")
p("Effetto:")
bullets([
    "quel personaggio guadagna immediatamente 1 livello;",
    "l’effetto funziona una sola volta per personaggio;",
    "ci sono solo due sfere."
])
p("Quando un personaggio la assorbe:")
p(
    "La sfera entra nel petto senza ferire. Per un istante, il personaggio sente ricordi che non sono suoi: fame, mani calde, una porta aperta, "
    "il nome Serena pronunciato da voci diverse. Poi tutto si comprime in forza, esperienza, istinto. Non è addestramento. "
    "È vita vissuta da altri che diventa vostra."
)

h("Quando provano a usarne una seconda", 2)
p("Se lo stesso personaggio prova ad assorbire una seconda sfera:")
p(
    "La seconda sfera si avvicina al petto, poi si ferma. Per un istante vibra, come se cercasse una porta già chiusa. "
    "La luce si spegne quasi del tutto, poi torna a galleggiare lontano da voi. Non c’è dolore. Solo una certezza improvvisa: "
    "qualunque cosa sia, non può riempire due volte lo stesso vuoto."
)
p("Effetto:")
bullets([
    "non funziona;",
    "la sfera non viene consumata;",
    "un altro personaggio può usarla."
])

h("Prove per capire cosa sono", 2)
p("Arcana CD 16:")
p("Non sono oggetti magici comuni. Sono energia rituale condensata, stabilizzata dal collasso del rito.")
p("Religion CD 17:")
p("Non sembrano benedizioni divine. Non provengono direttamente da Sarenrae. Sono più simili a vite, memorie e sacrifici trattenuti.")
p("Occult CD 18:")
p("Le sfere sono il residuo di un rito di passaggio non completato. Dovevano alimentare una resurrezione, ma senza destinazione finale sono diventate potenziale grezzo.")
p("Spellcraft CD 19:")
p("Ogni sfera può legarsi a una sola anima vivente, espandendone capacità, memoria corporea e potere. Forzarne due nello stesso corpo fallirebbe o rischierebbe danni gravi.")
p("Sense Motive CD 15, osservandole:")
p("Non sono pure. Ma non sono malvagie. Sono il risultato di una cosa sbagliata che non è arrivata fino in fondo.")

h("Reazione morale", 2)
p(
    "Questa ricompensa deve essere potente, ma sporca. Chi assorbe una sfera può avere per una notte sogni dei volontari o di Serena. "
    "Non penalità meccanica obbligatoria, ma peso narrativo."
)
p("Esempi:")
bullets([
    "sente Livia chiamare il figlio;",
    "sogna Marius che ride da giovane;",
    "sente Cinna sussurrare “almeno tu usala bene”;",
    "vede Flavia inginocchiata davanti a una targa di Serena."
])

h("Esiti finali", 1)

h("Esito A – Lasciano completare il rituale", 2)
p("I volontari muoiono. Serena torna, ma condanna Vaeltharuun. Il necromante ricompensa i player con le Lacrime di Ritorno.")
p("Moralità: hanno rispettato la volontà dei volontari, ma hanno permesso un sacrificio costruito su disperazione e manipolazione.")
p("Feeling:")
p("\"Non li avete uccisi voi. Ma siete rimasti a guardare mentre morivano.\"")

h("Esito B – Uccidono Vaeltharuun", 2)
p("Il rituale collassa. I volontari sopravvivono se salvati in tempo. Serena resta morta. I player ottengono due sfere di energia.")
p("Moralità: hanno fermato un mostro, ma hanno negato ai volontari la loro scelta e forse l’unico ritorno possibile di Serena.")
p("Feeling:")
p("\"Avete salvato quattro vite. Non avete chiesto se volevano ancora essere salvate.\"")

h("Esito C – Fermano Vaeltharuun senza ucciderlo", 2)
p("Il rituale collassa. I volontari sopravvivono. Serena resta morta. Vaeltharuun può essere consegnato, imprigionato o lasciato andare.")
p("Moralità: scelta più compassionevole, ma anche più instabile. Vaeltharuun potrebbe tornare. Le vittime delle sue profanazioni potrebbero non accettare misericordia.")
p("Feeling:")
p("\"Avete fermato il rituale. Non avete chiuso il dolore che l’ha creato.\"")

h("Esito D – Distruggono il corpo di Serena", 2)
p("Il rituale viene spezzato brutalmente. Vaeltharuun crolla o impazzisce. I volontari sopravvivono, ma alcuni li odieranno.")
p("Moralità: scelta efficace, ma crudele. Hanno distrutto il centro emotivo di una tragedia.")
p("Feeling:")
p("\"Avete impedito il miracolo distruggendo ciò che ne restava.\"")

h("Esito E – Falliscono durante il fight", 2)
p("Vaeltharuun completa parte del rituale. Uno o più volontari muoiono. Serena potrebbe tornare incompleta, o il rituale potrebbe produrre un risultato peggiore.")
p("Possibili conseguenze:")
bullets([
    "Serena torna per pochi minuti;",
    "Serena torna viva ma fragile;",
    "Serena non torna, ma i volontari muoiono;",
    "Vaeltharuun fugge con il corpo;",
    "nasce una nuova creatura incompleta."
])

h("Clues Summary", 1)

table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"

hdr = table.rows[0].cells
hdr[0].text = "Indizio"
hdr[1].text = "CD"
hdr[2].text = "Cosa sembra"
hdr[3].text = "Cosa significa davvero"

rows = [
    ("Simboli a carboncino nella cappella", "15–21", "culto/necromante collegati", "Vael ha copiato o reinterpretato simboli esterni"),
    ("Quattro volontari coscienti", "nessuna", "sacrificio volontario", "consenso manipolato dalla disperazione"),
    ("Corpo di Serena conservato", "nessuna", "ossessione romantica", "centro emotivo e morale del necromante"),
    ("Laboratorio curato", "14–18", "necromanzia", "tentativo di resurrezione umana, non zombie"),
    ("Frase “Non sei ciò che il mondo teme”", "nessuna", "ricordo personale", "Serena vedeva Vael come persona"),
    ("Rituale con quattro anime", "17–19", "resurrezione proibita", "può funzionare, ma a prezzo reale"),
    ("Sfere di energia", "16–19", "residuo magico", "vite/memorie condensate dal rito collassato"),
    ("Lacrime di Ritorno", "17–19", "ricompensa necromantica", "debito di morte compresso in vetro"),
]

for indizio, cd, sembra, vero in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = vero

h("Rumore casuale obbligatorio", 1)
p("Dettagli senza significato:")
bullets([
    "un topo dietro l’altare;",
    "una candela piegata dal calore;",
    "una macchia d’umidità a forma di mano;",
    "tre chiodi su una panca;",
    "una bottiglia vuota dietro una statua;",
    "un bottone tra le pietre della scala;",
    "un teschio con una crepa simile a sorriso;",
    "un insetto bianco su una mandibola;",
    "una campanella rotta che non suona;",
    "un filo rosso appeso a una trave."
])
p(
    "Normalizza se i player si fissano. In questa quest ci sono simboli veri, simboli copiati, simboli falsi e rumore. "
    "Questo deve aumentare la confusione, non chiarirla tutta."
)

h("DM Notes", 1)
p(
    "Questa quest deve essere moralmente scomoda. Non rendere Vaeltharuun innocente. Ha fatto cose orribili. "
    "Non rendere neanche i volontari semplici vittime senza voce. Devono parlare, difendere la loro scelta, incrinarsi, contraddirsi. "
    "Il centro della quest è proprio questo: nessuno è abbastanza puro da rendere la decisione facile."
)
p(
    "Il fight deve essere difficile, non mortale come Arthemol. Se i player giocano bene, devono vincere con paura e ferite. "
    "Se giocano male, almeno uno può morire o due possono cadere. Vaeltharuun deve essere pericoloso soprattutto perché il rituale continua mentre lui li rallenta."
)
p(
    "Non dare ai player una soluzione pulita a meno che non se la costruiscano con roleplay molto forte, sacrifici, prove alte e scelte creative. "
    "Anche in quel caso, la soluzione deve lasciare conseguenze."
)
p(
    "La falsa associazione con il culto è utile: i player possono uscire pensando che forse molti simboli visti finora erano del necromante. "
    "Questo aiuta a mantenere il culto nascosto ancora per un po’."
)
p("Feeling finale generale:")
p(
    "\"Avete fermato qualcosa. O avete permesso qualcosa. In entrambi i casi, sotto la cappella vecchia, qualcuno ha perso il diritto di sentirsi innocente.\""
)

doc.save("Day16_Persone_scomparse_dopo_la_veglia.docx")
print("Documento creato: Day16_Persone_scomparse_dopo_la_veglia.docx")