from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 11 – Quest secondaria: Corpi mancanti dalle fosse comuni", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è la seconda tappa della sottotrama di Vaeltharuun. A differenza della quest del giorno 7, "
    "qui il soprannaturale diventa reale: i cadaveri si muovono, le fosse comuni sono state violate, e la cappella vecchia non è più solo un luogo triste. "
    "Però non deve ancora essere la quest finale del necromante. I player devono capire che qualcuno sta usando corpi per esperimenti, "
    "ma non devono ancora avere tutto il quadro emotivo su Serena, Vaeltharuun e i quattro sacrifici volontari."
)

doc.add_paragraph(
    "Nota di bilanciamento: il party dovrebbe essere circa livello 4. Il fight iniziale contro i non morti può quindi essere medio/alto, "
    "ma non deve essere il vero boss della sottotrama. Deve spaventare, consumare risorse e cambiare il tono, non chiudere la storia."
)

doc.add_paragraph(
    "Il piccolo indizio del culto serve a creare confusione: i player devono poter pensare che i simboli di Diego, il culto e il proto-lich siano collegati. "
    "In realtà non lo sono direttamente. Il culto sta solo approfittando della cappella, dei cadaveri e della confusione per lasciare un piccolo segno o osservare il luogo."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Fosse comuni disturbate – aiuto richiesto")
doc.add_paragraph(
    "Nelle fosse comuni dei bassifondi alcuni corpi risultano spostati, rovinati o mancanti. "
    "Si cercano persone affidabili per assistere il custode e verificare se si tratta di animali, ladri o vandali. Discrezione richiesta."
)
doc.add_paragraph("Postata da: Orenzio, custode delle fosse comuni.")
doc.add_paragraph("Pagamento: medio-basso.")
doc.add_paragraph("Durata: 4–5 ore.")
doc.add_paragraph("Tono: lugubre, sporco, investigativo, con primo fight soprannaturale.")

doc.add_heading("Premessa reale per il DM", 1)
doc.add_paragraph(
    "Vaeltharuun sta recuperando parti di cadaveri per perfezionare i suoi esperimenti di ricostruzione del corpo umano. "
    "Non cerca oro, gioielli o vendetta: cerca compatibilità, tessuti conservabili, organi non troppo degradati e corpi recenti. "
    "Alcuni esperimenti falliti sono stati riportati o abbandonati vicino alla cappella, e parte della necromanzia residua ha animato resti incompleti."
)
doc.add_paragraph(
    "Il culto non c’entra con questi esperimenti, ma qualcuno legato al culto ha lasciato un piccolo segno vicino a un punto d’accesso secondario, "
    "forse per marcare un luogo utile, forse solo per osservare il caos. Deve sembrare una prova che collega tutto al necromante, anche se è una falsa associazione."
)

doc.add_heading("Fase 1 – Incontro alle fosse comuni", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Le fosse comuni sono ai margini dei bassifondi, dove la città smette di fingere dignità. Non c’è marmo, non ci sono lapidi vere, "
    "solo terra smossa, croci povere, corde, pale, calce, teli sporchi e odore di fumo umido."
)

doc.add_heading("Descrizione da leggere", 2)
doc.add_paragraph(
    "L’odore arriva prima del luogo. Terra bagnata, calce, cenere, carne vecchia coperta male. Le fosse non sono tombe: sono spazio risparmiato. "
    "Alcune croci sono dritte, altre piegate, altre solo pezzi di legno piantati nel fango. Il custode vi aspetta con una pala in mano "
    "e l’aria di chi non dorme da due notti."
)

doc.add_heading("NPC – Orenzio, custode delle fosse", 2)
doc.add_paragraph("Uomo sui cinquant’anni, magro, stanco, pragmatico. Non è un codardo, ma non vuole essere coinvolto in qualcosa più grande di lui.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Io seppellisco poveri, non misteri.\"")
doc.add_paragraph("\"All’inizio pensavo fossero cani. Poi ho visto che i cani non richiudono la terra dietro di sé.\"")
doc.add_paragraph("\"Non voglio sapere chi ruba ai morti. Voglio solo che smetta.\"")

doc.add_paragraph("Se i player chiedono perché non abbia chiamato subito le guardie:")
doc.add_paragraph("\"Le guardie vengono quando manca l’oro. Qui manca gente che non aveva nemmeno scarpe.\"")

doc.add_heading("Cosa sa Orenzio", 2)
doc.add_paragraph(
    "- Alcune fosse sono state aperte e richiuse male.\n"
    "- Non sono spariti tutti i corpi: solo alcuni.\n"
    "- Non sono stati rubati oggetti di valore.\n"
    "- Una notte ha visto una carretta coperta muoversi verso il quartiere medio-basso.\n"
    "- Non ha seguito: “Ho un mestiere brutto, non stupido.”"
)

doc.add_heading("Fase 2 – Indagine alle fosse", 1)

doc.add_heading("Obiettivo", 2)
doc.add_paragraph(
    "I player devono capire che non sono animali e non sono ladri comuni. Qualcuno seleziona cadaveri o parti di cadaveri con criterio."
)

doc.add_heading("Indizi", 2)

doc.add_heading("1. Fossa aperta e richiusa", 3)
doc.add_paragraph("Perception CD 12:")
doc.add_paragraph("Una delle fosse sembra richiusa in fretta. La terra è più morbida e meno compatta.")
doc.add_paragraph("Survival CD 14:")
doc.add_paragraph("Non è stata scavata da animali. I segni sono troppo regolari.")
doc.add_paragraph("Interpretazione: qualcuno ha lavorato con strumenti.")

doc.add_heading("2. Nessun furto di oggetti", 3)
doc.add_paragraph("Investigation CD 12:")
doc.add_paragraph("I pochi oggetti rimasti ai morti — fibbie rotte, amuleti poveri, bottoni, pezzi di stoffa — sono ancora lì.")
doc.add_paragraph("Interpretazione: non è saccheggio.")

doc.add_heading("3. Corpi selezionati", 3)
doc.add_paragraph("Heal / Medicine CD 15:")
doc.add_paragraph("I corpi mancanti sembrano essere tra quelli più recenti o meno degradati.")
doc.add_paragraph("Con CD 18:")
doc.add_paragraph("Alcuni resti sono stati manipolati con una precisione inquietante. Non macellati. Selezionati.")

doc.add_heading("4. Tracce di ruote strette", 3)
doc.add_paragraph("Survival CD 14:")
doc.add_paragraph("Trovate tracce di una piccola carretta, stretta, probabilmente coperta o leggera.")
doc.add_paragraph("Knowledge Local CD 15:")
doc.add_paragraph("Una carretta del genere passerebbe facilmente nei vicoli tra bassifondi e cappella vecchia.")

doc.add_heading("5. Residui di filo e metallo sottile", 3)
doc.add_paragraph("Perception CD 16:")
doc.add_paragraph("Tra la terra trovate un frammento di filo sottile, quasi chirurgico, sporco di fango.")
doc.add_paragraph("Craft / Medicine CD 16:")
doc.add_paragraph("Non è filo da vestiti comuni. Potrebbe essere usato per cuciture fini o lavori anatomici.")

doc.add_heading("6. Odore di conservanti", 3)
doc.add_paragraph("Perception CD 14:")
doc.add_paragraph("Sotto l’odore della fossa, sentite qualcosa di acre, simile ad alcool, erbe forti e sale.")
doc.add_paragraph("Medicine / Alchemy CD 15:")
doc.add_paragraph("Ricorda preparati usati per rallentare putrefazione o pulire strumenti.")

doc.add_heading("Piccole trappole e pericoli alle fosse", 2)
doc.add_paragraph(
    "Queste trappole non sono da dungeon. Devono sembrare protezioni improvvisate, pericoli naturali o gesti disperati di famiglie che non vogliono "
    "che qualcuno tocchi i cadaveri dei loro cari. Servono a far usare Perception, Disable Device, Reflex e buon senso."
)

doc.add_heading("Trappola 1 – Campanelli sotto la terra", 3)
doc.add_paragraph(
    "Alcune famiglie hanno legato piccoli pezzi di metallo e campanelli rotti a fili sottili vicino a una fossa recente, così da sentire se qualcuno prova ad aprirla."
)
doc.add_paragraph("Perception CD 14: notano un filo sporco di fango teso tra due croci povere.")
doc.add_paragraph("Disable Device CD 13: disinnescano i fili senza far rumore.")
doc.add_paragraph("Fallimento: i campanelli suonano. Arrivano parenti spaventati o arrabbiati, non guardie.")
doc.add_paragraph("Dialogo di una donna accorsa:")
doc.add_paragraph("\"Non toccategli la fossa. Da vivo non aveva niente. Da morto almeno lasciategli la terra.\"")

doc.add_heading("Trappola 2 – Fossa instabile", 3)
doc.add_paragraph(
    "La pioggia e gli scavi recenti hanno reso instabile un bordo della fossa. Non è una trappola volontaria, ma è pericolosa."
)
doc.add_paragraph("Perception CD 13: notano la terra cedere leggermente sotto il peso.")
doc.add_paragraph("Reflex CD 14: evitano di scivolare dentro la fossa.")
doc.add_paragraph("Fallimento: cadono parzialmente, prendono danno leggero e si sporcano di calce e fango; la scena deve essere disgustosa, non letale.")

doc.add_heading("Trappola 3 – Chiodi e cocci sotto il telo", 3)
doc.add_paragraph(
    "Qualcuno ha coperto con un telo vecchio una piccola zona piena di chiodi storti, cocci e ferraglia, per scoraggiare ladri o animali."
)
doc.add_paragraph("Perception CD 12: il telo non poggia in modo naturale.")
doc.add_paragraph("Investigation CD 13: capiscono che sotto ci sono ferri e cocci.")
doc.add_paragraph("Disable Device CD 12: rimuovono il telo senza ferirsi.")
doc.add_paragraph("Fallimento: piccola ferita; se vuoi, richiedi Heal/Medicine CD 12 per pulire bene ed evitare infezione narrativa.")

doc.add_heading("Rumore casuale senza significato", 2)
doc.add_paragraph(
    "- Una pala cade da sola perché era appoggiata male.\n"
    "- Un corvo gracchia tre volte da un muro.\n"
    "- Un pezzo di stoffa rossa spunta dal fango: è solo una vecchia fascia.\n"
    "- Una candela votiva spenta è mezza sepolta nella terra.\n"
    "- Un ratto trascina via un pezzo di pane ammuffito.\n"
    "- Una croce povera ha due chiodi storti che sembrano occhi: non significano nulla."
)

doc.add_heading("Fase 3 – Pista verso la cappella vecchia", 1)

doc.add_paragraph(
    "Dopo abbastanza indizi, Orenzio o le tracce portano i player verso la cappella introdotta nel giorno 7."
)

doc.add_heading("Come arrivano alla cappella", 2)
doc.add_paragraph(
    "Possibili strade:\n"
    "- seguono le tracce di ruote;\n"
    "- interrogano Orenzio;\n"
    "- parlano con Rugo/Mila, se conosciuti dal giorno 7;\n"
    "- chiedono nei bassifondi;\n"
    "- riconoscono l’odore di conservanti già sentito nella cappella."
)

doc.add_heading("Testimone opzionale – Rugo", 2)
doc.add_paragraph("Se i player lo hanno trattato bene nel giorno 7, Rugo può apparire.")
doc.add_paragraph("\"L’uomo elegante è tornato. Non di giorno. E stavolta non aveva fiori.\"")
doc.add_paragraph("Se gli chiedono cosa aveva:")
doc.add_paragraph("\"Una carretta. Coperta. E due uomini che non sembravano servi, più gente che non voleva farsi vedere.\"")
doc.add_paragraph("Non sa altro e non vuole entrare nella cappella.")

doc.add_heading("Testimone alternativo – Lavandaia", 2)
doc.add_paragraph("Se non hanno rapporto con Rugo:")
doc.add_paragraph(
    "\"Di notte ho sentito ruote. Non grosse. Quelle piccole, da vicolo. Andavano verso la cappella vecchia. "
    "Ho chiuso la finestra. Non sono nata ieri.\""
)

doc.add_heading("Fase 4 – Ritorno alla cappella", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "La cappella è più inquietante rispetto al giorno 7, ma non deve ancora sembrare un dungeon completo. La porta è socchiusa o chiusa male. "
    "Dentro non ci sono fedeli. L’aria è più fredda, non magicamente gelida: semplicemente sbagliata."
)

doc.add_heading("Descrizione da leggere", 2)
doc.add_paragraph(
    "La cappella vecchia sembra più piccola di come la ricordavate. La pietra scura trattiene l’umidità, e il sole scolpito sopra la porta "
    "appare quasi consumato dalla polvere. Dentro, le panche sono ancora al loro posto, ma qualcosa nell’ordine della stanza è cambiato. "
    "Non abbastanza da gridare pericolo. Abbastanza da farvi abbassare la voce."
)

doc.add_heading("Piccolo indizio del culto, molto ambiguo", 2)
doc.add_paragraph(
    "Vicino alla soglia laterale o dietro una panca, c’è un simbolo a carboncino quasi cancellato: una piccola bilancia, ma tracciata male, "
    "con un piatto leggermente più scuro dell’altro."
)
doc.add_paragraph("Perception CD 17:")
doc.add_paragraph("Notate un segno a carboncino sul legno basso di una panca o vicino alla soglia laterale.")
doc.add_paragraph("Investigation CD 19:")
doc.add_paragraph(
    "Sembra una bilancia molto rozza, simile per forma ad alcuni marchi mercantili visti in città. Un lato è più marcato, più scuro."
)
doc.add_paragraph("Religion / Occult CD 20:")
doc.add_paragraph(
    "Non riconoscete una simbologia chiara. Potrebbe richiamare giudizio, commercio, equilibrio, colpa o semplice scarabocchio rituale."
)
doc.add_paragraph(
    "Non dire culto. Non dire notte e giorno. Non dire Rovagug. Questo segno deve far pensare: forse questi simboli erano roba del necromante. "
    "È una falsa associazione utile."
)

doc.add_heading("Piccole trappole e pericoli nella cappella", 2)
doc.add_paragraph(
    "La cappella non è un dungeon organizzato, ma ora è stata usata come deposito temporaneo e luogo di transito. "
    "Alcune protezioni sono volontarie, altre sono solo conseguenze di incuria, fretta e corpi trascinati."
)

doc.add_heading("Trappola 1 – Filo con cocci dietro la porta laterale", 3)
doc.add_paragraph(
    "Qualcuno ha teso un filo basso dietro la porta laterale, legato a una piccola fila di cocci e metallo. Non serve a uccidere: serve a fare rumore."
)
doc.add_paragraph("Perception CD 15: vedono il filo prima di attraversare.")
doc.add_paragraph("Disable Device CD 14: lo disinnescano senza rumore.")
doc.add_paragraph("Fallimento: i cocci cadono e fanno rumore. Questo può anticipare l’attivazione dei non morti o attirare curiosi fuori dalla cappella.")

doc.add_heading("Trappola 2 – Tavola marcia nella sacrestia", 3)
doc.add_paragraph(
    "Il pavimento della sacrestia è umido. Una tavola marcia cede sotto il peso."
)
doc.add_paragraph("Perception CD 13: notano la tavola gonfia e scura.")
doc.add_paragraph("Reflex CD 14: evitano di sprofondare con una gamba.")
doc.add_paragraph("Fallimento: il personaggio resta incastrato fino a liberarsi con Strength CD 12 o aiuto; durante il fight potrebbe partire in posizione svantaggiata.")

doc.add_heading("Trappola 3 – Ago sporco nel telo funebre", 3)
doc.add_paragraph(
    "Un telo usato per coprire resti è stato fissato con un ago lungo e sporco, quasi invisibile nel tessuto. "
    "Potrebbe essere stato lasciato da chi ricuceva i corpi, oppure da qualcuno che voleva impedire ai curiosi di toccare."
)
doc.add_paragraph("Perception CD 16: notano l’ago prima di afferrare il telo.")
doc.add_paragraph("Sleight of Hand / Disable Device CD 13: lo rimuovono senza ferirsi.")
doc.add_paragraph("Fallimento: puntura leggera. Heal/Medicine CD 13 per pulirla; se ignorata, può dare penalità narrativa per nausea o infezione leggera più avanti.")

doc.add_heading("Rumore casuale senza significato dentro la cappella", 2)
doc.add_paragraph(
    "- Una candela vecchia cade quando aprono la porta.\n"
    "- Un gatto scappa da sotto l’altare.\n"
    "- Una panca scricchiola anche se nessuno la tocca.\n"
    "- Una goccia cade dal tetto in una ciotola rotta.\n"
    "- C’è un vecchio dado d’osso sotto una panca: non è rituale, è roba persa da qualcuno.\n"
    "- Una macchia d’umidità sembra una faccia solo se la guardi troppo."
)

doc.add_heading("Fase 5 – Fight appena entrano", 1)

doc.add_heading("Innesco", 2)
doc.add_paragraph(
    "Appena i player entrano nella navata e si avvicinano all’altare o alla sacrestia, alcuni corpi nascosti dietro panche, teli o nella sacrestia si muovono. "
    "Non devono sembrare scheletri puliti o zombie standard. Sono esperimenti falliti: resti ricuciti male, cadaveri incompleti, corpi che si muovono "
    "come se non capissero come essere vivi."
)

doc.add_heading("Descrizione da leggere", 2)
doc.add_paragraph(
    "All’inizio sembra il rumore del legno che si assesta. Poi una mano scivola da sotto un telo. Poi un piede nudo gratta il pavimento. "
    "Dai lati della navata si sollevano corpi che non dovrebbero avere abbastanza forza per alzarsi. Non vi guardano con odio. "
    "Peggio: vi guardano senza sapere cosa stanno guardando."
)

doc.add_heading("Nemici consigliati per party livello 4", 2)
doc.add_paragraph(
    "Opzione medio/alta consigliata:\n"
    "- 4 resti rianimati deboli;\n"
    "- 1 resto cucito più robusto;\n"
    "- 1 effetto ambientale leggero: panche strette, pavimento instabile, luce scarsa."
)
doc.add_paragraph(
    "Alternativa più semplice:\n"
    "- 5 zombie deboli reskinnati come esperimenti falliti;\n"
    "- uno ha un tentativo di grab/blocco, ma danni bassi."
)
doc.add_paragraph(
    "Alternativa più dura:\n"
    "- 3 resti rianimati;\n"
    "- 2 resti cuciti robusti;\n"
    "- trappole della cappella ancora attive.\n"
    "Usala solo se il party è fresco e gioca bene."
)

doc.add_heading("Tono del fight", 2)
doc.add_paragraph(
    "Non deve essere “uccidi gli zombie, loot”. Deve essere disturbante. I non morti sono pericolosi, ma patetici. "
    "Alcuni hanno pezzi di vestiti poveri, mani da lavoratore, benda funebre, tracce di calce delle fosse."
)

doc.add_heading("Dettagli durante il fight", 2)
doc.add_paragraph(
    "- Uno dei non morti ha ancora una targhetta funebre legata al polso.\n"
    "- Uno cammina storto perché una gamba è più lunga dell’altra.\n"
    "- Uno non attacca subito: batte la testa contro una panca finché qualcuno si avvicina.\n"
    "- Uno emette solo un suono secco, come aria intrappolata.\n"
    "- Uno resta impigliato in un filo con cocci e trascina vetro sul pavimento mentre avanza."
)

doc.add_heading("Prove durante il fight", 2)
doc.add_paragraph("Religion CD 13: sono non morti, ma non sembrano creati con un rito pulito o stabile.")
doc.add_paragraph("Medicine CD 15: alcuni corpi sono stati ricuciti o assemblati dopo la morte.")
doc.add_paragraph("Perception CD 15: non cercano di proteggere un luogo. Sembrano lasciati lì, forse scartati.")
doc.add_paragraph("Sense Motive non applicabile: non hanno intenzioni leggibili.")

doc.add_heading("Esito del fight", 2)
doc.add_paragraph(
    "Dopo il fight, la cappella resta silenziosa. Non arriva Vaeltharuun. Non arriva nessun cultista. Non arriva nessun boss. "
    "Questa è una traccia, non la conclusione."
)

doc.add_heading("Fase 6 – Dopo il fight: cosa trovano", 1)

doc.add_heading("1. Sacrestia usata come deposito temporaneo", 2)
doc.add_paragraph("Investigation CD 12:")
doc.add_paragraph("La sacrestia non è solo sporca. È stata usata di recente: teli, corde, contenitori vuoti, calce, erbe secche.")

doc.add_heading("2. Strumenti non religiosi", 2)
doc.add_paragraph("Medicine / Craft CD 15:")
doc.add_paragraph("Alcuni strumenti sembrano più vicini a strumenti chirurgici o da imbalsamazione che ad arnesi da chiesa.")

doc.add_heading("3. Segni di trasporto", 2)
doc.add_paragraph("Survival / Investigation CD 14:")
doc.add_paragraph("Qualcosa è stato trascinato dalla sacrestia verso l’altare.")

doc.add_heading("4. Altare mosso", 2)
doc.add_paragraph("Investigation CD 16:")
doc.add_paragraph("I graffi sotto l’altare, già forse visibili nel giorno 7, sono più chiari. L’altare è stato spostato di recente.")
doc.add_paragraph("Strength CD 18 o meccanismo con Disable Device CD 17:")
doc.add_paragraph("Possono spostarlo quanto basta per vedere che sotto c’è una botola o una lastra antica.")

doc.add_paragraph(
    "Importante: qui puoi far vedere la botola, ma non necessariamente farli entrare nel laboratorio finale."
)

doc.add_heading("Gestire la botola", 2)
doc.add_paragraph(
    "Per evitare che la quest del giorno 16 venga anticipata troppo, la botola può:\n"
    "- essere bloccata da dentro;\n"
    "- aprirsi su un passaggio crollato;\n"
    "- mostrare solo scale che scendono, ma un crollo impedisce oltre;\n"
    "- emanare gas nauseante, rendendo impossibile entrare ora senza preparazione;\n"
    "- richiedere una chiave o un contrappeso mancante."
)
doc.add_paragraph("Non dire “non potete”. Dai una ragione fisica.")
doc.add_paragraph("Esempio:")
doc.add_paragraph(
    "La lastra si apre di pochi palmi. Da sotto arriva aria fredda e odore di alcool, calce e carne vecchia. "
    "Poi la pietra si blocca contro qualcosa dall’altra parte. Non è chiusa a chiave: è ostruita."
)

doc.add_heading("5. Frammento di appunto", 2)
doc.add_paragraph("Perception CD 15:")
doc.add_paragraph("Trovano un pezzo di carta sporco, nascosto tra cera e polvere.")
doc.add_paragraph("Testo leggibile:")
doc.add_paragraph("\"...non basta il corpo...\"")
doc.add_paragraph("\"...la memoria non resta...\"")
doc.add_paragraph("\"...Serena...\"")
doc.add_paragraph(
    "Questo è il primo indizio forte che il lavoro non è solo creare non morti. Ma non spiega tutto."
)

doc.add_heading("Fase 7 – Possibili complicazioni", 1)

doc.add_heading("Se fanno troppo rumore", 2)
doc.add_paragraph("Arrivano due guardie del quartiere o curiosi. Vedono cadaveri a terra e player armati.")
doc.add_paragraph("Guardia:")
doc.add_paragraph("\"Che avete fatto qui?\"")
doc.add_paragraph("I player devono spiegare rapidamente.")
doc.add_paragraph("Diplomacy CD 15: convincono le guardie che si sono difesi.")
doc.add_paragraph("Intimidation CD 14: le guardie arretrano, ma poi riferiscono.")
doc.add_paragraph("Bluff CD 16: possono coprire parte della scena, ma è rischioso.")

doc.add_heading("Se chiamano Madre Elenia", 2)
doc.add_paragraph("Madre Elenia è sconvolta.")
doc.add_paragraph("\"No. Non qui. Non in questo posto.\"")
doc.add_paragraph("Se vede i non morti:")
doc.add_paragraph("\"Che cosa è stato fatto ai poveri che nemmeno da morti vengono lasciati in pace?\"")
doc.add_paragraph("Può confermare che Serena Valeria era legata alla cappella, ma non sa di Vaeltharuun.")

doc.add_heading("Se cercano Vaeltharuun subito", 2)
doc.add_paragraph("Non lo trovano. Questa è importante. Non perché plot armor, ma perché lui non è lì.")
doc.add_paragraph(
    "Tracce utili:\n"
    "- fiori freschi spariti o sostituiti;\n"
    "- una carretta passata da poco;\n"
    "- odore che prosegue verso un vicolo e poi si perde;\n"
    "- qualcuno ha ripulito in fretta ma non abbastanza."
)

doc.add_heading("Fase 8 – Chiusura", 1)

doc.add_heading("Da Orenzio", 2)
doc.add_paragraph("Se tornano da Orenzio e raccontano tutto, lui è terrorizzato ma non sorpreso quanto dovrebbe.")
doc.add_paragraph("\"Lo sapevo che non erano cani. Speravo fossero cani.\"")
doc.add_paragraph("Se i player gli parlano della cappella:")
doc.add_paragraph("\"Allora i morti poveri finiscono pure nei posti sacri adesso. Bene. Ottimo. Roma migliora ogni giorno.\"")

doc.add_heading("Ricompensa", 2)
doc.add_paragraph(
    "Orenzio paga se i player:\n"
    "- verificano che non sono animali;\n"
    "- recuperano prove;\n"
    "- impediscono altri furti immediati;\n"
    "- riportano informazioni utili."
)
doc.add_paragraph("Se distruggono i non morti ma non spiegano nulla, paga comunque, ma con paura.")

doc.add_heading("Effetto futuro", 2)
doc.add_paragraph(
    "- La cappella diventa luogo sospetto.\n"
    "- Serena Valeria torna a essere un nome importante.\n"
    "- Vaeltharuun resta invisibile.\n"
    "- Il simbolo della bilancia può far pensare che anche i segni visti da Diego siano parte di questa storia.\n"
    "- I player hanno una ragione forte per tornare nel giorno 16."
)

doc.add_heading("Esiti", 1)

doc.add_heading("Successo pieno", 2)
doc.add_paragraph(
    "I player scoprono che le fosse sono state violate, seguono la pista alla cappella, sconfiggono i non morti e trovano il frammento con Serena."
)
doc.add_paragraph(
    "Effetto:\n"
    "- capiscono che c’è un necromante o alchimista dei cadaveri;\n"
    "- collegano cappella e fosse;\n"
    "- forse collegano erroneamente il simbolo cultuale al necromante."
)

doc.add_heading("Successo parziale", 2)
doc.add_paragraph("Scoprono le fosse e magari la cappella, ma non trovano botola o appunto.")
doc.add_paragraph(
    "Effetto:\n"
    "- sanno che qualcosa usa cadaveri;\n"
    "- meno informazioni su Serena;\n"
    "- la quest 16 resta più misteriosa."
)

doc.add_heading("Fallimento", 2)
doc.add_paragraph("Non seguono la pista o vengono cacciati.")
doc.add_paragraph(
    "Effetto:\n"
    "- altri corpi spariscono;\n"
    "- Orenzio diventa più spaventato;\n"
    "- il giorno 16 sarà più grave."
)

doc.add_heading("Fallimento violento/sociale", 2)
doc.add_paragraph("Se i player vengono accusati di aver profanato la cappella o maltrattano Madre Elenia/Orenzio:")
doc.add_paragraph(
    "Effetto:\n"
    "- il quartiere non si fida;\n"
    "- la chiesa potrebbe intervenire;\n"
    "- Vaeltharuun ha più tempo per ripulire tracce."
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
    ("Fosse aperte e richiuse", "12–14", "vandali o ladri", "recupero mirato di corpi"),
    ("Nessun oggetto rubato", "12", "non saccheggio", "interesse anatomico"),
    ("Corpi selezionati", "15–18", "macabro", "esperimenti sulla conservazione"),
    ("Filo chirurgico", "16", "oggetto strano", "corpi ricuciti"),
    ("Odore di conservanti", "14–15", "medicina", "laboratorio necromantico"),
    ("Carretta verso cappella", "14–15", "trasporto notturno", "collegamento alla cappella"),
    ("Campanelli sotto la terra", "13–14", "trappola povera", "famiglie proteggono i morti"),
    ("Fossa instabile", "13–14", "terreno pericoloso", "scavi recenti e incuria"),
    ("Filo con cocci nella cappella", "14–15", "allarme improvvisato", "qualcuno non voleva curiosi"),
    ("Non morti falliti", "fight", "minaccia locale", "esperimenti scartati"),
    ("Bilancia a carboncino", "17–20", "simbolo forse del necromante", "in realtà micro-indizio del culto"),
    ("Appunto con Serena", "15", "nome personale", "vero centro emotivo della sottotrama"),
    ("Botola ostruita", "16–18", "passaggio nascosto", "accesso futuro al laboratorio"),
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
    "- corvo che gracchia tre volte;\n"
    "- croce con chiodi storti;\n"
    "- ratto col pane ammuffito;\n"
    "- candela votiva sepolta nel fango;\n"
    "- bottiglia rotta fuori dalla cappella;\n"
    "- dado d’osso sotto una panca;\n"
    "- macchia d’umidità che sembra una faccia;\n"
    "- gatto che scappa da sotto l’altare;\n"
    "- goccia che cade in una ciotola rotta;\n"
    "- panca che scricchiola;\n"
    "- vecchia corda annodata vicino alla sacrestia;\n"
    "- pezzo di vetro verde sotto una panca."
)
doc.add_paragraph("Normalizza se i player overthinkano. Alcuni dettagli importanti ci sono, ma non tutto è chiave.")

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve far capire che la sottotrama è reale, ma non ancora spiegata. Il fight contro i non morti serve a cambiare tono: "
    "dopo il giorno 11, la cappella non può più essere percepita come solo abbandonata."
)
doc.add_paragraph(
    "Non mettere Vaeltharuun in scena. Non ancora. La sua assenza è più forte: i player vedono il danno, non l’uomo. "
    "Così quando lo incontreranno nel giorno 16, non sarà un necromante qualsiasi, ma la persona dietro cose già viste."
)
doc.add_paragraph(
    "Il piccolo simbolo del culto deve essere minuscolo e ambiguo. Serve a sporcare le acque: i player possono pensare che i simboli siano tutti collegati al necromante. "
    "Questo è buono, perché mantiene il culto nascosto e dà una falsa spiegazione provvisoria."
)
doc.add_paragraph(
    "Le trappole devono essere basse o medie, non letali. Sono protezioni disperate o pericoli ambientali, non trappole da assassino. "
    "Il loro scopo è far sentire che anche i morti poveri sono contesi: dalle famiglie, dalla città, dal necromante."
)
doc.add_paragraph(
    "Non rendere i non morti troppo puliti. Non sono scheletri da manuale: sono errori, scarti, corpi poveri costretti a muoversi ancora."
)
doc.add_paragraph("Feeling finale:")
doc.add_paragraph("\"Non erano cani. Non erano ladri. Qualcuno sta prendendo i morti poveri e provando a farne qualcosa.\"")

doc.save("Day11_Corpi_mancanti_dalle_fosse_comuni.docx")
print("Documento creato: Day11_Corpi_mancanti_dalle_fosse_comuni.docx")