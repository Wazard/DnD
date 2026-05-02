from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorni 13–14 – Quest opzionale: Arthemol, il Coro di Carne", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Nota: questo documento contiene la quest, la struttura del combattimento, l’ambiente, l’uso delle guardie, le debolezze tattiche, "
    "i drop grezzi e la contrattazione finale. La scheda numerica completa del mostro non è inclusa, perché già trascritta separatamente."
)

doc.add_heading("Funzione della quest", 1)
doc.add_paragraph(
    "Questa è la quest opzionale di mezzo della sottotrama di Vaeltharuun. Serve a mostrare che gli esperimenti non sono solo cadaveri rianimati: "
    "qualcosa è uscito dal controllo del necromante. Arthemol deve essere grottesco, ripugnante, tragico e pericolosissimo. Non è un mostro casuale: "
    "è un errore vivente, nato da corpi assemblati male, alchimia, necromanzia instabile e disperazione."
)
doc.add_paragraph(
    "La quest è prendibile sia il giorno 13 che il giorno 14. Se i player aspettano fino al giorno 14, la situazione peggiora: più vittime, più paura, "
    "più pressione del governo. Il fight è pensato per essere mortale per un party di livello 4 se affrontato frontalmente senza preparazione. "
    "I player sono affiancati da 2 guardie di livello 5, ma le guardie non devono vincere al posto loro: devono dare supporto, assorbire rischio e mostrare quanto la cosa sia seria."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Bestia nei bassifondi – abbattimento richiesto")
doc.add_paragraph(
    "Il Governo Centrale richiede l’intervento di persone armate e capaci per eliminare una creatura pericolosa avvistata nei bassifondi. "
    "La bestia ha già causato feriti, morti e panico tra i residenti. Due guardie cittadine accompagneranno gli incaricati. "
    "Pagamento eccezionale a minaccia neutralizzata."
)
doc.add_paragraph("Postata da: Ufficio di sicurezza del Governo Centrale.")
doc.add_paragraph("Pagamento: eccezionale, con possibilità di bonus.")
doc.add_paragraph("Durata: 4–6 ore.")
doc.add_paragraph("Disponibile: giorno 13 e giorno 14.")
doc.add_paragraph("Tono: caccia urbana, horror corporeo, pericolo reale.")

doc.add_heading("Premessa reale per il DM", 1)
doc.add_paragraph(
    "La creatura è un esperimento fallito di Vaeltharuun. Non era pensata come arma. È nata da tentativi di capire come unire carne morta, "
    "memoria residua e impulso vitale. Il risultato è una cosa che non dovrebbe poter vivere, ma vive abbastanza da soffrire, nutrirsi, muoversi e terrorizzare."
)
doc.add_paragraph(
    "Vaeltharuun non la controlla più. Probabilmente l’ha abbandonata o creduta morta. Ora la creatura si nasconde nei bassifondi, "
    "attratta da calore, carne, rumore e luoghi umidi."
)
doc.add_paragraph(
    "Non deve esserci prova diretta che porta immediatamente a Vaeltharuun, ma i player devono poter collegare questa cosa alla quest del giorno 11: "
    "cuciture, conservanti, pezzi anatomici non compatibili, odore alchemico, carne ricostruita male."
)

doc.add_heading("La creatura", 1)

doc.add_heading("Nome", 2)
doc.add_paragraph("Nome dato da Vaeltharuun: Arthemol, Primo Ricordo Incompleto.")
doc.add_paragraph("Nome comune nei bassifondi: la Bestia Cucita, il Cane dei Morti, la Cosa che Striscia, la Viverna dei Vicoli.")

doc.add_heading("Descrizione disturbante", 2)
doc.add_paragraph(
    "Arthemol non sembra nato. Sembra assemblato contro la volontà della carne. Ha il corpo lungo e deformato di una bestia enorme, "
    "ma le proporzioni sono sbagliate: un fianco troppo alto, una spalla quasi umana, zampe posteriori che ricordano quelle di un cavallo morto, "
    "una coda di vertebre esposte e una testa vagamente simile a quella di una viverna, ricostruita con mandibole non sue."
)
doc.add_paragraph(
    "La pelle non lo copre: trattiene a fatica ciò che c’è sotto. Alcuni punti sono chiusi con filo nero, altri con graffe metalliche, "
    "altri con strisce di cuoio funebre. Quando si muove, dalle cuciture cola liquido scuro misto a calce e conservanti. Ogni tanto una bocca secondaria, "
    "cucita male sul torace o sul collo, si apre senza emettere parole. Solo aria."
)
doc.add_paragraph(
    "Non ruggisce come una bestia. Respira come molte persone che stanno morendo insieme."
)

doc.add_heading("Tono corretto", 2)
doc.add_paragraph(
    "Non deve sembrare cool. Deve fare schifo. Deve essere pietoso e orrendo insieme. Se i player lo uccidono, deve sembrare necessario, ma non glorioso."
)

doc.add_heading("Fase 1 – Presa in carico dal governo", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "I player vengono mandati a un piccolo presidio o ufficio di sicurezza vicino ai bassifondi. Non al palazzo governativo principale: sarebbe troppo importante. "
    "Qui ci sono mappe sporche, guardie stanche e cittadini arrabbiati fuori dalla porta."
)

doc.add_heading("NPC – Funzionario Decimo Varo", 2)
doc.add_paragraph("Funzionario basso del governo, non nobile. Vuole chiudere la faccenda prima che diventi un problema politico.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Non ci interessa da dove venga. Ci interessa che smetta di uccidere persone nei vicoli.\"")
doc.add_paragraph("\"La paga è alta perché il lavoro è brutto, non perché siamo generosi.\"")
doc.add_paragraph("\"Due guardie vi accompagneranno. Non per controllarvi. Per evitare che, se morite, nessuno sappia dove recuperarvi.\"")
doc.add_paragraph("Se i player chiedono descrizioni precise:")
doc.add_paragraph(
    "\"Chi l’ha vista parla di ali, corna, zampe, braccia, facce. Nessuno concorda. Questo di solito significa panico. O qualcosa di peggio.\""
)

doc.add_heading("Fase 2 – Le due guardie", 1)

doc.add_heading("Guardia 1 – Tullio", 2)
doc.add_paragraph("Veterano pratico, armatura consumata, lancia corta e scudo. Non è codardo, ma non vuole morire per i bassifondi.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Se vedete qualcosa che riempie tutto il vicolo, non fate gli eroi. Fate spazio.\"")
doc.add_paragraph("\"Io posso tenere una linea. Non posso tenere un miracolo.\"")

doc.add_heading("Guardia 2 – Sabina", 2)
doc.add_paragraph("Più giovane, nervosa ma competente. Balestra, coltello, piccola lanterna schermata. Ha paura ma non scappa subito.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Dicono che abbia preso un uomo dal tetto. Non so se crederci. Vorrei non doverlo scoprire.\"")
doc.add_paragraph("\"Se urlo ‘indietro’, indietro vuol dire indietro. Non vuol dire discutiamo.\"")

doc.add_heading("Uso meccanico delle guardie", 2)
doc.add_paragraph(
    "Le guardie servono a dare supporto, aiutare civili, distrarre la creatura, rischiare ferite gravi o morte se i player sbagliano, "
    "e permettere al fight di sembrare più grande. Non devono essere fortissime e non devono risolvere il combattimento da sole."
)
doc.add_paragraph(
    "Tullio può usare Aid Another, attirare un attacco, dare copertura a un alleato vicino, bloccare una carica una volta rompendo lo scudo, "
    "cadere a terra ma non morire subito."
)
doc.add_paragraph(
    "Sabina può sparare con balestra, aiutare civili, stabilizzare un ferito, gridare avvisi, trascinare via un player incosciente una volta, se ci sta narrativamente."
)

doc.add_heading("Momenti possibili per le guardie", 2)
doc.add_paragraph(
    "Tullio pianta lo scudo a terra e la creatura lo colpisce come un carro. Il legno si spacca. Lui resta in piedi mezzo secondo, poi cade in ginocchio sputando sangue."
)
doc.add_paragraph(
    "Sabina non mira alla testa. Mira ai punti cuciti. Quando il quadrello entra nella carne, qualcosa si strappa e la creatura urla con più di una voce."
)

doc.add_heading("Fase 3 – Indagine nei bassifondi", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "La bestia non è ferma in una stanza. I player devono seguirne tracce tra vicoli, cortili, tetti bassi e canali di scolo."
)
doc.add_paragraph(
    "I bassifondi non sono silenziosi, ma il rumore qui è diverso. Non è mercato, non è porto, non è vita piena. "
    "È tosse dietro le finestre, passi che si fermano quando girate l’angolo, porte chiuse con fretta. Ogni tanto qualcuno guarda le due guardie e poi voi, "
    "come se non sapesse quale presenza lo spaventi di più."
)

doc.add_heading("Testimoni", 2)

doc.add_heading("Vecchia dalla finestra", 3)
doc.add_paragraph("\"Non camminava. Si tirava dietro il corpo.\"")
doc.add_paragraph("Diplomacy CD 12: parla di più.")
doc.add_paragraph("\"Ho sentito ossa. Non rotte. Ossa che battevano sulla pietra.\"")

doc.add_heading("Ragazzo ferito", 3)
doc.add_paragraph("Ha un graffio lungo sul fianco. Non è velenoso, ma brutto.")
doc.add_paragraph("\"Pensavo fosse un cane grosso. Poi il cane ha aperto troppe bocche.\"")
doc.add_paragraph("Heal/Medicine CD 14: la ferita è irregolare, fatta da osso o artiglio non naturale.")

doc.add_heading("Venditore di stracci", 3)
doc.add_paragraph("\"È passata sopra i tetti bassi. O sotto. Non lo so. La casa tremava.\"")
doc.add_paragraph("Sense Motive CD 13: è terrorizzato ma non sta inventando.")

doc.add_heading("Tracce", 2)
doc.add_paragraph("Survival CD 13: tracce di trascinamento, impronte irregolari, graffi sui muri.")
doc.add_paragraph("Perception CD 14: su una parete c’è sangue scuro misto a qualcosa di oleoso.")
doc.add_paragraph("Medicine / Alchemy CD 15: l’odore ricorda conservanti, calce e carne vecchia, simile a quello trovato alla cappella.")
doc.add_paragraph(
    "Knowledge Nature CD 16: non c’è logica animale pulita nel movimento. Non caccia come un lupo o un grande rettile. "
    "Sembra attirata da rumori, carne e panico."
)

doc.add_heading("Fase 4 – Preparazione prima del fight", 1)
doc.add_paragraph(
    "Questa fase è fondamentale perché il fight è mortale. Se i player non preparano trappole, terreno, fuoco o vie di fuga, il combattimento deve essere molto più duro."
)

doc.add_heading("Possibili preparazioni", 2)
doc.add_paragraph("Tendere una trappola con carne o sangue – Survival CD 14: Arthemol arriva in una zona scelta dai player invece che in un vicolo pessimo.")
doc.add_paragraph("Preparare fuoco o olio – Craft / Alchemy CD 14: crea una zona pericolosa che rallenta Arthemol o gli infligge danno aumentato.")
doc.add_paragraph("Bloccare un vicolo con carri o tavole – Athletics CD 14 o Craft CD 13: riduce la mobilità della creatura o le impedisce di caricare.")
doc.add_paragraph("Mettere civili al sicuro – Diplomacy CD 13: riduce complicazioni durante il fight.")
doc.add_paragraph("Studiare il terreno – Perception CD 13: permette di scegliere un punto con vie di fuga e copertura.")
doc.add_paragraph(
    "Chiedere alle guardie di coordinarsi – Diplomacy CD 12 con Tullio/Sabina: le guardie agiscono meglio; "
    "una tiene linea, l’altra copre con balestra o aiuta feriti."
)

doc.add_heading("Penalità se non preparano nulla", 2)
doc.add_paragraph(
    "Se i player affrontano Arthemol senza preparazione, il fight parte in condizioni peggiori: vicolo stretto, civili vicini, poca luce, "
    "creatura con sorpresa parziale, guardie meno coordinate e nessun punto di blocco pronto."
)
doc.add_paragraph(
    "Questo deve essere duro. L’obiettivo è punire l’approccio frontale stupido, non uccidere arbitrariamente. I segnali di pericolo devono essere evidenti prima del fight."
)

doc.add_heading("Fase 5 – Primo contatto", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph("La creatura non appare subito in piena vista. Prima si sente.")
doc.add_paragraph(
    "Il primo rumore non è un ruggito. È un colpo umido contro pietra. Poi un raschiare lungo, come un sacco pieno di ossa trascinato sul selciato. "
    "Sabina alza la balestra prima ancora di vedere qualcosa. Tullio stringe lo scudo. Da un vicolo laterale arriva un respiro spezzato, troppo grande per appartenere a un uomo."
)
doc.add_paragraph("Poi appare.")
doc.add_paragraph(
    "La bestia si piega per passare tra due muri e per un momento sembra incastrarsi nel mondo. Poi la carne cede, le ossa scattano, e passa."
)

doc.add_heading("Fase 6 – Bossfight mortale", 1)

doc.add_heading("Difficoltà", 2)
doc.add_paragraph(
    "Party livello 4 + 2 guardie livello 5. Arthemol ha GS nominale 9, ma deve funzionare come GS effettivo 7–8 se i player preparano correttamente il terreno, "
    "usano fuoco, luce sacra, trappole e guardie. Senza preparazione, deve risultare mortale."
)

doc.add_heading("Debolezze importanti", 2)
doc.add_paragraph(
    "Vulnerabilità al fuoco x1.5: le cuciture, i conservanti e i fluidi alchemici reagiscono male al calore. Il fuoco non solo brucia: fa contrarre la carne cucita."
)
doc.add_paragraph(
    "Vulnerabilità al bene / energia positiva x1.5: Arthemol non è un non morto puro, ma è una vita costruita su morte, calce, anima residua e necromanzia instabile. "
    "La luce sacra lo fa collassare dall’interno."
)
doc.add_paragraph(
    "Vulnerabilità tattica: Arthemol è incastrabile tra due case strette, un arco basso, due carri, una tettoia crollata o un passaggio murato. "
    "Se i player preparano o sfruttano bene il terreno, può restare bloccato per 2 round."
)

doc.add_heading("Meccanica: Arthemol bloccato", 2)
doc.add_paragraph(
    "Condizione: i player preparano o sfruttano il terreno con una prova riuscita. Prove possibili: Knowledge Local CD 14 per scegliere un vicolo adatto, "
    "Perception CD 14 per notare un punto stretto, Athletics CD 15 per spostare carri/travi, Craft/Engineering CD 15 per indebolire una tettoia, "
    "Survival CD 14 per attirarlo col sangue/carne."
)
doc.add_paragraph(
    "Effetto: Arthemol resta bloccato per 2 round. Durante questi 2 round non può caricare, subisce -2 CA, può attaccare solo con morso o coda, "
    "non può fare pieno attacco. Può tentare Forza CD 18 alla fine del secondo round per liberarsi prima, se vuoi ridurre il controllo."
)

doc.add_heading("Capacità da usare in fight", 2)

doc.add_heading("Carica scomposta", 3)
doc.add_paragraph(
    "Se Arthemol ha almeno 6 metri di spazio in linea retta, può caricare. Dopo una carica resta sbilanciato fino all’inizio del suo turno successivo: "
    "-2 CA e niente attacchi di opportunità. Questa capacità punisce chi combatte in strada aperta, ma premia chi blocca i vicoli."
)

doc.add_heading("Trascinamento della carne", 3)
doc.add_paragraph(
    "Se colpisce con morso o artiglio, può tentare una manovra di lotta/trascinamento. Non usarla per uccidere gratis: usala per separare il caster, "
    "tirare qualcuno fuori dalla linea, mettere pressione al paladino o creare panico."
)

doc.add_heading("Coda vertebrale", 3)
doc.add_paragraph(
    "Una volta ogni 1d4 round, Arthemol può colpire con la coda in un arco. Se il mostro è bloccato tra case o carri, non può usare questa capacità."
)

doc.add_heading("Coro di gola morta", 3)
doc.add_paragraph(
    "Una volta per combattimento, quando scende sotto il 50% PF, tutte le bocche secondarie emettono un suono impossibile. "
    "I paladini, effetti di remove fear, performance bardiche o luce sacra possono dare bonus o annullare l’effetto. Questo dà spotlight a paladino e bardo/guerriero."
)

doc.add_heading("Carne che ricorda", 3)
doc.add_paragraph(
    "Quando Arthemol subisce danno da energia positiva, bene o fuoco, perde momentaneamente coesione. "
    "Se subisce abbastanza danno da una di queste fonti in un round, perde velocità e non può usare carica scomposta nel turno successivo."
)

doc.add_heading("Meccanica speciale – Carcasse che si staccano", 2)
doc.add_paragraph(
    "Arthemol è composto da corpi cuciti insieme. Quando subisce un colpo molto forte o raggiunge certe soglie di danno, alcune parti si strappano e cadono a terra, "
    "ma non restano morte: si rialzano come resti autonomi, tremanti, incompleti."
)

doc.add_heading("Metodo consigliato: soglie di PF", 3)
doc.add_paragraph(
    "- 75% PF: cade 1 carcassa minore.\n"
    "- 50% PF: cadono 2 carcasse minori.\n"
    "- 25% PF: cade 1 carcassa maggiore oppure 2 carcasse minori."
)
doc.add_paragraph(
    "Metodo alternativo: ogni volta che la creatura subisce un colpo molto forte, puoi tirare 1d6. Con 1–3 non succede nulla, con 4–5 cade 1 carcassa minore, "
    "con 6 cade 1 carcassa minore e Arthemol perde una reazione/azione secondaria per quel round."
)
doc.add_paragraph("Limite importante: massimo 4 carcasse totali durante tutto il fight. Altrimenti il GS esplode.")

doc.add_heading("Descrizione della prima carcassa", 3)
doc.add_paragraph(
    "Il colpo apre una cucitura enorme. Un torso scivola fuori dalla massa principale, cade sul selciato... poi le dita si piegano contro la pietra. "
    "Non era morto abbastanza."
)

doc.add_heading("Fasi del fight", 2)

doc.add_heading("Fase 1: 100%–75% PF", 3)
doc.add_paragraph(
    "Arthemol è intero, pesante, aggressivo. Usa carica, coda e morso. Al 75% PF cade 1 carcassa minore."
)

doc.add_heading("Fase 2: 75%–50% PF", 3)
doc.add_paragraph(
    "La creatura diventa più instabile. Perde fluidi, pezzi, equilibrio. I player capiscono che fuoco e luce sacra funzionano meglio. "
    "Al 50% PF cadono 2 carcasse minori. Se i player hanno preparato fuoco o ostacoli, questo è il momento buono per sfruttarli."
)

doc.add_heading("Fase 3: 50%–25% PF", 3)
doc.add_paragraph(
    "Il fight diventa sporco. Arthemol prova a trascinare qualcuno, fuggire o buttarsi verso una zona piena di civili. "
    "A 25% PF cade 1 carcassa maggiore, oppure solo 1 carcassa minore se il party è messo male."
)

doc.add_heading("Fase 4: sotto 25% PF", 3)
doc.add_paragraph(
    "Arthemol non combatte più in modo pulito. Si agita, sfonda muri leggeri, trascina pezzi, cerca carne o fuga. "
    "I player possono finirlo, lasciarlo fuggire ferito, intrappolarlo e bruciarlo, oppure usare energia sacra per collassare i resti."
)

doc.add_heading("Vie di fuga e soluzioni ambientali", 2)
doc.add_paragraph(
    "Queste devono essere chiare. Il fight è mortale, quindi i player devono capire che possono vincere anche usando la città."
)
doc.add_paragraph(
    "Far crollare una tettoia – Athletics CD 15 o attacco mirato: Arthemol resta bloccato o rallentato per 1–2 round.\n"
    "Attirarlo in un vicolo stretto – Knowledge Local CD 13 o Perception CD 14: riduce i suoi attacchi laterali, ma aumenta rischio di blocco.\n"
    "Incendiare olio o rifiuti – Alchemy / Survival CD 14: crea barriera temporanea.\n"
    "Usare un carro come ostacolo – Athletics CD 14: blocca carica o forza Arthemol a sprecare round.\n"
    "Fuggire verso una strada più larga – Acrobatics / Athletics CD 13: permette di riorganizzarsi.\n"
    "Lasciare che le guardie coprano la ritirata – scelta dura: una guardia può restare indietro e rischiare morte."
)

doc.add_heading("Se una guardia sta per morire", 2)
doc.add_paragraph(
    "Questa scena è importante per l’ultima fase di contrattazione. Se Tullio o Sabina finiscono a terra, dai ai player un momento chiaro per salvarli."
)
doc.add_paragraph(
    "Esempi:\n"
    "- Tullio viene schiacciato contro un muro e la creatura sta per finirlo.\n"
    "- Sabina viene afferrata da una carcassa maggiore e trascinata verso la bestia.\n"
    "- Una guardia cade sotto una tettoia instabile mentre Arthemol carica."
)
doc.add_paragraph(
    "Azioni possibili:\n"
    "- Heal/Medicine CD 14 per stabilizzare.\n"
    "- Athletics CD 15 per trascinarla fuori portata.\n"
    "- Attacco mirato o magia per forzare Arthemol a mollare.\n"
    "- Coordinare civili o l’altra guardia con Diplomacy/Intimidation."
)
doc.add_paragraph(
    "Se i player salvano una guardia che sarebbe morta, il governo può pagare extra nella fase finale, e la guardia sopravvissuta può testimoniare a loro favore."
)

doc.add_heading("Fase 7 – Dopo il fight e drop grezzi", 1)

doc.add_heading("Se Arthemol muore", 2)
doc.add_paragraph(
    "Quando cade, non cade come un animale. Cede a pezzi. Una zampa smette prima, poi la schiena si piega, poi la testa batte contro la pietra con un suono troppo umano. "
    "Per qualche secondo continua a respirare, o qualcosa dentro di lui continua a farlo. Poi le cuciture mollano e l’odore vi raggiunge tutto insieme."
)

doc.add_heading("Se i player lo mettono in fuga", 2)
doc.add_paragraph(
    "Va bene. È una quest di abbattimento, quindi il governo paga meno o chiede prova. Ma narrativamente è accettabile se il fight era troppo pericoloso."
)
doc.add_paragraph(
    "Possibili conseguenze:\n"
    "- Arthemol torna il giorno 14 se affrontato il giorno 13;\n"
    "- se è già giorno 14, viene trovato morto o quasi morto vicino alla cappella/ossario, creando ponte verso giorno 16;\n"
    "- il governo riduce la paga ma riconosce il rischio."
)

doc.add_heading("Drop grezzi della mostruosità", 2)
doc.add_paragraph(
    "I drop non devono essere oggetti già perfetti dentro il mostro. Devono essere materiali mostruosi. Governo, Borin, un alchimista o il tempio potranno convertirli "
    "in oggetti utili. Questo rende il loot narrativo e credibile."
)

doc.add_heading("1. Placca sternale con frammento funebre", 3)
doc.add_paragraph(
    "Una placca ossea o metallica incastrata nel petto della creatura, sporca di calce e carne morta. Ha un frammento di simbolo funebre o una vecchia incisione consumata."
)
doc.add_paragraph(
    "Uso possibile: se purificata dal tempio o lavorata da un artigiano, può diventare un Sigillo solare da scudo per il paladino."
)

doc.add_heading("2. Ghiandola necrotica calda", 3)
doc.add_paragraph(
    "Una massa scura, fredda all’esterno ma tiepida al centro, trovata sotto la gola o nel petto. Pulsa ancora per qualche secondo dopo l’estrazione."
)
doc.add_paragraph("Medicine / Alchemy CD 15: estrarla senza romperla.")
doc.add_paragraph("Fallimento: nausea, danno lieve o contaminazione dell’area.")
doc.add_paragraph(
    "Uso possibile: se stabilizzata da un alchimista, può diventare Anello di vetro caldo o reagente arcano per lo stregone."
)

doc.add_heading("3. Aculeo osseo instabile", 3)
doc.add_paragraph(
    "Una spina della coda o un frammento d’osso nero, lungo e sottile, con venature scure come fili intrappolati."
)
doc.add_paragraph(
    "Uso possibile: Borin o un artigiano può trasformarlo in Ago d’osso nero per il ladro/stregone, oppure in 3 punte speciali per frecce o quadrelli."
)

doc.add_heading("4. Filo chirurgico nero", 3)
doc.add_paragraph(
    "Filo metallico o cerato trovato tra le cuciture della creatura. È abbastanza resistente da aver tenuto insieme carne morta e osso sotto stress impossibile."
)
doc.add_paragraph(
    "Uso possibile: se ripulito e lavorato, può diventare parte della Fibula del comando cittadino per il bardo/guerriero, o rinforzo per uno strumento/elsa/armatura leggera."
)

doc.add_heading("5. Targhetta funebre fusa nella carne", 3)
doc.add_paragraph(
    "Piccola targhetta o frammento con nome parziale di uno dei cadaveri usati. Questo non è loot da potenziare: è una prova morale."
)
doc.add_paragraph(
    "Uso possibile: restituirla a una famiglia dei bassifondi. Può dare un favore futuro, informazioni o fiducia da parte dei poveri."
)
doc.add_paragraph("Esempi di testo parziale:")
doc.add_paragraph("\"...LIA, figlia di...\"")
doc.add_paragraph("\"...NEREUS...\"")

doc.add_heading("6. Brandello di pergamena cerata", 3)
doc.add_paragraph(
    "Infilato tra punti o dentro un tubo di metallo spezzato. Usalo solo se vuoi dare un chiaro ponte verso il giorno 16."
)
doc.add_paragraph("Testo parziale:")
doc.add_paragraph("\"...reazione non stabile...\"")
doc.add_paragraph("\"...la forma animale rigetta...\"")
doc.add_paragraph("\"...non è Serena...\"")
doc.add_paragraph("Non deve contenere firma.")

doc.add_heading("Distribuzione consigliata per party", 2)
doc.add_paragraph(
    "- Paladino: Placca sternale con frammento funebre -> Sigillo solare da scudo.\n"
    "- Stregone: Ghiandola necrotica calda -> Anello di vetro caldo / reagente arcano.\n"
    "- Ladro/Stregone: Aculeo osseo instabile -> Ago d’osso nero o punte speciali.\n"
    "- Bardo/Guerriero: Filo chirurgico nero -> Fibula del comando cittadino o rinforzo tattico.\n"
    "- Party/ruolo sociale: Targhetta funebre -> favore futuro nei bassifondi."
)

doc.add_heading("Fase 8 – Contrattazione col governo", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Dopo il fight, i player tornano al presidio o vengono raggiunti da Decimo Varo e da alcuni uomini del governo. "
    "Il tono deve essere freddo e burocratico, quasi offensivo dopo quello che hanno affrontato."
)

doc.add_paragraph("Decimo Varo:")
doc.add_paragraph("\"La creatura è morta?\"")
doc.add_paragraph("Se mostrano i resti:")
doc.add_paragraph("\"Bene. Allora possiamo iniziare a parlare di pagamento.\"")

doc.add_heading("Pagamento base", 2)
doc.add_paragraph(
    "Dato che la quest prometteva pagamento eccezionale, la paga deve sembrare alta, ma il governo proverà comunque a ridurre, ritardare o convertire parte della somma in dotazioni."
)
doc.add_paragraph(
    "Valori consigliati per economia normale:\n"
    "- successo pieno: 120–180 mo totali;\n"
    "- successo con danni gravi o guardia morta: 100–140 mo;\n"
    "- creatura scacciata ma non uccisa: 50–80 mo;\n"
    "- prova fisica importante consegnata: +20–30 mo."
)
doc.add_paragraph(
    "Se la tua economia è più stretta, dimezza tutto. Il punto è che deve sembrare una paga eccezionale rispetto alle quest normali."
)

doc.add_heading("Contrattazione", 2)
doc.add_paragraph(
    "I player possono contrattare. Il governo non è generoso, ma è sensibile a prove, testimoni, rischio pubblico, sopravvivenza delle guardie e panico evitato."
)
doc.add_paragraph("Diplomacy CD 15: ottengono il pagamento pieno senza ritardi.")
doc.add_paragraph("Diplomacy CD 18: ottengono pagamento pieno + piccolo bonus o lavorazione gratuita di un drop grezzo.")
doc.add_paragraph("Intimidation CD 16: il governo paga, ma prende nota del comportamento dei player.")
doc.add_paragraph("Professione mercante / Knowledge Local CD 14: capiscono quale cifra è ragionevole e quando il funzionario sta tirando al ribasso.")
doc.add_paragraph("Presentare prove fisiche chiare: +2 circostanziale alla contrattazione.")
doc.add_paragraph("Avere una guardia sopravvissuta come testimone: +2 circostanziale alla contrattazione.")

doc.add_heading("Bonus per salvataggio di una guardia", 2)
doc.add_paragraph(
    "Se i player salvano la vita a Tullio o Sabina quando stava per morire, il governo può pagare extra. Non per bontà: per evitare scandali, "
    "perché la guardia testimonia e perché una morte ufficiale costa politicamente."
)
doc.add_paragraph("Bonus consigliato:")
doc.add_paragraph(
    "- +20–40 mo totali;\n"
    "- oppure lavorazione gratuita di un drop grezzo;\n"
    "- oppure promessa scritta di accesso a un fabbro/alchimista governativo;\n"
    "- oppure favore futuro da Tullio/Sabina."
)

doc.add_paragraph("Tullio, se salvato:")
doc.add_paragraph("\"Scrivete pure che senza di loro adesso sarei dentro un sacco.\"")

doc.add_paragraph("Sabina, se salvata:")
doc.add_paragraph("\"Non hanno solo ucciso la bestia. Hanno riportato indietro anche noi.\"")

doc.add_paragraph("Decimo Varo, contrariato:")
doc.add_paragraph("\"La testimonianza delle guardie verrà... considerata nella liquidazione.\"")

doc.add_heading("Se una guardia muore", 2)
doc.add_paragraph(
    "Il governo può provare a usare la morte per ridurre la paga o spostare colpa sui player."
)
doc.add_paragraph("Decimo Varo:")
doc.add_paragraph("\"Una guardia cittadina è morta sotto vostro incarico operativo. Questo complica la liquidazione.\"")
doc.add_paragraph("Risposta possibile dei player:")
doc.add_paragraph(
    "Diplomacy CD 16: ricordano che le guardie erano state assegnate dal governo e che senza i player ci sarebbero state più vittime.\n"
    "Intimidation CD 15: il governo paga per evitare discussioni pubbliche.\n"
    "Presentare il corpo della creatura e testimoni dei bassifondi: +2 alla prova."
)

doc.add_heading("Pagamento in dotazioni invece che monete", 2)
doc.add_paragraph(
    "Soluzione molto realistica: il governo paga parte in monete e parte in accesso a lavorazione dei materiali grezzi."
)
doc.add_paragraph("Decimo Varo:")
doc.add_paragraph(
    "\"Una quota della ricompensa può essere convertita in dotazioni speciali per servizio straordinario. È più rapido della tesoreria.\""
)
doc.add_paragraph(
    "Traduzione pratica: i player ottengono meno monete, ma possono far rifinire i drop in oggetti personalizzati. Questo aiuta a non rompere l’economia."
)

doc.add_heading("Esiti", 1)

doc.add_heading("Esito A – Arthemol ucciso, entrambe le guardie vive", 2)
doc.add_paragraph(
    "Successo pieno. Il governo paga bene, i bassifondi respirano, i player ottengono prove forti sugli esperimenti e materiali grezzi da rifinire."
)

doc.add_heading("Esito B – Arthemol ucciso, una guardia salvata da morte certa", 2)
doc.add_paragraph(
    "Successo eccellente. Il governo può pagare extra o offrire lavorazione gratuita di un drop. La guardia sopravvissuta diventa possibile contatto."
)

doc.add_heading("Esito C – Arthemol ucciso, una guardia morta", 2)
doc.add_paragraph(
    "Successo amaro. Il governo paga, ma può provare a ridurre la somma. L’altra guardia può testimoniare a favore dei player se il comportamento è stato corretto."
)

doc.add_heading("Esito D – Arthemol scacciato", 2)
doc.add_paragraph(
    "Successo parziale. Il governo paga meno. Se è giorno 13, Arthemol può tornare il giorno 14. Se è giorno 14, può essere trovato morto o recuperato da altri."
)

doc.add_heading("Esito E – Player fuggono", 2)
doc.add_paragraph(
    "Non è fallimento totale se il fight era ingestibile. Nessuna paga piena, guardie forse ferite o morte, governo irritato, paura nei bassifondi in aumento."
)

doc.add_heading("Esito F – Player ignorano la quest fino a fine giorno 14", 2)
doc.add_paragraph(
    "Arthemol viene abbattuto da altri con molte perdite, oppure sparisce. Meno informazioni sulla sottotrama, più morti nei bassifondi, "
    "Vaeltharuun ha tempo di ripulire tracce, giorno 16 più difficile o più cupo."
)

doc.add_heading("Clues Summary", 1)

table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"
hdr = table.rows[0].cells
hdr[0].text = "Indizio"
hdr[1].text = "CD"
hdr[2].text = "Cosa sembra"
hdr[3].text = "Cosa significa davvero"

rows = [
    ("Odore di conservanti", "15", "carne trattata", "collegamento agli esperimenti"),
    ("Cuciture e filo nero", "14–16", "mostro assemblato", "stesso metodo delle fosse"),
    ("Parti anatomiche incompatibili", "15", "deformità", "costruzione artificiale"),
    ("Carcasse che si staccano", "osservabile", "corpi nella bestia", "Arthemol è composto da cadaveri"),
    ("Reazione al fuoco", "osservabile", "paura animale", "corpo instabile"),
    ("Reazione alla luce sacra", "osservabile", "non morto/innaturale", "necromanzia impura"),
    ("Targhetta funebre", "nessuna/12", "vittima casuale", "corpo rubato dalle fosse"),
    ("Pergamena parziale", "15", "appunto tecnico", "Vael cercava una forma stabile"),
    ("La creatura soffre", "nessuna", "mostro patetico", "esperimento fallito, non arma volontaria"),
]

for indizio, cd, sembra, vero in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = vero

doc.add_heading("Rumore casuale obbligatorio", 1)
doc.add_paragraph("Dettagli senza significato:")
doc.add_paragraph(
    "- un bambino lascia cadere una trottola e la recupera senza parlare;\n"
    "- una finestra si chiude appena passano le guardie;\n"
    "- un cane abbaia a una botte vuota;\n"
    "- una vecchia lancia acqua sporca in strada e poi si scusa;\n"
    "- un pezzo di stoffa blu resta impigliato a un chiodo;\n"
    "- un topo enorme attraversa il vicolo e sparisce sotto una porta;\n"
    "- una campanella di una bancarella rotta tintinna senza motivo importante;\n"
    "- un uomo ubriaco dice di aver visto due bestie, ma era solo ubriaco;\n"
    "- una macchia sul muro sembra una mano, ma è muffa;\n"
    "- un vaso cade da una finestra molto lontana."
)
doc.add_paragraph("Normalizza se i player si fissano. La quest ha già abbastanza indizi veri.")

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve far capire che la sottotrama necromantica è pericolosa anche fuori dalla cappella. Arthemol non è lì per dare XP: "
    "è la prova vivente che qualcuno sta sperimentando su corpi poveri e producendo orrori che poi ricadono sui bassifondi."
)
doc.add_paragraph(
    "Il fight deve essere mortale, ma non ingiusto. Dai ai player segnali chiari: guardie spaventate, testimoni traumatizzati, tracce enormi, "
    "preparazione possibile, vie di fuga. Se entrano frontalmente senza piano, devono rischiare grosso."
)
doc.add_paragraph(
    "La meccanica delle carcasse che si staccano è molto forte: non superare 4 carcasse totali. Il suo scopo è creare panico tattico e disgusto, "
    "non trasformare il fight in un massacro senza controllo."
)
doc.add_paragraph(
    "Non rendere Arthemol malvagio in senso classico. È aggressivo, affamato e instabile, ma soprattutto è sbagliato. "
    "Ucciderlo deve sembrare anche un atto di misericordia."
)
doc.add_paragraph(
    "Le guardie sono importanti. Se sopravvivono, umanizzano il governo. Se muoiono, mostrano che anche le istituzioni sono impreparate davanti agli orrori che la città sta producendo."
)
doc.add_paragraph(
    "L’ultima fase di contrattazione serve a chiudere con il tono giusto: dopo l’orrore, la burocrazia. Il governo può essere utile, ma resta freddo, contabile e interessato alla gestione pubblica del problema."
)
doc.add_paragraph(
    "Feeling finale:"
)
doc.add_paragraph(
    "\"Non era una bestia dei bassifondi. Era qualcosa che qualcuno aveva costruito, poi abbandonato a mangiare la città che l’aveva ignorata.\""
)

doc.save("Day13_14_Arthemol_Coro_di_Carne_Quest.docx")
print("Documento creato: Day13_14_Arthemol_Coro_di_Carne_Quest.docx")