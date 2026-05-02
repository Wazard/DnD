from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorni 13–14 – Quest opzionale: Bestia nei bassifondi – abbattimento richiesto", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è la quest opzionale di mezzo della sottotrama di Vaeltharuun. Serve a mostrare che gli esperimenti "
    "non sono solo cadaveri rianimati: qualcosa è uscito dal controllo del necromante. La creatura deve essere grottesca, ripugnante, "
    "tragica e pericolosissima. Non è un mostro casuale: è un errore vivente, nato da corpi assemblati male, alchimia, necromanzia instabile e disperazione."
)

doc.add_paragraph(
    "La quest è prendibile sia il giorno 13 che il giorno 14. Se i player aspettano fino al giorno 14, la situazione peggiora: più vittime, "
    "più paura, più pressione del governo. Il fight è pensato per essere mortale per un party di livello 4 se affrontato frontalmente senza preparazione. "
    "I player sono affiancati da 2 guardie, ma le guardie non devono vincere al posto loro: devono dare supporto, assorbire rischio e mostrare quanto la cosa sia seria."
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

doc.add_heading("Nome usato dalla gente", 2)
doc.add_paragraph(
    "La chiamano in modi diversi:\n"
    "- la Bestia Cucita;\n"
    "- il Cane dei Morti;\n"
    "- la Cosa del Pozzo;\n"
    "- la Viverna dei Vicoli;\n"
    "- quella roba."
)
doc.add_paragraph("Il governo la chiama semplicemente creatura ostile non identificata, perché ammettere altro causerebbe panico.")

doc.add_heading("Aspetto", 2)
doc.add_paragraph(
    "La creatura ha la massa di una grossa bestia da tiro, ma non la forma. Il corpo sembra costruito con pezzi che non si sono mai appartenuti: "
    "costole troppo larghe, zampe piegate al contrario, una coda ossea che si trascina sul selciato, lembi di pelle cuciti male e una testa che ricorda "
    "vagamente quella di una viverna, ma senza la pulizia naturale di un predatore. Ogni movimento fa tirare punti metallici e carne morta. "
    "Quando respira, non sembra inspirare: sembra che qualcosa dentro di lei si sgonfi e si riempia a fatica."
)

doc.add_heading("Tono corretto", 2)
doc.add_paragraph(
    "Non deve sembrare cool. Deve fare schifo. Deve essere pietosa e orrenda insieme. Se i player la uccidono, deve sembrare necessario, ma non glorioso."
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
    "Le guardie servono a:\n"
    "- dare supporto;\n"
    "- aiutare civili;\n"
    "- distrarre la creatura;\n"
    "- morire o ferirsi se i player sbagliano;\n"
    "- permettere al fight di sembrare più grande."
)
doc.add_paragraph(
    "Non devono essere fortissime. Se il fight va male, Tullio può bloccare la creatura per un round sacrificando lo scudo, "
    "Sabina può trascinare via un player caduto, oppure una delle due può venire ferita gravemente per mostrare il rischio."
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
    "Questa fase è importante perché il fight è mortale. Dai ai player possibilità reali di prepararsi."
)

doc.add_heading("Possibili preparazioni", 2)
doc.add_paragraph("Tendere una trappola con carne o sangue – Survival CD 14: la creatura arriva in una zona scelta dai player invece che in un vicolo pessimo.")
doc.add_paragraph("Preparare fuoco o olio – Craft / Alchemy CD 14: crea una zona pericolosa che rallenta la creatura o le infligge danno.")
doc.add_paragraph("Bloccare un vicolo con carri o tavole – Athletics CD 14 o Craft CD 13: riduce la mobilità della creatura o le impedisce di caricare.")
doc.add_paragraph("Mettere civili al sicuro – Diplomacy CD 13: riduce complicazioni durante il fight.")
doc.add_paragraph("Studiare il terreno – Perception CD 13: permette di scegliere un punto con vie di fuga e copertura.")
doc.add_paragraph(
    "Chiedere alle guardie di coordinarsi – Diplomacy CD 12 con Tullio/Sabina: le guardie agiscono meglio; "
    "una tiene linea, l’altra copre con balestra o aiuta feriti."
)

doc.add_heading("Se non preparano nulla", 2)
doc.add_paragraph(
    "Il fight parte in condizioni peggiori:\n"
    "- vicolo stretto;\n"
    "- civili vicini;\n"
    "- poca luce;\n"
    "- creatura con sorpresa parziale;\n"
    "- guardie meno coordinate."
)
doc.add_paragraph("Questo deve essere duro.")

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
    "Party livello 4 + 2 guardie. La creatura è GS 6. Il fight deve essere molto alto/mortale, ma con vie di fuga, vantaggi ambientali e preparazione possibile."
)
doc.add_paragraph(
    "Non usarlo come arena vuota. Il pericolo deve venire da spazio stretto, carica improvvisa, artigli/osso/coda, trascinamento, panico dei civili, "
    "guardie che possono cadere, possibilità di far crollare, bruciare, bloccare o fuggire."
)

doc.add_heading("Profilo meccanico consigliato", 2)
doc.add_paragraph(
    "Costruiscila come creatura circa GS 6. Deve avere danni forti, buona resistenza, ma debolezze leggibili a fuoco, energia positiva/luce sacra e controllo ambientale. "
    "Non deve essere intelligente come un boss tattico: è brutale, istintiva, instabile."
)

doc.add_heading("Capacità suggerite", 2)

doc.add_heading("1. Carica scomposta", 3)
doc.add_paragraph(
    "Se ha linea retta, carica e colpisce forte, ma dopo la carica resta sbilanciata. "
    "Contromisure: bloccare vicolo, farla inciampare, attirarla contro muro/carretto, usare Ready Action."
)

doc.add_heading("2. Trascinamento", 3)
doc.add_paragraph(
    "Può afferrare un bersaglio e trascinarlo di qualche metro. Non usarlo per uccidere istantaneamente. Usalo per creare panico."
)

doc.add_heading("3. Coda ossea", 3)
doc.add_paragraph("Attacco ad area piccola o colpo laterale. Può colpire guardie e player vicini.")

doc.add_heading("4. Carne instabile", 3)
doc.add_paragraph(
    "Quando subisce danno tagliente o contundente forte, perde pezzi, ma non sempre sembra indebolirsi subito."
)
doc.add_paragraph("Medicine CD 15 durante o dopo il fight:")
doc.add_paragraph("Non è un corpo unico. È tenuto insieme da cuciture, chiodi, alchimia e necromanzia.")

doc.add_heading("5. Debolezza al fuoco", 3)
doc.add_paragraph(
    "Non deve essere “muore col fuoco”, ma il fuoco la spaventa e danneggia bene. Fuoco/olio la fa arretrare, può farle perdere un round "
    "se subisce abbastanza fuoco, e non entra volontariamente in una zona incendiata se non costretta."
)

doc.add_heading("6. Reazione alla luce sacra", 3)
doc.add_paragraph(
    "Se qualcuno usa energia positiva, simboli sacri o luce benedetta, la creatura ha una reazione dolorosa ma non viene distrutta automaticamente. "
    "Questo collega a Sarenrae senza farla diventare una quest religiosa."
)

doc.add_heading("Meccanica speciale – Carcasse che si staccano", 2)
doc.add_paragraph(
    "La mostruosità è composta da corpi cuciti insieme. Quando subisce un colpo molto forte o raggiunge certe soglie di danno, "
    "alcune parti si strappano e cadono a terra, ma non restano morte: si rialzano come resti autonomi, tremanti, incompleti."
)

doc.add_heading("Metodo consigliato: soglie di PF", 3)
doc.add_paragraph(
    "- 75% PF: cade 1 carcassa minore.\n"
    "- 50% PF: cadono 2 carcasse minori.\n"
    "- 25% PF: cade 1 carcassa maggiore oppure 2 carcasse minori."
)
doc.add_paragraph(
    "Metodo alternativo: ogni volta che la creatura subisce 15+ danni da un singolo colpo, tira 1d6. Con 1–3 non succede nulla, con 4–5 cade 1 carcassa minore, "
    "con 6 cade 1 carcassa minore e la creatura perde una reazione/azione secondaria per quel round."
)
doc.add_paragraph("Limite importante: massimo 4 carcasse totali durante tutto il fight. Altrimenti il GS esplode.")

doc.add_heading("Carcasse minori", 3)
doc.add_paragraph(
    "Devono essere fastidiose, non veri mostri forti. Bloccano movimento, danno flanking, afferrano caviglie, disturbano caster/ranged e obbligano il party a spendere azioni."
)
doc.add_paragraph(
    "Statisticamente falle come zombie molto deboli o resti rianimati: PF bassi, CA bassa, attacco modesto, movimento lento, vulnerabili a fuoco, energia positiva e danni sacri. "
    "Se ricevono un critico o danno da fuoco consistente, collassano subito."
)

doc.add_heading("Carcassa maggiore", 3)
doc.add_paragraph(
    "Usala solo a 25% PF, se il party regge. Non fa danni enormi, ma prova a immobilizzare e a proteggere involontariamente la creatura principale."
)
doc.add_paragraph(
    "Descrizione: dal fianco della bestia si strappa un corpo quasi intero, cucito a metà con costole non sue. Cade, resta immobile un istante, "
    "poi si solleva sulle mani, senza gambe funzionanti, e inizia a trascinarsi verso di voi."
)

doc.add_heading("Descrizione della prima carcassa", 3)
doc.add_paragraph(
    "Il colpo apre una cucitura enorme. Un torso scivola fuori dalla massa principale, cade sul selciato... poi le dita si piegano contro la pietra. "
    "Non era morto abbastanza."
)

doc.add_heading("Fasi del fight", 2)

doc.add_heading("Fase 1: 100%–75% PF", 3)
doc.add_paragraph(
    "La bestia è intera, pesante, aggressiva. Usa carica, coda e morso. Al 75% PF cade 1 carcassa minore."
)

doc.add_heading("Fase 2: 75%–50% PF", 3)
doc.add_paragraph(
    "La creatura diventa più instabile. Perde fluidi, pezzi, equilibrio. I player capiscono che fuoco e luce sacra funzionano meglio. "
    "Al 50% PF cadono 2 carcasse minori. Se i player hanno preparato fuoco o ostacoli, questo è il momento buono per sfruttarli."
)

doc.add_heading("Fase 3: 50%–25% PF", 3)
doc.add_paragraph(
    "Il fight diventa sporco. La bestia prova a trascinare qualcuno, fuggire o buttarsi verso una zona piena di civili. "
    "A 25% PF cade 1 carcassa maggiore, oppure solo 1 carcassa minore se il party è messo male."
)

doc.add_heading("Fase 4: sotto 25% PF", 3)
doc.add_paragraph(
    "La bestia non combatte più in modo pulito. Si agita, sfonda muri leggeri, trascina pezzi, cerca carne o fuga. "
    "I player possono finirla, lasciarla fuggire ferita, intrappolarla e bruciarla, oppure usare energia sacra per collassare i resti."
)

doc.add_heading("Uso delle guardie nel fight", 2)

doc.add_heading("Tullio", 3)
doc.add_paragraph(
    "Può usare Aid Another, attirare un attacco, dare copertura a un alleato vicino, bloccare una carica una volta rompendo lo scudo, "
    "cadere a terra ma non morire subito."
)
doc.add_paragraph(
    "Momento possibile: Tullio pianta lo scudo a terra e la creatura lo colpisce come un carro. Il legno si spacca. "
    "Lui resta in piedi mezzo secondo, poi cade in ginocchio sputando sangue."
)

doc.add_heading("Sabina", 3)
doc.add_paragraph(
    "Può sparare con balestra, aiutare civili, stabilizzare un ferito, gridare avvisi, trascinare via un player incosciente una volta, se ci sta narrativamente."
)
doc.add_paragraph(
    "Momento possibile: Sabina non mira alla testa. Mira ai punti cuciti. Quando il quadrello entra nella carne, qualcosa si strappa "
    "e la creatura urla con più di una voce."
)

doc.add_heading("Vie di fuga e soluzioni ambientali", 2)
doc.add_paragraph(
    "Queste devono essere chiare. Il fight è mortale, quindi i player devono capire che possono vincere anche usando la città."
)
doc.add_paragraph(
    "Far crollare una tettoia – Athletics CD 15 o attacco mirato: la creatura resta bloccata o rallentata per 1–2 round.\n"
    "Attirarla in un vicolo stretto – Knowledge Local CD 13 o Perception CD 14: riduce i suoi attacchi laterali, ma aumenta rischio di blocco.\n"
    "Incendiare olio o rifiuti – Alchemy / Survival CD 14: crea barriera temporanea.\n"
    "Usare un carro come ostacolo – Athletics CD 14: blocca carica o forza la creatura a sprecare round.\n"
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
    "- Una guardia cade sotto una tettoia instabile mentre la creatura carica."
)
doc.add_paragraph(
    "Azioni possibili:\n"
    "- Heal/Medicine CD 14 per stabilizzare.\n"
    "- Athletics CD 15 per trascinarla fuori portata.\n"
    "- Attacco mirato o magia per forzare la creatura a mollare.\n"
    "- Diplomacy/Intimidation non serve sulla creatura, ma può coordinare civili o l’altra guardia."
)
doc.add_paragraph(
    "Se i player salvano una guardia che sarebbe morta, il governo può pagare extra nella fase finale, e la guardia sopravvissuta può testimoniare a loro favore."
)

doc.add_heading("Fase 7 – Dopo il fight e drop grezzi", 1)

doc.add_heading("Se la creatura muore", 2)
doc.add_paragraph(
    "Quando cade, non cade come un animale. Cede a pezzi. Una zampa smette prima, poi la schiena si piega, poi la testa batte contro la pietra con un suono troppo umano. "
    "Per qualche secondo continua a respirare, o qualcosa dentro di lei continua a farlo. Poi le cuciture mollano e l’odore vi raggiunge tutto insieme."
)

doc.add_heading("Se i player la mettono in fuga", 2)
doc.add_paragraph(
    "Va bene. È una quest di abbattimento, quindi il governo paga meno o chiede prova. Ma narrativamente è accettabile se il fight era troppo pericoloso."
)
doc.add_paragraph(
    "Possibili conseguenze:\n"
    "- la creatura torna il giorno 14 se affrontata il 13;\n"
    "- se è già giorno 14, viene trovata morta o quasi morta vicino alla cappella/ossario, creando ponte verso giorno 16;\n"
    "- il governo riduce la paga ma riconosce il rischio."
)

doc.add_heading("Drop grezzi della mostruosità", 2)
doc.add_paragraph(
    "I drop non devono essere oggetti già perfetti dentro il mostro. Devono essere materiali mostruosi, poi governo, Borin, un alchimista o il tempio potranno convertirli "
    "in oggetti utili. Questo rende il loot narrativo e credibile."
)

doc.add_heading("1. Placca sternale con frammento funebre", 3)
doc.add_paragraph(
    "Una placca ossea o metallica incastrata nel petto della creatura, sporca di calce e carne morta. Ha un frammento di simbolo funebre o una vecchia incisione consumata."
)
doc.add_paragraph(
    "Uso possibile: se purificata dal tempio o lavorata da un artigiano, può diventare un Sigillo solare da scudo per il paladino."
)
doc.add_paragraph(
    "Effetto consigliato dopo rifinitura: 1 volta al giorno, il paladino può far brillare il sigillo. Per 1 minuto ottiene +1 ai TS contro paura e effetti di non morte, "
    "oppure concede +1 morale contro paura agli alleati entro 3 metri per 1 round/livello."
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
doc.add_paragraph(
    "Effetto consigliato dopo rifinitura: 1 volta al giorno, quando lancia un incantesimo che infligge fuoco o luce, aggiunge un piccolo bonus al danno "
    "oppure aumenta di +1 la CD contro creature non morte o innaturali per quell’incantesimo. In alternativa, produce luce come light 1 volta al giorno."
)

doc.add_heading("3. Aculeo osseo instabile", 3)
doc.add_paragraph(
    "Una spina della coda o un frammento d’osso nero, lungo e sottile, con venature scure come fili intrappolati."
)
doc.add_paragraph(
    "Uso possibile: Borin o un artigiano può trasformarlo in Ago d’osso nero per il ladro/stregone, oppure in 3 punte speciali per frecce o quadrelli."
)
doc.add_paragraph(
    "Effetto consigliato dopo rifinitura: 1 volta al giorno, dopo un colpo riuscito, infligge +1d4 danni alchemici/necrotici instabili. "
    "Contro creature rianimate, cucite o assemblate, il danno rappresenta disturbo delle cuciture necromantiche."
)

doc.add_heading("4. Filo chirurgico nero", 3)
doc.add_paragraph(
    "Filo metallico o cerato trovato tra le cuciture della creatura. È abbastanza resistente da aver tenuto insieme carne morta e osso sotto stress impossibile."
)
doc.add_paragraph(
    "Uso possibile: se ripulito e lavorato, può diventare parte della Fibula del comando cittadino per il bardo/guerriero, o rinforzo per uno strumento/elsa/armatura leggera."
)
doc.add_paragraph(
    "Effetto consigliato dopo rifinitura: 1 volta al giorno, il bardo/guerriero può dare un ordine breve a un alleato entro 9 metri. "
    "L’alleato ottiene +1 al prossimo tiro per colpire, prova di abilità fisica o TS contro paura entro 1 round. "
    "Se usa ispirazione bardica, una volta al giorno può estendere un bonus minore a un alleato aggiuntivo."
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
    "- Paladino: Placca sternale con frammento funebre → Sigillo solare da scudo.\n"
    "- Stregone: Ghiandola necrotica calda → Anello di vetro caldo / reagente arcano.\n"
    "- Ladro/Stregone: Aculeo osseo instabile → Ago d’osso nero o punte speciali.\n"
    "- Bardo/Guerriero: Filo chirurgico nero → Fibula del comando cittadino o rinforzo tattico.\n"
    "- Party/ruolo sociale: Targhetta funebre → favore futuro nei bassifondi."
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

doc.add_heading("Esito A – Creatura uccisa, entrambe le guardie vive", 2)
doc.add_paragraph(
    "Successo pieno. Il governo paga bene, i bassifondi respirano, i player ottengono prove forti sugli esperimenti e materiali grezzi da rifinire."
)

doc.add_heading("Esito B – Creatura uccisa, una guardia salvata da morte certa", 2)
doc.add_paragraph(
    "Successo eccellente. Il governo può pagare extra o offrire lavorazione gratuita di un drop. La guardia sopravvissuta diventa possibile contatto."
)

doc.add_heading("Esito C – Creatura uccisa, una guardia morta", 2)
doc.add_paragraph(
    "Successo amaro. Il governo paga, ma può provare a ridurre la somma. L’altra guardia può testimoniare a favore dei player se il comportamento è stato corretto."
)

doc.add_heading("Esito D – Creatura scacciata", 2)
doc.add_paragraph(
    "Successo parziale. Il governo paga meno. Se è giorno 13, la creatura può tornare il giorno 14. Se è giorno 14, può essere trovata morta o recuperata da altri."
)

doc.add_heading("Esito E – Player fuggono", 2)
doc.add_paragraph(
    "Non è fallimento totale se il fight era ingestibile. Nessuna paga piena, guardie forse ferite o morte, governo irritato, paura nei bassifondi in aumento."
)

doc.add_heading("Esito F – Player ignorano la quest fino a fine giorno 14", 2)
doc.add_paragraph(
    "La creatura viene abbattuta da altri con molte perdite, oppure sparisce. Meno informazioni sulla sottotrama, più morti nei bassifondi, "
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
    ("Carcasse che si staccano", "osservabile", "corpi nella bestia", "la creatura è composta da cadaveri"),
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
    "Questa quest deve far capire che la sottotrama necromantica è pericolosa anche fuori dalla cappella. Il mostro non è lì per dare XP: "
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
    "Non rendere la creatura malvagia in senso classico. È aggressiva, affamata e instabile, ma soprattutto è sbagliata. "
    "Ucciderla deve sembrare anche un atto di misericordia."
)
doc.add_paragraph(
    "Le guardie sono importanti. Se sopravvivono, umanizzano il governo. Se muoiono, mostrano che anche le istituzioni sono impreparate davanti agli orrori che la città sta producendo."
)
doc.add_paragraph(
    "L’ultima fase di contrattazione serve a chiudere con il tono giusto: dopo l’orrore, la burocrazia. Il governo può essere utile, ma resta freddo, contabile e interessato alla gestione pubblica del problema."
)

doc.add_paragraph("Feeling finale:")
doc.add_paragraph(
    "\"Non era una bestia dei bassifondi. Era qualcosa che qualcuno aveva costruito, poi abbandonato a mangiare la città che l’aveva ignorata.\""
)

doc.save("Day13_14_Bestia_nei_bassifondi.docx")
print("Documento creato: Day13_14_Bestia_nei_bassifondi.docx")