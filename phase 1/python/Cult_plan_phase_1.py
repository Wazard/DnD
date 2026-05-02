from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Cult Plan – Phase 1", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione del documento: questo piano definisce il comportamento del culto durante la Fase 1 della campagna. "
    "Il culto deve restare praticamente invisibile. Nei primi 10 giorni non deve sembrare una storyline autonoma, non deve generare una pista chiara "
    "e non deve diventare investigabile liberamente dai player. Deve esistere come disturbo di fondo, non come minaccia esplicita."
)

doc.add_heading("Regola principale", 1)
doc.add_paragraph(
    "Il culto è accessibile solo tramite Diego. Nei giorni normali possono comparire piccoli indizi nelle quest di rumore, ma non devono mai bastare "
    "a costruire una pista completa. I player devono poter pensare che siano superstizione, coincidenze, errori di percezione, dettagli atmosferici o rumore cittadino."
)

doc.add_paragraph(
    "Diego posta quest nei giorni 5 e 15. Diego sparisce nel giorno 21. Dal giorno 21 al 24 inizierà una fase diversa, con molte quest apparentemente fini a sé stesse "
    "che faranno capire che nulla torna: animali strani, cibo che va a male, onde al contrario, rumori notturni, piccoli terremoti, non morti nei bassifondi, acqua innaturale, "
    "cibo contaminato e altri segnali di collasso. Questo documento copre solo la Fase 1."
)

doc.add_heading("Obiettivo del culto in Fase 1", 1)
doc.add_paragraph(
    "Il culto non vuole essere visto. Non vuole combattere. Non vuole convertire apertamente. Non vuole lasciare prove leggibili. "
    "Sta preparando condizioni, luoghi, simboli e piccoli atti rituali che diventeranno comprensibili solo molto più avanti."
)

doc.add_paragraph(
    "La sua funzione nella Fase 1 è contaminare leggermente eventi già causati da altri. Varro manipola l’economia. Marcia ascolta la città. "
    "Diego vede pattern dove nessuno vuole guardarli. Il culto, invece, usa questi movimenti come copertura."
)

doc.add_heading("Cosa il culto fa davvero nei primi 10 giorni", 1)
doc.add_paragraph(
    "- Inserisce piccoli segni in luoghi commerciali già confusi.\n"
    "- Sfrutta carichi, magazzini, sea caves, vicoli e punti d’acqua.\n"
    "- Corrompe o convince intermediari minori senza spiegare il vero scopo.\n"
    "- Usa simboli simili a quelli mercantili, ma disegnati a mano.\n"
    "- Osserva reazioni della città a scarsità, paura e tensione.\n"
    "- Prepara il terreno per rituali successivi, senza che nessun evento sembri rituale."
)

doc.add_heading("Cosa NON deve fare il culto in Fase 1", 1)
doc.add_paragraph(
    "- Non deve attaccare direttamente i player.\n"
    "- Non deve avere cultisti riconoscibili come cultisti.\n"
    "- Non deve lasciare libri, mappe, preghiere o nomi.\n"
    "- Non deve far comparire non morti.\n"
    "- Non deve usare magia evidente.\n"
    "- Non deve nominare eternal night.\n"
    "- Non deve far capire che esiste un terzo plot separato da Varro e ribellione."
)

doc.add_heading("Tono degli indizi", 1)
doc.add_paragraph(
    "Gli indizi del culto devono essere piccoli, sporchi, facilmente ignorabili. Devono sembrare dettagli strani che il DM mette per atmosfera, "
    "non ganci investigativi. Il player attento può ricordarseli più avanti, ma non deve poterli usare subito per risolvere qualcosa."
)

doc.add_paragraph(
    "Esempi di tono corretto: un animale guarda il mare troppo a lungo; una macchia di carbone sotto una cassa sembra quasi un segno; "
    "una candela si spegne senza vento; un pescatore dice che le onde hanno fatto un rumore sbagliato; un pezzo di pane è amaro anche se non è marcio."
)

doc.add_paragraph(
    "Esempi di tono sbagliato: simboli completi e ricorrenti; nomi di divinità oscure; cultisti con mantelli; sacrifici visibili; magia rilevabile facilmente; "
    "NPC che parlano di profezie; prove che portano a una sede del culto."
)

doc.add_heading("Giorni 1–4: presenza quasi nulla", 1)

doc.add_heading("Giorno 1", 2)
doc.add_paragraph(
    "Il culto deve essere quasi invisibile. Può comparire solo come dettaglio minuscolo in una quest già legata a Varro o in una quest di rumore. "
    "Nella Missing Cargo, il carboncino sotto una cassa e la stoffa nera pregiata sono sufficienti. Non aggiungere altro."
)
doc.add_paragraph(
    "Obiettivo: far sì che, a posteriori, i player possano dire: “Quel segno c’era già”. Non devono dirlo durante il Giorno 1."
)

doc.add_heading("Giorno 2", 2)
doc.add_paragraph(
    "Il culto non deve avere scene proprie. Se serve, inserisci un dettaglio ambientale in una quest di rumore: un topo morto senza ferite vicino all’acqua, "
    "un cane che ringhia verso un vicolo vuoto, un simbolo quasi cancellato che può essere confuso con un marchio mercantile."
)
doc.add_paragraph(
    "Obiettivo: atmosfera. Nessuna investigazione. Se i player insistono, devono ottenere solo risposte deboli o mundane."
)

doc.add_heading("Giorno 3", 2)
doc.add_paragraph(
    "Durante la quest di Varro, la cassa già caricata con un residuo di carboncino può funzionare come micro-indizio. Deve sembrare sporco o segno da magazzino. "
    "Se i player usano Detect Magic, idealmente non rilevano nulla. Se vuoi premiare l’attenzione magica, dai solo una sensazione disturbata ma non leggibile."
)
doc.add_paragraph(
    "Obiettivo: il culto passa sopra un evento di Varro senza diventare protagonista."
)

doc.add_heading("Giorno 4", 2)
doc.add_paragraph(
    "Nessuna quest del culto. Usa solo rumore leggero, se necessario: cibo che sa leggermente di cenere, pesci che si muovono troppo vicino alla superficie, "
    "un marinaio che giura di aver sentito canti sott’acqua ma poi ride e dice che era vino."
)
doc.add_paragraph(
    "Obiettivo: non accelerare. Giorno 4 appartiene ancora al piano economico."
)

doc.add_heading("Giorno 5: Diego Quest 1", 1)
doc.add_paragraph(
    "Il Giorno 5 è il primo vero accesso al culto, ma deve sembrare una follia di Diego. I player non devono pensare: “questa è la main quest del culto”. "
    "Devono pensare: “Diego sta delirando, però forse ha visto qualcosa”."
)

doc.add_heading("Ruolo di Diego", 2)
doc.add_paragraph(
    "Diego è l’unico che dà accesso reale alla pista del culto in Fase 1. Il problema è che parla come un complottista assurdo, mescola verità e sciocchezze, "
    "collega tutto a poteri invisibili e rende quasi impossibile capire quale parte sia utile."
)

doc.add_paragraph(
    "La quest di Diego del Giorno 5 deve contenere un indizio vero, due dettagli ambigui e molto rumore. Non deve condurre a un covo, non deve rivelare un rituale, "
    "non deve dare un nemico chiaro."
)

doc.add_heading("Cosa Diego dovrebbe notare", 2)
doc.add_paragraph(
    "- Simboli disegnati a mano simili a marchi mercantili.\n"
    "- Gente che si muove vicino all’acqua di notte.\n"
    "- Oggetti piccoli lasciati in punti precisi.\n"
    "- Un odore di carbone, sale o muffa in luoghi dove non dovrebbe esserci.\n"
    "- Animali che evitano un punto vicino al mare o ai magazzini.\n"
    "- Piccole coincidenze legate al numero, alla posizione o alla ripetizione."
)

doc.add_heading("Come deve sembrare la quest di Diego", 2)
doc.add_paragraph(
    "La quest deve sembrare scritta male, rabbiosa, confusa, piena di frasi inutili. Diego deve sembrare il tipo di persona che ha forse visto la verità, "
    "ma l’ha impacchettata nel peggior modo possibile."
)

doc.add_paragraph("Esempio di tono:")
doc.add_paragraph(
    "\"OH MA ALLORA SIETE CIECHI??? Sono giorni che sti segni stanno SOTTO LE COSE e nessuno guarda sotto perché siete tutti presi dai carichi, "
    "dalle monete, dal governo, da quelli là coi vestiti puliti. Venite stanotte vicino ai magazzini vecchi. NON PAGO. Se volete essere pagati andate da quelli che vi rubano il pane.\""
)

doc.add_heading("Ricompensa della quest di Diego", 2)
doc.add_paragraph(
    "Nessuna paga. Diego non paga. Mai. Al massimo offre vino cattivo, un insulto o una frase apparentemente inutile che diventa importante dopo."
)

doc.add_heading("Informazione massima ottenibile dal Giorno 5", 2)
doc.add_paragraph(
    "I player possono capire solo questo: qualcuno sta lasciando segni e facendo movimenti strani di notte vicino a luoghi collegati a merci, acqua o magazzini. "
    "Non possono capire ancora chi, perché o per quale scopo."
)

doc.add_paragraph(
    "Conclusione corretta della quest:"
)
doc.add_paragraph(
    "\"Diego è pazzo, ma qualcosa ha visto.\""
)

doc.add_heading("Giorni 6–10: indizi di sfondo, nessuna pista completa", 1)

doc.add_heading("Giorno 6", 2)
doc.add_paragraph(
    "Il culto resta sullo sfondo. Se in una quest compaiono lavoratori mancanti, non trasformarli in vittime rituali. Devono sembrare sparizioni legate a pressione economica, "
    "intimidazione, paura o criminalità. Al massimo inserisci un dettaglio fuori posto: una candela consumata senza cera, un odore di acqua stagnante, un animale morto senza ferite."
)

doc.add_heading("Giorno 7", 2)
doc.add_paragraph(
    "Il focus del giorno deve restare su Cassian, tasse e selettività. Il culto non deve competere. Può esserci un dettaglio invisibile quasi comico o inquietante: "
    "un mendicante che dice che il sole tramonta troppo in fretta, una fontana che per un momento sembra scorrere più lenta, un simbolo a carbone calpestato e confuso nel fango."
)

doc.add_heading("Giorno 8", 2)
doc.add_paragraph(
    "La città entra nella fase del controllo visibile di Varro. Il culto usa la tensione come copertura. Gli indizi possono diventare leggermente più inquietanti, ma ancora non devono essere investigabili: "
    "pesci morti in un secchio, una corda bagnata che odora di grotta, un bambino che dice di aver sentito bussare da sotto il pavimento."
)

doc.add_heading("Giorno 9", 2)
doc.add_paragraph(
    "Durante scene di folla o disordine, il culto deve essere indistinguibile dal caos. Un uomo può lasciare un piccolo segno a carbone e sparire. "
    "Un animale può impazzire per pochi secondi. Qualcuno può dire che l’acqua del porto è salita senza marea. Nessuno deve saper spiegare."
)

doc.add_heading("Giorno 10", 2)
doc.add_paragraph(
    "Il Giorno 10 appartiene alla conclusione del piano di Varro. Il culto non deve rubare il finale. Può esserci solo un ultimo micro-segno, utile a posteriori: "
    "mentre tutti guardano Varro, la Gilda o i player, qualcosa vicino al mare resta immobile in modo innaturale."
)

doc.add_heading("Tipi di indizi consentiti in Fase 1", 1)

doc.add_heading("Indizi fisici minimi", 2)
doc.add_paragraph(
    "- Carboncino quasi cancellato.\n"
    "- Stoffa nera senza contesto.\n"
    "- Candele consumate in modo strano.\n"
    "- Sale in punti asciutti.\n"
    "- Piccoli graffi simili a marchi mercantili.\n"
    "- Acqua stagnante dove non dovrebbe esserci."
)

doc.add_heading("Indizi animali", 2)
doc.add_paragraph(
    "- Cani che rifiutano di attraversare un vicolo.\n"
    "- Gabbiani silenziosi per qualche secondo.\n"
    "- Topi morti senza sangue.\n"
    "- Pesci che si muovono verso la riva invece che allontanarsi.\n"
    "- Cavalli nervosi vicino a certi carichi."
)

doc.add_heading("Indizi sensoriali", 2)
doc.add_paragraph(
    "- Odore di carbone bagnato.\n"
    "- Sapore di cenere nel pane.\n"
    "- Rumore d’acqua in luoghi senza acqua visibile.\n"
    "- Freddo improvviso sotto il sole.\n"
    "- Silenzio breve e innaturale nel porto."
)

doc.add_heading("Indizi sociali", 2)
doc.add_paragraph(
    "- Diego che insiste di aver visto cose sotto le casse.\n"
    "- Un bambino che parla di persone vicino alle grotte.\n"
    "- Un pescatore che giura di aver sentito voci dal mare.\n"
    "- Un lavoratore che non vuole toccare una cassa, senza sapere perché.\n"
    "- Qualcuno che ride nervosamente quando viene nominata la notte."
)

doc.add_heading("Uso di Detect Magic in Fase 1", 1)
doc.add_paragraph(
    "Detect Magic deve essere quasi sempre inutile. Il culto non deve essere individuabile come una scia magica. Se vuoi premiare un caster attento, usa risultati deboli, disturbati o ambigui."
)

doc.add_paragraph(
    "Risposte consigliate:\n"
    "- Nessuna aura chiara.\n"
    "- Per un istante sembra esserci qualcosa, poi svanisce.\n"
    "- L’aura è troppo debole o contaminata dall’ambiente per essere letta.\n"
    "- Non è magia attiva; potrebbe essere residuo, suggestione o materiale contaminato.\n"
    "- Non abbastanza per determinare scuola o origine."
)

doc.add_heading("CD consigliate per indizi cultuali in Fase 1", 1)
doc.add_paragraph(
    "Gli indizi del culto non devono essere facili. Non perché vuoi impedire ai player di vederli, ma perché se sono troppo evidenti diventano pista principale."
)

doc.add_paragraph(
    "- CD 12–13: dettagli atmosferici normali, senza valore investigativo.\n"
    "- CD 14–15: qualcosa è fuori posto, ma può avere spiegazione comune.\n"
    "- CD 16–17: il dettaglio sembra intenzionale, ma non si capisce da chi.\n"
    "- CD 18–20: il dettaglio si ripete o assomiglia a qualcosa già visto.\n"
    "- Mai dare una risposta completa in Fase 1."
)

doc.add_heading("Come gestire i player troppo curiosi", 1)
doc.add_paragraph(
    "Se i player cercano ossessivamente il culto nei primi 10 giorni, non bloccarli con un no secco. Dai risultati parziali, inconcludenti, sporchi. "
    "Devono sentire che c’è qualcosa, ma non devono poterci arrivare senza Diego."
)

doc.add_paragraph(
    "Esempi di risposte corrette:\n"
    "- Trovi un segno, ma potrebbe essere un marchio di scarico fatto male.\n"
    "- L’uomo che cerchi è già andato via e nessuno lo conosceva.\n"
    "- Il testimone ha visto qualcosa, ma era buio, pioveva o aveva bevuto.\n"
    "- Il luogo sembra normale di giorno.\n"
    "- La pista finisce vicino all’acqua, dove tutto si cancella."
)

doc.add_paragraph(
    "Risposte da evitare:\n"
    "- Trovate un simbolo completo e antico.\n"
    "- Il testimone parla di una setta.\n"
    "- Detect Magic rivela necromanzia o evocazione forte.\n"
    "- Un cultista confessa.\n"
    "- Una pista conduce a un luogo rituale."
)

doc.add_heading("Rapporto tra culto, Varro e Aulus", 1)
doc.add_paragraph(
    "In Fase 1, i player devono pensare che quasi tutto sia legato a Varro, Aulus, mercanti o criminalità. Questo è corretto. "
    "Il culto si muove dentro il rumore creato da altri."
)

doc.add_paragraph(
    "Aulus può eseguire ordini per ragioni criminali o economiche. Alcuni suoi uomini possono essere corrotti da figure incappucciate, ma senza sapere perché. "
    "Questo permette al culto di toccare gli eventi senza diventare visibile."
)

doc.add_paragraph(
    "Regola pratica: se un indizio può essere spiegato con Varro, Aulus o caos cittadino, in Fase 1 deve restare spiegabile così."
)

doc.add_heading("Diego come unico accesso reale", 1)
doc.add_paragraph(
    "Diego è la valvola di accesso alla pista del culto. Non perché sia affidabile, ma perché è l’unico che guarda nei punti sbagliati abbastanza a lungo. "
    "Gli altri NPC ignorano i segnali perché hanno problemi più concreti: fame, prezzi, tasse, merci, guardie, lavoro."
)

doc.add_paragraph(
    "Diego deve sembrare fastidioso, ridicolo e quasi inutile. Questo è ciò che rende efficace il suo ruolo: quando avrà ragione, i player dovranno accettare "
    "che la verità era nascosta dentro un rant assurdo."
)

doc.add_heading("Tracker culto – Fase 1", 1)

doc.add_heading("Visibilità del culto", 2)
doc.add_paragraph(
    "Parte da 0/5 e dovrebbe restare massimo 1/5 fino al Giorno 5. Dopo la quest di Diego può salire a 2/5, ma solo per i player più attenti. "
    "Non superare 2/5 nei primi 10 giorni."
)

doc.add_heading("Sospetto dei player", 2)
doc.add_paragraph(
    "Aumenta se i player collegano simboli, acqua, carboncino, animali strani o Diego. Va bene se sospettano “qualcosa di occulto”. "
    "Non va bene se possono nominare o localizzare il culto."
)

doc.add_heading("Contaminazione della città", 2)
doc.add_paragraph(
    "Aumenta lentamente e non deve essere visibile in modo pieno fino alla Fase 3. In Fase 1 è solo sensazione: cibo leggermente strano, mare leggermente sbagliato, "
    "animali nervosi, rumori notturni."
)

doc.add_heading("Stato di Diego", 2)
doc.add_paragraph(
    "Giorni 1–4: appare come complottista locale, quasi comico.\n"
    "Giorno 5: posta la prima quest utile al culto, ma sembra delirare.\n"
    "Giorni 6–10: continua a dire cose strane, ma i player potrebbero iniziare a rivalutarlo.\n"
    "Giorno 15: seconda quest utile al culto.\n"
    "Giorno 21: sparisce."
)

doc.add_heading("Note per il DM", 1)
doc.add_paragraph(
    "La tentazione sarà rendere il culto interessante troppo presto. Non farlo. Il culto deve vincere spazio nella mente dei player lentamente. "
    "La Fase 1 appartiene a Varro e alla crisi economica. Il culto è una macchia nell’angolo della mappa, non ancora la mappa."
)

doc.add_paragraph(
    "Ogni indizio cultuale deve avere almeno una spiegazione alternativa credibile. Se non ce l’ha, è troppo esplicito."
)

doc.add_paragraph(
    "Non usare il culto per correggere il pacing. Se una quest economica è lenta, non aggiungere un simbolo occulto per renderla interessante. "
    "Rendi interessante l’economia. Il culto deve restare raro."
)

doc.add_paragraph(
    "Feeling finale della Fase 1:"
)
doc.add_paragraph(
    "\"C’è qualcosa sotto. Ma ogni volta che proviamo a guardare, sembra solo sporco, acqua, carbone o un vecchio pazzo che urla.\""
)

doc.save("Cult_plan_phase_1.docx")
print("Documento creato: Cult_plan_phase_1.docx")