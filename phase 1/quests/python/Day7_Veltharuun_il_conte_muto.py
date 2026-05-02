from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 7 – Quest secondaria: Candele per la cappella vecchia", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è la prima quest della sottotrama del necromante. Deve sembrare una quest di rumore triste, normale, quasi dimenticabile: "
    "una cappella abbandonata da sistemare per una veglia povera. L’obiettivo reale è introdurre il luogo, il nome di Serena Valeria, e l’idea che qualcuno ricco "
    "o nobile visiti ancora quella cappella. Non devono comparire non morti, rituali, necromanzia esplicita o prove forti. Il feeling corretto è: "
    "“questo posto è triste e qualcuno ci tiene ancora”, non “qui c’è il dungeon del necromante”."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Candele per la cappella vecchia – aiuto richiesto per veglia")
doc.add_paragraph(
    "Si cercano mani disponibili per pulire e preparare la cappella vecchia nel quartiere medio-basso. Servono candele, panche sistemate "
    "e pavimento ripulito prima della veglia serale. Pagamento modesto, rispetto richiesto."
)
doc.add_paragraph("Postata da: Madre Elenia, vecchia devota del quartiere.")
doc.add_paragraph("Pagamento: basso.")
doc.add_paragraph("Durata: 2–3 ore.")
doc.add_paragraph("Tono: triste, cittadino, religioso, apparentemente minore.")

doc.add_heading("Premessa reale per il DM", 1)
doc.add_paragraph(
    "La cappella è stata usata anni prima per il funerale di Serena Valeria, una donna del ceto medio nota per la sua carità verso i bassifondi. "
    "Al suo funerale era presente un uomo dall’aspetto nobile ma profondamente sbagliato: Vaeltharuun il Senza Eco, chiamato da Serena semplicemente Vael. "
    "Da allora, lui ha continuato a visitare la cappella in segreto. Nei sotterranei o nell’ossario vecchio, non ancora accessibile in questa quest, "
    "ha iniziato i suoi primi esperimenti."
)
doc.add_paragraph(
    "Per ora i player devono trovare solo tracce deboli: fiori freschi, cera strana, graffi sotto l’altare, un odore fuori posto. Nulla basta a capire la verità."
)

doc.add_heading("Fase 1 – Incontro con Madre Elenia", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Madre Elenia aspetta vicino al mercato o davanti a una piccola bottega di candele. È anziana, vestita in modo semplice, con un mazzo di chiavi vecchie "
    "e una cesta piena di stracci, candele povere e una piccola icona di Sarenrae."
)
doc.add_paragraph(
    "Descrizione: la donna tiene la cesta con entrambe le mani, come se pesasse più per il significato che per il contenuto. Le candele sono economiche, "
    "alcune storte, altre già consumate a metà. Quando vi vede, non sorride davvero: vi misura con lo sguardo di chi ha chiesto aiuto a molta gente prima di voi."
)

doc.add_heading("NPC – Madre Elenia", 2)
doc.add_paragraph("Anziana devota di Sarenrae, non chierica importante. Pratica, malinconica, testarda.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Non vi chiedo di combattere. Vi chiedo di spazzare, accendere candele e non fare i pagliacci davanti ai morti.\"")
doc.add_paragraph("\"La cappella non è bella. Ma per certe famiglie è tutto quello che resta.\"")
doc.add_paragraph("\"Una veglia povera non vale meno di una ricca. Solo che fa meno rumore.\"")

doc.add_paragraph("Se i player chiedono perché la cappella è abbandonata:")
doc.add_paragraph("\"Troppo piccola, troppo vecchia, troppo lontana dai soldi. Le cose sacre invecchiano in fretta quando nessuno le mantiene.\"")

doc.add_heading("Cosa chiede", 2)
doc.add_paragraph(
    "- accompagnarla alla cappella;\n"
    "- pulire la navata;\n"
    "- sistemare alcune panche;\n"
    "- scacciare animali o persone che si sono rifugiate dentro;\n"
    "- preparare candele per una veglia serale;\n"
    "- evitare di rompere ciò che resta."
)

doc.add_heading("Fase 2 – Arrivo alla cappella vecchia", 1)

doc.add_heading("Luogo", 2)
doc.add_paragraph(
    "La cappella si trova tra ceto medio povero e margine dei bassifondi, in una zona che non è ancora degradata del tutto ma chiaramente dimenticata. "
    "Non è una grande chiesa: è piccola, storta, annerita dal tempo, schiacciata tra case più nuove e muri riparati male."
)

doc.add_heading("Descrizione da leggere", 2)
doc.add_paragraph(
    "La cappella vecchia appare quasi incastrata tra gli edifici attorno, come se la città fosse cresciuta dimenticandosi di lasciarle spazio. "
    "La facciata è di pietra scura, consumata dal sale e dal fumo. Sopra la porta, un piccolo sole scolpito di Sarenrae è ancora visibile, "
    "ma metà dei raggi sono scheggiati. L’aria sa di polvere, cera vecchia e legno umido. Non c’è paura qui. Solo abbandono."
)

doc.add_heading("Rumore casuale senza significato", 2)
doc.add_paragraph(
    "- Un piccione esce dal tetto rotto e fa cadere polvere.\n"
    "- Una bottiglia vuota rotola sotto una panca.\n"
    "- Una ragnatela pende davanti a una piccola statua.\n"
    "- Un pezzo di intonaco cade senza motivo importante.\n"
    "- Una lucertola scappa dietro l’altare.\n"
    "- Su una panca c’è inciso “MARIO AMA LIA”, vecchio di anni."
)
doc.add_paragraph("Nessuno di questi dettagli significa nulla.")

doc.add_heading("Fase 3 – Pulizia e sistemazione", 1)

doc.add_heading("Obiettivo pratico", 2)
doc.add_paragraph(
    "I player devono preparare la cappella alla veglia. Questa parte serve a farli interagire fisicamente col luogo."
)

doc.add_heading("Azioni possibili", 2)
doc.add_paragraph("Athletics CD 11: spostare panche pesanti o raddrizzare quelle cadute.")
doc.add_paragraph("Craft / Professione falegname CD 12: riparare una panca abbastanza da renderla sicura.")
doc.add_paragraph("Disable Device CD 12: sistemare una serratura vecchia o liberare un cardine bloccato senza rompere la porta.")
doc.add_paragraph("Perception CD 12: notare punti pericolanti o chiodi scoperti.")
doc.add_paragraph("Religion CD 12: sistemare correttamente piccole icone e candele senza offendere il rito.")
doc.add_paragraph("Prestidigitation / magia minore: utile per pulire, ma non rivela nulla.")

doc.add_heading("Piccolo problema", 2)
doc.add_paragraph("Dietro alcune panche ci sono due senzatetto o ragazzi dei bassifondi che usano la cappella come riparo.")

doc.add_heading("NPC – Rugo e Mila", 3)
doc.add_paragraph(
    "Rugo è un ragazzo magro, sui diciassette anni. Mila è più giovane, diffidente, con una coperta strappata. "
    "Non sono criminali importanti. Hanno dormito lì perché fuori faceva freddo."
)
doc.add_paragraph("Rugo:")
doc.add_paragraph("\"Non stavamo rubando. Non c’è niente da rubare.\"")
doc.add_paragraph("Mila:")
doc.add_paragraph("\"Se è per la veglia, ce ne andiamo. Non serve urlare.\"")
doc.add_paragraph("Madre Elenia:")
doc.add_paragraph("\"Non vi sto cacciando dalla città. Solo dalla navata, per qualche ora.\"")

doc.add_heading("Possibili risoluzioni", 2)
doc.add_paragraph("Diplomacy CD 12: li convincono ad andarsene senza problemi.")
doc.add_paragraph("Offrire cibo o monete: accettano e diventano più disponibili.")
doc.add_paragraph("Intimidation CD 12: funziona, ma Madre Elenia guarda male i player.")
doc.add_paragraph("Violenza: pessima scelta; rovina il tono e abbassa la reputazione con Elenia/Marcia se lo viene a sapere.")

doc.add_heading("Informazione possibile dai ragazzi", 2)
doc.add_paragraph("Se trattati bene, Rugo dice:")
doc.add_paragraph("\"C’è uno che viene ogni tanto. Vestito bene. Non prega. Sta qui fermo e guarda il pavimento.\"")

doc.add_paragraph("Se chiedono altro:")
doc.add_paragraph("\"Non lo so. Non parla con noi. Una volta ha lasciato fiori veri. Non fiori da poveri.\"")

doc.add_paragraph(
    "Questa è la prima traccia di Vaeltharuun, ma deve sembrare solo un ricco eccentrico o un parente in lutto."
)

doc.add_heading("Fase 4 – Indizi deboli nella cappella", 1)
doc.add_paragraph("Questi indizi non devono comporre una prova. Devono essere pezzi slegati.")

doc.add_heading("1. Fiori freschi", 2)
doc.add_paragraph("Perception CD 12:")
doc.add_paragraph(
    "Vicino a una nicchia laterale trovate un piccolo mazzo di fiori freschi. Non sono fiori di campo: sono troppo curati, troppo puliti, "
    "troppo costosi per questa cappella."
)
doc.add_paragraph("Knowledge Local / Professione erborista CD 14:")
doc.add_paragraph(
    "Sono fiori comprati da un venditore del quartiere alto o nobiliare, non raccolti nei dintorni."
)
doc.add_paragraph("Interpretazione: qualcuno ricco visita ancora la cappella.")

doc.add_heading("2. Cera nera mescolata a cera normale", 2)
doc.add_paragraph("Perception CD 14:")
doc.add_paragraph("Tra i resti di vecchie candele, alcune colature sono più scure, quasi nere.")
doc.add_paragraph("Craft / Alchemy CD 15:")
doc.add_paragraph("Non sembra solo fuliggine. Potrebbe essere cera mescolata con resine o pigmenti.")
doc.add_paragraph(
    "Non dire “rituale”. Può sembrare una candela votiva costosa, una miscela strana, un oggetto portato da qualcuno."
)

doc.add_heading("3. Graffi sotto l’altare", 2)
doc.add_paragraph("Investigation CD 15:")
doc.add_paragraph(
    "Sotto l’altare, vicino al pavimento, ci sono graffi lunghi e sottili. Sembrano segni lasciati da qualcosa di trascinato."
)
doc.add_paragraph("Disable Device / Knowledge Engineering CD 17:")
doc.add_paragraph(
    "L’altare potrebbe essere stato spostato più di una volta, ma è troppo pesante perché lo faccia una persona normale da sola."
)
doc.add_paragraph(
    "Non aprire qui un passaggio. Anche se i player insistono, l’altare non si muove facilmente, Madre Elenia si oppone, e la veglia sta arrivando. "
    "Il payoff è per il giorno 11/16."
)

doc.add_heading("4. Odore fuori posto", 2)
doc.add_paragraph("Perception CD 14:")
doc.add_paragraph(
    "In un angolo vicino alla sacrestia, sotto la polvere e la cera, sentite un odore più acre: erbe medicinali, alcool, qualcosa usato per conservare "
    "o pulire ferite."
)
doc.add_paragraph("Heal / Medicine CD 15:")
doc.add_paragraph("L’odore ricorda conservanti o preparati medici, non decomposizione.")
doc.add_paragraph("Interpretazione: qualcuno ha portato materiali medici o alchemici. Non abbastanza per parlare di esperimenti.")

doc.add_heading("5. Nome di Serena Valeria", 2)
doc.add_paragraph("Religion / Knowledge Local CD 13:")
doc.add_paragraph("Vicino a una piccola lapide commemorativa o targa interna si legge:")
doc.add_paragraph("\"A Serena Valeria, che portò luce dove il sole non arrivava.\"")

doc.add_paragraph("Madre Elenia, se interrogata:")
doc.add_paragraph("\"Una brava donna. Troppo brava per questa città, forse.\"")

doc.add_paragraph("Se i player chiedono di più:")
doc.add_paragraph("\"Aiutava i poveri. Portava pane, medicine, vestiti. Non faceva prediche. Questo la rendeva più rara.\"")

doc.add_heading("Fase 5 – La veglia", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "La veglia non è per Serena, ma per una persona povera del quartiere. Serve a mostrare che la cappella viene ancora usata da chi non ha alternative."
)
doc.add_paragraph(
    "Descrizione: quando arrivano i primi parenti, non c’è processione, non c’è coro, non c’è marmo. Solo passi bassi, mani screpolate e candele economiche. "
    "Qualcuno si siede senza parlare. Qualcuno guarda il pavimento, non il corpo. La cappella sembra piccola, ma per un momento basta."
)

doc.add_heading("Possibile intervento dei player", 2)
doc.add_paragraph(
    "Possono:\n"
    "- aiutare a distribuire candele;\n"
    "- tenere lontani curiosi;\n"
    "- riparare un ultimo banco;\n"
    "- accompagnare fuori i ragazzi senza umiliarli;\n"
    "- restare in silenzio."
)
doc.add_paragraph("Religion CD 12: partecipano rispettosamente.")
doc.add_paragraph("Performance / Oratory CD 14: possono dire poche parole adatte, se richiesto.")
doc.add_paragraph("Fallimento sociale grave: non succede disastro, ma vengono guardati male.")

doc.add_heading("Madre Elenia alla fine", 2)
doc.add_paragraph(
    "\"Non avete fatto un miracolo. Avete solo impedito che un funerale povero sembrasse una discarica. A volte basta.\""
)

doc.add_heading("Fase 6 – Chiusura", 1)

doc.add_heading("Ricompensa", 2)
doc.add_paragraph("Pagamento basso. Possibile piccola candela benedetta o favore di Madre Elenia.")

doc.add_paragraph(
    "Candela benedetta minore, opzionale: non è un oggetto potente. Può dare luce normale e vantaggio narrativo in una scena religiosa, "
    "oppure +1 a una singola prova di Religion legata a riti funebri, se vuoi."
)

doc.add_heading("Se i player hanno trattato bene Rugo e Mila", 2)
doc.add_paragraph("Rugo può dire prima di andarsene:")
doc.add_paragraph("\"Se torna l’uomo elegante, ve lo dico. Ma non gratis. Cioè… magari per pane.\"")
doc.add_paragraph("Questo crea un possibile contatto per giorno 11.")

doc.add_heading("Se i player hanno trovato molti indizi", 2)
doc.add_paragraph("Non dare conclusioni. Madre Elenia può normalizzare tutto.")
doc.add_paragraph("Fiori:")
doc.add_paragraph("\"Qualcuno si ricorda ancora di lei. Non è un crimine.\"")
doc.add_paragraph("Cera nera:")
doc.add_paragraph("\"La gente porta quello che può. Alcune candele costano più della cena di una famiglia.\"")
doc.add_paragraph("Graffi:")
doc.add_paragraph("\"Questa cappella cade a pezzi da prima che voi nasceste.\"")
doc.add_paragraph("Odore medico:")
doc.add_paragraph("\"I poveri si curano dove possono. Anche qui.\"")
doc.add_paragraph("Tutte spiegazioni plausibili. Non bugie complete.")

doc.add_heading("Esiti", 1)

doc.add_heading("Successo pieno", 2)
doc.add_paragraph(
    "La cappella viene preparata, la veglia si svolge con dignità, i player vengono ricordati da Madre Elenia e da alcuni poveri del quartiere."
)
doc.add_paragraph(
    "Effetto:\n"
    "- la cappella è introdotta;\n"
    "- Serena Valeria viene nominata;\n"
    "- Rugo/Mila possono diventare testimoni futuri;\n"
    "- i player hanno visto indizi, ma senza quadro."
)

doc.add_heading("Successo parziale", 2)
doc.add_paragraph("La cappella viene preparata male o in ritardo. La veglia si fa comunque, ma con disagio.")
doc.add_paragraph(
    "Effetto:\n"
    "- Madre Elenia paga meno;\n"
    "- il luogo resta introdotto;\n"
    "- meno fiducia da NPC locali."
)

doc.add_heading("Fallimento", 2)
doc.add_paragraph("I player non completano il lavoro, creano tensione o vengono cacciati.")
doc.add_paragraph(
    "Effetto:\n"
    "- la veglia si svolge male;\n"
    "- Madre Elenia non si fida;\n"
    "- la cappella può comunque tornare più avanti, ma senza contatti amichevoli."
)

doc.add_heading("Se cercano di forzare la cripta o spostare l’altare", 2)
doc.add_paragraph("Madre Elenia si oppone duramente.")
doc.add_paragraph("\"Questa è una veglia, non una caccia al tesoro.\"")
doc.add_paragraph(
    "Se insistono:\n"
    "- arrivano parenti o guardie del quartiere;\n"
    "- la quest si chiude male;\n"
    "- non scoprono il laboratorio."
)
doc.add_paragraph("Questo è importante: non anticipare la sottotrama. Giorno 7 deve solo piantare il seme.")

doc.add_heading("Clues Summary", 1)

table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"
hdr = table.rows[0].cells
hdr[0].text = "Indizio"
hdr[1].text = "CD"
hdr[2].text = "Cosa sembra"
hdr[3].text = "Cosa significa dopo"

rows = [
    ("Fiori freschi costosi", "12–14", "devoto ricco", "Vael visita Serena"),
    ("Cera nera", "14–15", "candela strana", "uso rituale/alchemico"),
    ("Graffi sotto altare", "15–17", "cappella vecchia danneggiata", "accesso/uso nascosto"),
    ("Odore medico", "14–15", "cura povera o medicina", "esperimenti conservativi"),
    ("Nome Serena Valeria", "13", "benefattrice morta", "centro emotivo della sottotrama"),
    ("Uomo elegante visto dai ragazzi", "social", "parente o ricco devoto", "primo accenno a Vael"),
    ("Cappella ancora usata dai poveri", "nessuna", "normalità triste", "Vael tradisce ciò che Serena amava"),
]

for indizio, cd, sembra, dopo in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = dopo

doc.add_heading("Rumore casuale obbligatorio", 1)
doc.add_paragraph("Questi dettagli non significano nulla:")
doc.add_paragraph(
    "- piccioni nel tetto;\n"
    "- bottiglia vuota dietro una panca;\n"
    "- scritta stupida su una panca;\n"
    "- gatto che dorme sull’altare;\n"
    "- lucertola dietro la sacrestia;\n"
    "- intonaco che cade;\n"
    "- una candela che non si accende perché lo stoppino è umido;\n"
    "- una vecchia moneta di rame sotto una panca;\n"
    "- un ragno grosso in una nicchia;\n"
    "- una scarpa rotta dietro la porta."
)
doc.add_paragraph("Se i player indagano troppo, normalizza. Questa quest deve insegnare che alcuni dettagli sono solo degrado.")

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Non farla diventare horror. Non ancora. È una quest triste, cittadina e religiosa. Il necromante è solo un’ombra indiretta. "
    "I player devono poter ignorare quasi tutto e comunque completare la quest."
)
doc.add_paragraph(
    "Serena Valeria deve essere presentata come una persona realmente buona, non come “la donna importante del plot”. Meglio farla emergere da piccoli dettagli: "
    "la targa, la memoria di Elenia, i fiori freschi, il rispetto dei poveri."
)
doc.add_paragraph(
    "Vaeltharuun non deve apparire. Non deve mandare servitori. Non deve lasciare minacce. Se appare già, la sottotrama accelera troppo."
)
doc.add_paragraph("Feeling finale:")
doc.add_paragraph("\"Era solo una cappella vecchia preparata per un funerale povero. Però qualcuno, da qualche parte, non ha mai smesso di portarci fiori.\"")

doc.save("Day7_Candele_per_la_cappella_vecchia.docx")
print("Documento creato: Day7_Candele_per_la_cappella_vecchia.docx")