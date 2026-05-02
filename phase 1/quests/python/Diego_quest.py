from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 5 – Quest Diego 1: TUTTO STRANO AL PORTO, VE LO DICO IO", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa quest deve durare tutta la notte e sembrare quasi improvvisata, come se il DM non si aspettasse davvero "
    "che i player seguissero Diego. Il tono corretto è: casino, giri inutili, Diego che disturba gente, accuse assurde, segni interpretati male, "
    "momenti ridicoli e pericoli veri solo perché Diego porta i player nei posti sbagliati all’ora sbagliata."
)

doc.add_paragraph(
    "Importante: a fine quest i player devono pensare “Diego sta fuori di testa e vede collegamenti ovunque”, non “Diego è pazzo ma forse ha ragione”. "
    "I dettagli veri devono essere sepolti nel rumore e sembrare coincidenze o atmosfera."
)

doc.add_heading("Hook", 1)
doc.add_paragraph("Non quest board formale. Diego lascia un foglio storto al Veliero o lo urla direttamente ai player.")

doc.add_paragraph("Foglio / frase di Diego:")
doc.add_paragraph(
    "\"SONO GGIORNI CHE VEDO STI SMIBOLI OVUQUNE!!"
    "CASSE, MURI, AL PORTO, SUI TAVOLI... PURE SULLE MONETE. E POI DICONO CHE SONO PAZOZ!"

    "SVEGLIA! APRITHE GLI OCHIC."

    "Venite al Bar del Veliero stasera a cena, che vi facico vedere io che non sono pazzo."

    "— Diego.\""
)

doc.add_paragraph("Pagamento: nessuno. Anzi, Diego si fa offrire la cena.")
doc.add_paragraph("Durata: tutta la notte.")
doc.add_paragraph("Tono: delirante, irritante, comico, occasionalmente pericoloso.")

doc.add_heading("Fase 1 – Cena al Veliero", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Diego è già seduto a un tavolo del Veliero prima ancora che i player accettino ufficialmente. Ha ordinato qualcosa “perché tanto arrivavate”. "
    "Non ha soldi. Sta mangiando pane, pesce povero e bevendo vino annacquato."
)

doc.add_paragraph(
    "Descrizione: Diego vi saluta come se fosse ovvio che siate lì per lui. Ha già un piatto davanti, un boccale mezzo vuoto e l’aria di uno "
    "che sta per spiegare il funzionamento segreto del mondo usando briciole di pane e macchie sul tavolo."
)

doc.add_heading("Dialoghi", 2)
doc.add_paragraph("\"Oh finalmente. Mi sembrava di parlare coi muri. Che poi i muri ascoltano più della gente, eh.\"")
doc.add_paragraph("\"Mangiamo prima, che la verità a stomaco vuoto fa acidità.\"")
doc.add_paragraph("\"Offrite voi, sì? Io non tengo monete perché poi ti tracciano. Le monete hanno memoria, lo sanno tutti.\"")

doc.add_paragraph("Se i player rifiutano di pagare:")
doc.add_paragraph("\"Ah quindi volete scoprire il complotto a stomaco vuoto. Professionisti proprio.\"")

doc.add_heading("Rumore casuale senza significato", 2)
doc.add_paragraph(
    "- Un bicchiere cade da un tavolo vicino e si rompe.\n"
    "- Un gatto passa sotto una panca con una lisca in bocca.\n"
    "- Un marinaio ride fortissimo senza motivo chiaro.\n"
    "- Sul tavolo c’è una vecchia bruciatura circolare che Diego indica come “segno”, ma è solo una bruciatura."
)

doc.add_paragraph("Diego:")
doc.add_paragraph("\"Vedete? Cerchio. Sul tavolo. Qua. Ma secondo voi è normale?\"")

doc.add_paragraph("Er Trace o un cameriere:")
doc.add_paragraph("\"È una bruciatura di candela, Diego.\"")

doc.add_paragraph("Diego:")
doc.add_paragraph("\"Sì sì, certo, la candela. Classico.\"")

doc.add_heading("Fase 2 – Il porto: “il mare è strano”", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Diego trascina i player al porto. È sera tarda. C’è meno traffico, ma non silenzio: corde, acqua contro la pietra, legno che scricchiola, "
    "marinai che finiscono lavori, gabbiani lontani."
)

doc.add_paragraph("Diego si ferma davanti al mare come un profeta ubriaco.")
doc.add_paragraph("\"Guardatelo. Guardatelo bene. Non respira giusto.\"")

doc.add_heading("Prove", 2)
doc.add_paragraph("Perception CD 18:")
doc.add_paragraph("Il mare sembra leggermente più quieto del normale per qualche secondo, ma potrebbe essere solo una pausa tra le onde.")

doc.add_paragraph("Perception CD 22:")
doc.add_paragraph("Per un istante le increspature vicino a un pilone sembrano muoversi in direzione strana. Poi il movimento torna normale.")

doc.add_paragraph(
    "Non dire che è occulto. Non confermare nulla. Deve sembrare un effetto di luce, vento o stanchezza."
)

doc.add_paragraph("Knowledge Nature / Professione marinaio CD 15:")
doc.add_paragraph(
    "Il mare può avere movimenti strani vicino ai moli, soprattutto con correnti, scogli e strutture artificiali. Questa prova deve normalizzare la cosa."
)

doc.add_heading("Diego disturba i marinai", 2)

doc.add_heading("Marinaio che lo deride", 3)
doc.add_paragraph("\"Diego, l’unica cosa strana al porto sei tu dopo il terzo bicchiere.\"")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Ridi ridi. Anche quello dell’Aquila che ha inventato il motore ad acqua rideva, poi PUF sparito.\"")

doc.add_heading("Marinaio che gli dà corda", 3)
doc.add_paragraph("\"Io una volta ho visto il mare fermo. Ma avevo bevuto grappa di fichi.\"")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Ecco! Testimone!\"")

doc.add_heading("Marinaio irritato", 3)
doc.add_paragraph("\"Se mi fai perdere un’altra corda, ti lego al molo.\"")

doc.add_heading("Rumore casuale senza significato", 2)
doc.add_paragraph(
    "- Una corda sbatte tre volte contro un palo.\n"
    "- Un topo corre lungo il bordo del molo e cade in un secchio vuoto.\n"
    "- Qualcuno ha lasciato una scarpa spaiata vicino a una cassa.\n"
    "- Una lanterna tremola perché lo stoppino è consumato."
)

doc.add_paragraph("Diego interpreta tutto.")
doc.add_paragraph("\"Tre colpi. Tre. Non due. Non quattro. Tre.\"")
doc.add_paragraph("In realtà non significa nulla.")

doc.add_heading("Fase 3 – I “simboli ovunque”", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Diego porta i player tra casse, travi e zone di scarico. Indica segni veri, segni falsi, marchi normali e sporco."
)
doc.add_paragraph("\"Eccoli. Guardate. Stanno dappertutto. Sotto, sopra, di lato. Ma voi guardate solo le cose belle, eh.\"")

doc.add_heading("Tipi di segni", 2)
doc.add_paragraph(
    "1. Veri sigilli mercantili marchiati a caldo sul legno.\n"
    "2. Macchie di carbone lasciate dalla marchiatura o dal lavoro.\n"
    "3. Segni casuali a terra.\n"
    "4. Un paio di tracce di carboncino effettivamente disegnate, ma troppo rovinate per significare qualcosa."
)

doc.add_heading("Prove", 2)
doc.add_paragraph("Knowledge Local / Professione mercante CD 12:")
doc.add_paragraph(
    "La maggior parte dei marchi sono normali sigilli mercantili. Servono a identificare proprietà, destinazione o tipo di carico."
)

doc.add_paragraph("Investigation CD 15:")
doc.add_paragraph("Molti segni a terra sono solo residui di carbone, cenere, sporco o marchiature fatte male.")

doc.add_paragraph("Perception CD 20:")
doc.add_paragraph("Uno dei segni sul pavimento sembra fatto con carboncino, non derivato dalla marchiatura a caldo.")

doc.add_paragraph("Investigation CD 22:")
doc.add_paragraph(
    "Potrebbe essere stato disegnato a mano, ma è troppo parziale per capire cosa rappresentasse. Potrebbe anche essere solo uno scarabocchio o una traccia da lavoro."
)

doc.add_paragraph(
    "Anche con tiro altissimo, non dare simbolo completo. La logica vince: è notte, il porto è sporco, il segno è rovinato, Diego sta urlando, la scena è piena di rumore."
)

doc.add_heading("Dialoghi Diego", 2)
doc.add_paragraph("\"Vedete? Vedete? Il carbone. Sempre carbone. Prima il carbone, poi le tasse, poi ti dicono che è per il bene tuo.\"")
doc.add_paragraph("\"Quelli marchiati a fuoco sono quelli ufficiali, cioè quelli che ti fanno vedere. Quelli per terra sono quelli veri.\"")
doc.add_paragraph("\"Eh ma certo, se lo dico io sono pazzo. Se lo dice uno col mantello bello allora è amministrazione.\"")

doc.add_heading("Reazioni dei lavoratori", 2)
doc.add_paragraph("Un facchino:")
doc.add_paragraph("\"È carbone, Diego.\"")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"E tu chi sei, il ministro del carbone?\"")
doc.add_paragraph("Un altro:")
doc.add_paragraph("\"Quello è il marchio della Gilda.\"")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Appunto.\"")

doc.add_heading("Fase 4 – Distretto dei magazzini: tentativo goffo di intrusione", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Diego decide che “la verità sta nei magazzini” e si dirige verso un magazzino chiuso. Non ha un piano. "
    "Prova letteralmente a tirare una maniglia, poi cerca di guardare da una fessura."
)
doc.add_paragraph("\"Zitti. Faccio io. Ho già fatto queste cose.\"")
doc.add_paragraph("Poi sbatte contro la porta.")

doc.add_heading("Guardie", 2)
doc.add_paragraph("Due guardie di magazzino lo fermano quasi subito.")

doc.add_paragraph("Guardia:")
doc.add_paragraph("\"Diego. No.\"")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Ah, mi conosci. Quindi sai.\"")
doc.add_paragraph("Guardia:")
doc.add_paragraph("\"So che l’altra volta ti abbiamo trovato dentro un barile.\"")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Stavo investigando.\"")

doc.add_heading("Perquisizione", 2)
doc.add_paragraph(
    "Le guardie vogliono perquisire Diego e i player, perché li trovano insieme a lui davanti a un magazzino chiuso di notte."
)

doc.add_paragraph(
    "Se i player accettano:\n"
    "- vengono perquisiti rapidamente;\n"
    "- niente conseguenze se non hanno roba compromettente;\n"
    "- Diego protesta tutto il tempo."
)

doc.add_paragraph("Diego:")
doc.add_paragraph("\"Ecco, vedete? Stato di polizia. Poi dicono che non c’è Vanguard.\"")

doc.add_heading("Evitare la perquisizione", 2)
doc.add_paragraph("Diplomacy CD 16:")
doc.add_paragraph("Successo: le guardie li lasciano andare con ammonimento.")

doc.add_paragraph("Guardia:")
doc.add_paragraph("\"Portatevelo via. Se lo rivedo vicino a una serratura, lo chiudo dentro davvero.\"")

doc.add_paragraph("Bluff CD 17:")
doc.add_paragraph("I player convincono le guardie che Diego è ubriaco e loro lo stanno solo riportando via.")

doc.add_paragraph("Failure:")
doc.add_paragraph("Perquisizione obbligatoria. Se resistono fisicamente, la situazione può degenerare, ma è meglio evitare fight qui.")

doc.add_heading("Rumori dal magazzino", 2)
doc.add_paragraph("Perception CD 21:")
doc.add_paragraph("Dal magazzino arriva un rumore basso, come qualcosa che gratta legno o pietra.")

doc.add_paragraph("Perception CD 25:")
doc.add_paragraph(
    "Sembra quasi un sussurro o uno sfregamento ritmico, ma potrebbe tranquillamente essere un animale, una corda mossa dal vento o topi tra le casse."
)

doc.add_paragraph(
    "Anche con 2500 di tiro: non possono capire di più. Non hanno accesso, non hanno contesto, la scena è disturbata."
)

doc.add_paragraph("Diego:")
doc.add_paragraph("\"AVETE SENTITO?\"")
doc.add_paragraph("Guardia:")
doc.add_paragraph("\"Topi.\"")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Topi addestrati.\"")
doc.add_paragraph("Guardia:")
doc.add_paragraph("\"Andatevene.\"")

doc.add_heading("Fase 5 – Tentativo di entrare nel distretto nobiliare", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph("Diego cambia bersaglio senza transizione logica.")
doc.add_paragraph("\"Basta magazzini. Errore mio. Troppo ovvio. I veri pezzi grossi stanno su. Dai triliardari. Quelli col marmo pure nel sedere.\"")
doc.add_paragraph("Si dirige verso il distretto nobiliare.")

doc.add_heading("I player devono fermarlo", 2)
doc.add_paragraph("Diplomacy CD 14:")
doc.add_paragraph("Successo: Diego accetta di non provare a entrare, ma brontola.")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Va bene. Ma lo scrivo che mi avete ostacolato nell’indagine.\"")

doc.add_paragraph("Intimidation CD 13:")
doc.add_paragraph("Successo: si ferma, offeso.")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Ah bravi, intimidite il popolo. Poi dite che siete diversi.\"")

doc.add_paragraph("Failure:")
doc.add_paragraph("Diego arriva al cancello e inizia a urlare alle guardie.")

doc.add_heading("Le guardie intervengono", 2)
doc.add_paragraph("Guardia nobiliare:")
doc.add_paragraph("\"Allontanatevi dal cancello.\"")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Cos’è, avete paura che guardo le ville? Mi rubate anche gli occhi?\"")
doc.add_paragraph("Guardia:")
doc.add_paragraph("\"Ultimo avviso.\"")

doc.add_heading("Perquisizione / ammonimento", 2)
doc.add_paragraph(
    "Se i player sono con Diego, le guardie li considerano complici o accompagnatori irresponsabili."
)

doc.add_paragraph("Diplomacy CD 16:")
doc.add_paragraph("Riescono a evitare la perquisizione e vengono mandati via.")

doc.add_paragraph("Diplomacy CD 20:")
doc.add_paragraph("Le guardie li lasciano andare senza nota ufficiale e senza trattarli troppo male.")

doc.add_paragraph("Failure:")
doc.add_paragraph("Vengono perquisiti e ammoniti.")

doc.add_paragraph("Guardia:")
doc.add_paragraph("\"Un’altra scena del genere e passate la notte in cella. Tutti.\"")

doc.add_paragraph(
    "Non deve diventare fight, salvo suicidio sociale dei player. Le guardie nobiliari sono troppe e in territorio controllato."
)

doc.add_heading("Rumore casuale senza significato", 2)
doc.add_paragraph(
    "- Una finestra lontana si chiude.\n"
    "- Una statua ha una macchia sul basamento.\n"
    "- Da una villa arriva musica molto bassa.\n"
    "- Un cane nobile abbaia una sola volta e poi smette."
)

doc.add_paragraph("Diego interpreta tutto.")
doc.add_paragraph("\"Il cane ha sentito. Gli animali sanno.\"")
doc.add_paragraph("No. Non significa nulla.")

doc.add_heading("Fase 6 – Piazza del mercato centrale", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Diego trascina i player al mercato centrale. È notte. Gli stand sono chiusi, coperti da teli. Alcuni rifiuti sono ammassati ai lati. "
    "C’è odore di frutta marcia, pesce vecchio e cenere."
)

doc.add_paragraph(
    "Arrivano in tempo per vedere alcuni malavitosi dei bassifondi cercare tra i rifiuti e provare a saccheggiare uno stand chiuso."
)

doc.add_heading("Verità nascosta per il DM", 2)
doc.add_paragraph(
    "Uno di loro è collegato al culto e stava marchiando la zona. Appena sente Diego urlare, scappa. I player non devono capire che era un cultista. "
    "Deve sembrare semplicemente uno che scappa perché colto sul fatto."
)

doc.add_heading("Scena iniziale", 2)
doc.add_paragraph("Diego indica i ladri.")
doc.add_paragraph("\"Eccoli! Guarda sta ggente, sempre a rompere i coglioni. Sicuro fanno parte di un culto.\"")
doc.add_paragraph("Questa frase deve far sembrare l’idea assurda, perché Diego lo dice di chiunque.")

doc.add_paragraph("Uno dei malavitosi:")
doc.add_paragraph("\"Che cazzo guardi, vecchio?\"")

doc.add_paragraph(
    "Il cultista/fuggitivo:\n"
    "- si irrigidisce;\n"
    "- lascia cadere qualcosa di piccolo, forse un pezzo di carbone;\n"
    "- scappa subito in un vicolo."
)

doc.add_heading("Prove", 2)
doc.add_paragraph("Perception CD 15:")
doc.add_paragraph("Uno dei ladri scappa prima degli altri, senza cercare di prendere nulla.")

doc.add_paragraph("Perception CD 19:")
doc.add_paragraph("Mentre scappa, gli cade un piccolo pezzo di carboncino.")

doc.add_paragraph("Investigation CD 20 sul punto in cui era accucciato:")
doc.add_paragraph("A terra c’è una macchia nera incompleta, ma sembra solo sporco o carbone schiacciato.")

doc.add_paragraph("Non dare altro. Non è pista seguibile di notte.")

doc.add_heading("I ladri rimasti", 2)
doc.add_paragraph(
    "Gli altri si comportano da criminali comuni. Vedono i player come una minaccia e provano a ribaltare la situazione."
)

doc.add_paragraph("Capo dei ladri:")
doc.add_paragraph("\"Lasciate soldi e zaini. Poi portate via il vecchio e facciamo finta di niente.\"")

doc.add_paragraph("Diego:")
doc.add_paragraph("\"Avete sentito? Vogliono gli zaini perché dentro ci sono le prove che non abbiamo ancora trovato.\"")

doc.add_heading("Fight: difendere Diego", 2)
doc.add_paragraph(
    "Nemici:\n"
    "- 3–4 malavitosi dei bassifondi;\n"
    "- armati di coltelli, bastoni, ferri;\n"
    "- non disciplinati;\n"
    "- combattono per rubare e fuggire."
)

doc.add_paragraph(
    "Tono:\n"
    "- fight sporco;\n"
    "- mercato buio;\n"
    "- stand chiusi;\n"
    "- Diego urla consigli inutili."
)

doc.add_paragraph("Diego durante il fight:")
doc.add_paragraph("\"Quello a sinistra c’ha la faccia da massone!\"")
doc.add_paragraph("\"Non fatevi prendere gli zaini, lì ci stanno i documenti invisibili!\"")
doc.add_paragraph("\"Ve l’avevo detto che c’era il culto!\"")

doc.add_heading("Rumore casuale senza significato durante il fight", 2)
doc.add_paragraph(
    "- Un cesto di cipolle si rovescia.\n"
    "- Una gallina scappata da chissà dove attraversa la piazza.\n"
    "- Un telo si stacca da uno stand.\n"
    "- Una bottiglia rotola per terra e si ferma contro il piede di un player."
)

doc.add_paragraph("Nessuno di questi dettagli significa nulla.")

doc.add_heading("Se catturano un ladro", 2)
doc.add_paragraph("Il ladro non sa del culto.")
doc.add_paragraph("\"Eravamo qui per mangiare o vendere due cose. Il vecchio ha iniziato a urlare.\"")
doc.add_paragraph("Se chiedono del fuggitivo:")
doc.add_paragraph("\"Uno dei nostri? Boh. Si è unito prima. Non so il nome.\"")
doc.add_paragraph("Non utile.")

doc.add_heading("Fase 7 – Se continuano: bassifondi e vecchio pozzo", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph("Dopo il fight, Diego è gasatissimo.")
doc.add_paragraph("\"Avete visto??? Erano lì, di notte, nel mercato, coi segni, coi rifiuti, coi sacchi. Tutto torna.\"")
doc.add_paragraph("Nulla torna, ma lui è convinto.")

doc.add_paragraph("Se i player vogliono smettere, va bene. Diego corre via o li insulta.")
doc.add_paragraph("Se continuano, lui li porta nei bassifondi, verso un vecchio pozzo.")

doc.add_heading("Il vecchio pozzo", 2)
doc.add_paragraph(
    "Descrizione: il pozzo è incastrato tra muri storti e case addossate l’una all’altra. Non sembra usato per acqua buona da molto tempo. "
    "Ci sono corde marce, secchi rotti e pietre umide. Da qualche finestra arriva luce fioca. Da un’altra, qualcuno chiude le imposte appena vi vede."
)

doc.add_paragraph("Diego:")
doc.add_paragraph("\"Qui si sentono rumori tutto il giorno. C’è la città di sotto. Sicuramente c’è il mercato nero.\"")

doc.add_paragraph(
    "Verità: il mercato nero esiste davvero, ma non si entra da qui senza parola chiave, mappa o contatto. Questa notte non devono arrivarci."
)

doc.add_heading("Prove", 2)
doc.add_paragraph("Perception CD 13:")
doc.add_paragraph("Dal pozzo arriva un eco basso, probabilmente acqua o vento in una cavità.")

doc.add_paragraph("Perception CD 18:")
doc.add_paragraph("A volte il suono sembra quasi un colpo lontano, ma può essere secchio, pietra, tubo, animale o immaginazione.")

doc.add_paragraph("Knowledge Local CD 15:")
doc.add_paragraph(
    "I bassifondi hanno vecchie cantine, cunicoli, magazzini murati e passaggi dimenticati. Le storie sulla “città sotto” sono comuni. "
    "Questa prova deve normalizzare in parte."
)

doc.add_heading("Rumore casuale senza significato", 2)
doc.add_paragraph(
    "- Un ratto esce da una crepa, guarda i player e scappa.\n"
    "- Qualcuno tossisce dietro una finestra.\n"
    "- C’è una corda annodata a metà, ma è solo vecchia.\n"
    "- Sul bordo del pozzo ci sono graffi, ma sono segni d’uso vecchio.\n"
    "- Una moneta di rame piegata sta nel fango: nessun significato."
)

doc.add_paragraph("Diego li interpreta tutti.")
doc.add_paragraph("\"La moneta piegata. Segnale. Chiarissimo.\"")
doc.add_paragraph("No. Non è un segnale.")

doc.add_heading("Fase 8 – Uomini di Aulus", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Arrivano alcuni uomini di Aulus. Non sono lì per il culto. Sono lì perché il pozzo e la zona sono vicini a traffici e passaggi "
    "che non vogliono far osservare. Chiedono cosa stiano facendo e se sanno qualcosa."
)

doc.add_paragraph("3 uomini, forse 4 se vuoi alzare la tensione.")

doc.add_paragraph("Capo:")
doc.add_paragraph("\"Vi siete persi?\"")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"No, vi abbiamo trovati.\"")
doc.add_paragraph("Capo:")
doc.add_paragraph("\"Pessima risposta.\"")

doc.add_heading("Dialogo", 2)
doc.add_paragraph("Capo:")
doc.add_paragraph("\"Che fate qui a quest’ora?\"")

doc.add_paragraph("Se i player rispondono in modo calmo:")
doc.add_paragraph("\"Allora portate via il vecchio e dimenticate il pozzo.\"")

doc.add_paragraph("Se chiedono cosa ci sia nel pozzo:")
doc.add_paragraph("\"Acqua sporca, topi e gente che fa domande stupide.\"")

doc.add_paragraph("Se Diego parla:")
doc.add_paragraph("\"I SEGNI. I RUMORI. IL MERCATO SOTTO. TUTTO.\"")

doc.add_paragraph("Capo:")
doc.add_paragraph("\"Questo urla sempre così?\"")

doc.add_heading("Possibili risoluzioni", 2)

doc.add_heading("Fermare Diego", 3)
doc.add_paragraph("Diplomacy CD 13 su Diego:")
doc.add_paragraph("Lo convincono a stare zitto abbastanza da evitare escalation.")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Mi state censurando perché ho ragione.\"")

doc.add_heading("Scusarsi e andare via", 3)
doc.add_paragraph("Diplomacy CD 14 con uomini di Aulus:")
doc.add_paragraph("Li lasciano andare, ma li seguono per qualche minuto.")
doc.add_paragraph("Capo:")
doc.add_paragraph("\"Bravi. Una bella passeggiata notturna finita bene.\"")

doc.add_heading("Mentire", 3)
doc.add_paragraph("Bluff CD 15:")
doc.add_paragraph("Dicono che stanno riportando Diego a casa, cercando un cane, inseguendo ladri, ecc.")
doc.add_paragraph("Successo: gli uomini di Aulus li lasciano andare, ma non credono davvero alla storia.")

doc.add_heading("Dare corda a Diego", 3)
doc.add_paragraph("Peggiora tutto.")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Chiedetegli dei segni! Chiedetegli del pozzo! Chiedetegli di BlackRock!\"")
doc.add_paragraph("Capo:")
doc.add_paragraph("\"Ok. Basta.\"")

doc.add_heading("Fight difficile", 2)
doc.add_paragraph(
    "Il combattimento deve essere chiaramente pericoloso. Grado sfida 3 circa contro party livello 2. "
    "Non deve essere combattimento obbligatorio: devono avere spiragli per scappare."
)

doc.add_paragraph(
    "Nemici:\n"
    "- 3 uomini di Aulus addestrati;\n"
    "- 1 capo più forte;\n"
    "- usano coltelli, bastoni ferrati, tattiche da strada;\n"
    "- cercano di ferire e intimidire, non necessariamente uccidere subito."
)

doc.add_heading("Spiragli per scappare", 2)
doc.add_paragraph(
    "Dai più possibilità, non una sola.\n"
    "- Vicolo stretto: Acrobatics CD 12 per passare tra casse e panni stesi.\n"
    "- Porta mezza rotta: Strength CD 13 per sfondarla e tagliare attraverso una casa vuota.\n"
    "- Folla notturna: Stealth CD 14 per perdersi tra vicoli e ombre.\n"
    "- Pozzo/corde: Athletics CD 14 per buttare giù un secchio e creare ostacolo.\n"
    "- Intimidire dopo aver ferito il capo: Intimidation CD 16 per aprire una finestra di fuga."
)

doc.add_paragraph("Diego durante la fuga:")
doc.add_paragraph("\"Ritirata strategica! Come Garibaldi!\"")
doc.add_paragraph("Se nessuno lo afferra, Diego corre nella direzione sbagliata.")

doc.add_heading("Se catturano un uomo di Aulus", 2)
doc.add_paragraph("Non sa nulla del culto. Sa solo che quella zona non deve attirare curiosi.")
doc.add_paragraph("\"Qui non si viene a fare domande.\"")
doc.add_paragraph("Se chiedono del pozzo:")
doc.add_paragraph("\"Il pozzo non è vostro.\"")
doc.add_paragraph("Se chiedono dei segni:")
doc.add_paragraph("\"Quali segni? Quelli che vede il vecchio dopo il vino?\"")
doc.add_paragraph("Non utile. Deve rinforzare l’idea che Diego stia delirando.")

doc.add_heading("Fase 9 – Fine della notte", 1)

doc.add_heading("Chiusura", 2)
doc.add_paragraph("Dopo fuga, fight o semplice allontanamento, Diego è convinto di aver dimostrato tutto. Non importa cosa sia successo.")

doc.add_paragraph("Diego:")
doc.add_paragraph("\"AVETE VISTO??? Tutto strano. Il mare, i segni, i magazzini, i ricchi, i ladri, il pozzo. Tutto collegato.\"")

doc.add_paragraph("Se i player dicono che non è collegato:")
doc.add_paragraph("\"Eh certo. È così che vi fregano. Vi fanno credere che le cose separate siano separate.\"")

doc.add_paragraph("Poi corre via senza spiegare altro.")
doc.add_paragraph("\"Devo controllare una cosa. Non seguitemi. Anzi seguitemi, no, meglio di no. Ci vediamo quando capirete.\"")
doc.add_paragraph("E sparisce in un vicolo.")

doc.add_heading("Feeling finale corretto", 2)
doc.add_paragraph("I player devono chiudere con:")
doc.add_paragraph("\"Abbiamo perso una notte dietro Diego. Forse abbiamo evitato che si facesse ammazzare. Ma questo vede complotti ovunque.\"")
doc.add_paragraph("Non:")
doc.add_paragraph("\"Abbiamo trovato il culto.\"")

doc.add_heading("Esiti", 1)

doc.add_heading("Esito A – I player mollano presto", 2)
doc.add_paragraph("Va bene. Diego li insulta, ma non succede altro.")
doc.add_paragraph(
    "Effetto:\n"
    "- Diego pensa che siano ciechi;\n"
    "- i player non ottengono nulla;\n"
    "- perfettamente accettabile."
)

doc.add_heading("Esito B – Seguono fino al mercato e vincono il fight", 2)
doc.add_paragraph("Hanno difeso Diego e magari fermato ladri comuni.")
doc.add_paragraph(
    "Effetto:\n"
    "- Diego è euforico;\n"
    "- nessuna prova concreta;\n"
    "- piccolo favore di Marcia o dei mercanti del mercato, se vuoi;\n"
    "- i player pensano che l’unica cosa reale fossero i ladri."
)

doc.add_heading("Esito C – Seguono fino al pozzo ed evitano il fight", 2)
doc.add_paragraph("Buon esito.")
doc.add_paragraph(
    "Effetto:\n"
    "- capiscono che Diego porta guai;\n"
    "- capiscono che nei bassifondi ci sono zone controllate;\n"
    "- non capiscono mercato nero o culto."
)

doc.add_heading("Esito D – Fight con uomini di Aulus", 2)
doc.add_paragraph("Esito pericoloso.")
doc.add_paragraph(
    "Effetto:\n"
    "- Aulus sente parlare dei player;\n"
    "- Diego scappa o rischia di essere ferito;\n"
    "- i player capiscono che i bassifondi hanno gruppi territoriali pericolosi;\n"
    "- nessuna prova cultuale."
)

doc.add_heading("Esito E – Diego viene ferito", 2)
doc.add_paragraph("Non ucciderlo qui, salvo scelta estrema dei player. Può scappare sanguinante.")
doc.add_paragraph("Diego:")
doc.add_paragraph("\"Mi volevano zittire! Classico! CLASSICO!\"")
doc.add_paragraph("I player devono pensare che sia colpa sua per aver provocato gente pericolosa.")

doc.add_heading("Clues Summary", 1)

table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"
hdr = table.rows[0].cells
hdr[0].text = "Evento"
hdr[1].text = "CD"
hdr[2].text = "Cosa sembra"
hdr[3].text = "Verità / uso futuro"

rows = [
    ("Mare leggermente strano", "18–22", "effetto di luce/corrente", "micro-contaminazione, non investigabile"),
    ("Segni carboncino al porto", "20–22", "sporco/marchiatura", "vero indizio se ricordato molto più avanti"),
    ("Rumore nel magazzino", "21–25", "animali/topi/corde", "forse attività nascosta, non accessibile"),
    ("Fuggitivo al mercato", "15–20", "ladro che scappa", "cultista minore, non identificabile"),
    ("Carboncino caduto", "19–20", "oggetto casuale", "indizio inutile ora"),
    ("Pozzo nei bassifondi", "13–18", "vecchie cavità/mercato nero mitico", "mercato nero vero, ma non accessibile"),
    ("Uomini di Aulus", "nessuna", "controllo criminale territoriale", "proteggono zona, non spiegano nulla"),
    ("Diego collega tutto", "nessuna", "delirio", "deve sembrare solo delirio"),
]

for evento, cd, sembra, verita in rows:
    cells = table.add_row().cells
    cells[0].text = evento
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = verita

doc.add_heading("Rumore casuale obbligatorio", 1)
doc.add_paragraph("Usa questi dettagli durante la sessione. Non significano nulla.")
doc.add_paragraph(
    "- Bicchiere rotto al Veliero.\n"
    "- Gatto con lisca sotto il tavolo.\n"
    "- Bruciatura circolare sul tavolo.\n"
    "- Topo che cade in un secchio.\n"
    "- Scarpa spaiata al porto.\n"
    "- Lanterna che tremola per stoppino vecchio.\n"
    "- Corda che batte tre volte.\n"
    "- Finestra che si chiude nel distretto nobiliare.\n"
    "- Cane che abbaia una volta.\n"
    "- Cesto di cipolle rovesciato nel mercato.\n"
    "- Gallina che attraversa la piazza.\n"
    "- Bottiglia che rotola durante il fight.\n"
    "- Moneta piegata nel fango vicino al pozzo.\n"
    "- Corda annodata senza motivo.\n"
    "- Vecchi graffi sul bordo del pozzo."
)

doc.add_paragraph("Se i player indagano troppo su uno di questi, dai una risposta normale. Non tutto ha un significato.")

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve sembrare una notte stupida diventata pericolosa perché Diego non sa stare zitto. "
    "I player non devono sentirsi premiati con verità chiare. Devono sentirsi trascinati in luoghi dove la città è strana, "
    "ma non abbastanza da dimostrare nulla."
)

doc.add_paragraph(
    "Il culto esiste dietro alcuni dettagli, ma non deve essere percepibile come culto. Anche i segnali veri devono sembrare rumore. "
    "Se i player tirano altissimo, dai micro-informazioni fisiche, non interpretazioni."
)

doc.add_paragraph(
    "Diego deve risultare irritante, ridicolo e convinto. Non farlo troppo simpatico o profetico. In questa fase, deve essere “quello che vede cose ovunque”."
)

doc.add_paragraph(
    "Gli uomini di Aulus non sono prova del culto. Sono solo criminalità territoriale. Se i player collegano Aulus a tutto, va bene. "
    "È una falsa pista accettabile."
)

doc.add_paragraph(
    "Il fight finale deve essere evitabile. Se parte, deve far pensare: “Abbiamo seguito Diego troppo lontano”, non “abbiamo trovato il nemico giusto”."
)

doc.add_paragraph("Feeling finale:")
doc.add_paragraph(
    "\"Diego ha perso una notte intera inseguendo onde, segni, ricchi, ladri e pozzi. L’unica cosa certa è che quasi ci faceva ammazzare.\""
)

doc.save("Day5_Diego_Quest_1_Tutto_Strano.docx")
print("Documento creato: Day5_Diego_Quest_1_Tutto_Strano.docx")