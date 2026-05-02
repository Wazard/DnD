from docx import Document

doc = Document()

def titolo(t):
    doc.add_heading(t, level=1)

def testo(t):
    doc.add_paragraph(t)

# TITOLO
titolo("Roma")

# DESCRIZIONE
testo(
"Il viaggio termina quando la strada si apre su una distesa di pietra e luce.\n\n"

"Roma si presenta davanti a voi affacciata sul mare, racchiusa da mura solide e alte, "
"interrotte da torri di guardia che osservano silenziose l’orizzonte. Non è una città immobile: "
"è in movimento, in crescita. Lo si capisce subito dal porto.\n\n"

"Le banchine si estendono verso l’acqua come se volessero conquistare il mare stesso. "
"Blocchi di pietra vengono trascinati, martelli risuonano contro impalcature, e navi cariche "
"di merci attraccano senza sosta. L’aria è densa di sale, legno umido e voci che si sovrappongono.\n\n"

"Vicino alle banchine, tra il via vai continuo, sorge una taverna dall’aspetto modesto: "
"Il Veliero. Non colpisce per dimensioni o ricchezza, ma per ciò che vi accade intorno. "
"Qui si incrociano marinai, mercanti e lavoratori del porto, e chiunque voglia capire davvero "
"come si muove la città finisce, prima o poi, per passarci.\n\n"

"A pochi passi si estende il distretto dei magazzini, un susseguirsi ordinato di edifici in pietra "
"dove le merci vengono accumulate e ridistribuite. Tutto qui sembra seguire un ritmo preciso. "
"Al centro del quartiere si erge l’edificio della gilda dei mercanti, più grande e curato degli altri, "
"come un cuore attorno al quale tutto il resto si organizza.\n\n"

"Salendo leggermente, il rumore del porto si attenua e la città cambia volto. "
"Le strade si fanno più ampie, l’aria più aperta. Alberi e giardini interrompono la pietra, "
"e tra questi spazi sorgono ville eleganti e abitazioni spaziose. È il quartiere dei nobili, "
"dove il tempo sembra scorrere con meno urgenza. Poco distante, un teatro accoglie spettacoli "
"e incontri, offrendo un momento di respiro a chi può permetterselo.\n\n"

"Dominando questa parte della città, una collina si innalza con naturale autorità. "
"Sulla sua sommità si trovano gli edifici più importanti: il palazzo del governo cittadino "
"e un grande tempio dedicato a Sarenrae, visibile da gran parte di Roma. "
"La luce del sole sembra soffermarsi più a lungo su quelle strutture.\n\n"

"Più in basso, tra il porto e le zone elevate, si apre la piazza del mercato. "
"Qui la città si concentra in un continuo movimento di scambi, voci e trattative. "
"Bancarelle di ogni tipo riempiono lo spazio, circondate dalle abitazioni dei mercanti. "
"È un luogo dove tutto passa, prima o poi.\n\n"

"Alla destra della collina, separato ma ben definito, si trova il quartiere militare. "
"Un secondo muro lo racchiude, isolandolo dal resto della città. All’interno si intravedono "
"strutture ordinate e una grande caserma, dove disciplina e controllo sono evidenti anche a distanza.\n\n"

"Subito oltre, però, la città cambia ancora.\n\n"

"I bassifondi si estendono in una fitta rete di case in legno, costruite una contro l’altra, "
"senza spazio né ordine apparente. È il quartiere più vasto, e quello dove vive la maggior parte "
"della popolazione. Qui la vita è più rumorosa, più stretta, più difficile.\n\n"

"In ogni zona della città si trovano piccoli luoghi di culto, semplici ma presenti. "
"Non dominano il paesaggio, ma fanno parte della vita quotidiana di chi vi abita.\n\n"

"Oltre le mura, la pietra lascia spazio alla terra. Campi coltivati si estendono attorno alla città, "
"interrotti da qualche abitazione isolata e da recinti per il bestiame. Più lontano, le foreste "
"iniziano a chiudere il paesaggio.\n\n"

"Lungo la costa, le scogliere si alzano sopra il mare, dove l’acqua ha scavato grotte naturali nel tempo. "
"Poco più in alto, si intravedono i resti di una piccola chiesa ormai abbandonata, lasciata al vento "
"e alla salsedine.\n\n"

"Roma non è una città che si lascia comprendere subito.\n"
"Ma è una città che non resta ferma."
)

# SALVA
doc.save("descrizione_roma.docx")