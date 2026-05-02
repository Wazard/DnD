from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 3 Quest – Pane prima del tramonto", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è una quest di Marcia, quindi non deve avere paga. Serve a far guadagnare fiducia con lei "
    "e a mostrare che la crisi economica sta già colpendo persone reali. Non è una quest contro Varro in modo diretto: "
    "è una buona azione, leggermente illegale o comunque scomoda, che mette i player davanti a una scelta morale pratica."
)

doc.add_paragraph(
    "Il punto è semplice: Marcia ha raccolto pane, focacce secche, legumi e scarti buoni da alcune botteghe amiche. "
    "Vuole distribuirli nei bassifondi prima del tramonto, ma alcune guardie corrotte stanno bloccando il passaggio con la scusa "
    "dell’ordine pubblico. Lo scontro può avvenire, ma deve essere evitabile tramite dialogo, furbizia o bribery."
)

doc.add_heading("Hook", 1)
doc.add_paragraph(
    "Questa non dovrebbe stare sulla quest board principale. Meglio farla partire da Marcia direttamente, dopo che i player "
    "la incontrano in piazza o vicino al mercato."
)

doc.add_paragraph("Possibile aggancio:")
doc.add_paragraph(
    "Marcia sta caricando sacchi di pane e ceste coperte su un piccolo carretto. Non canta. Non sorride. "
    "Sta discutendo con un garzone che continua a guardarsi alle spalle."
)

doc.add_paragraph("Se i player si avvicinano:")
doc.add_paragraph(
    "\"Ah, i milanesi. Perfetto. Avete braccia, gambe e abbastanza faccia da non sembrare subito dei ladri. "
    "Mi serve un favore prima del tramonto.\""
)

doc.add_paragraph("Se chiedono la paga:")
doc.add_paragraph(
    "\"Paga? Certo. Il sorriso di gente che oggi non andrà a dormire col vuoto nello stomaco. "
    "Lo so, pessima moneta. Ma non si svaluta mai.\""
)

doc.add_heading("Obiettivo percepito", 1)
doc.add_paragraph(
    "Portare il carico di pane e cibo raccolto da Marcia fino a una corte nei bassifondi prima del tramonto."
)

doc.add_heading("Obiettivo reale", 1)
doc.add_paragraph(
    "Mostrare che la carità sta già diventando un atto sospetto. La città non sta solo diventando più povera: "
    "sta diventando più controllata. Le guardie non sono ancora apertamente al servizio di Varro, ma alcune sono già comprate "
    "o indirizzate da interessi mercantili."
)

doc.add_heading("Fase 1 – Preparazione con Marcia", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Marcia si trova dietro una bottega di pane o in una via laterale del mercato. Il carico è modesto: "
    "non abbastanza per risolvere la fame, ma abbastanza da attirare attenzione."
)

doc.add_paragraph(
    "Contenuto:\n"
    "- pane raffermo ma buono;\n"
    "- focacce dure;\n"
    "- sacchetti di legumi;\n"
    "- piccole forme di formaggio economico;\n"
    "- acqua pulita in due otri;\n"
    "- una coperta con dentro alcune medicine base."
)

doc.add_heading("Dialogo di Marcia", 2)
doc.add_paragraph("\"Non è molto. Ma per chi non ha niente, ‘non molto’ è ancora una festa.\"")
doc.add_paragraph("\"Dobbiamo arrivare prima del tramonto. Dopo, certe strade cambiano proprietario.\"")
doc.add_paragraph(
    "\"E no, non chiedetemi se è tutto autorizzato. Se aspettassi autorizzazioni per fare la cosa giusta, "
    "saremmo tutti morti educatamente.\""
)

doc.add_heading("Informazioni che può dare", 2)
doc.add_paragraph(
    "Marcia sa:\n"
    "- alcune famiglie nei bassifondi non hanno mangiato bene da giorni;\n"
    "- una pattuglia ha già bloccato una distribuzione simile;\n"
    "- le guardie chiedono permessi che nessuno ha mai chiesto prima;\n"
    "- probabilmente vogliono soldi o una parte del carico."
)

doc.add_paragraph(
    "Marcia non sa:\n"
    "- chi abbia ordinato il blocco;\n"
    "- se le guardie lavorino per Varro, Aulus o solo per sé stesse;\n"
    "- se qualcuno stia osservando la distribuzione."
)

doc.add_heading("Fase 2 – Tragitto verso i bassifondi", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Il percorso passa dal mercato verso vicoli più stretti. I player spingono o scortano il carretto. "
    "La gente guarda. Alcuni capiscono cosa contiene il carico, ma nessuno lo dice ad alta voce."
)

doc.add_heading("Piccoli incontri lungo la strada", 2)
doc.add_paragraph("Usane 1–2, non tutti.")

doc.add_heading("1. Bambino che segue il carretto", 3)
doc.add_paragraph("Un bambino cammina dietro al carro, fingendo di non guardare.")
doc.add_paragraph("\"Non sto chiedendo niente. Sto solo andando nella stessa direzione.\"")
doc.add_paragraph(
    "Se i player gli danno qualcosa subito, Marcia non li ferma, ma dice:"
)
doc.add_paragraph(
    "\"Buono. Ma se lo apriamo qui, tra cinque minuti non resterà niente per chi non può correre.\""
)

doc.add_heading("2. Bottegaio nervoso", 3)
doc.add_paragraph("Un bottegaio abbassa la serranda quando vede il carretto.")
doc.add_paragraph("\"Non davanti alla mia porta. Vi prego. Non oggi.\"")
doc.add_paragraph("Sense Motive CD 13: non è crudele. Ha paura di essere associato alla distribuzione.")

doc.add_heading("3. Uomo che osserva", 3)
doc.add_paragraph("Un uomo appoggiato a un muro guarda il carretto e poi si allontana.")
doc.add_paragraph("Perception CD 14: non guarda il pane, guarda Marcia.")
doc.add_paragraph("Sense Motive CD 15: sembra riconoscerla e voler riferire a qualcuno.")
doc.add_paragraph(
    "Non deve diventare inseguimento principale. Serve solo a far capire che Marcia è già notata."
)

doc.add_heading("Fase 3 – Blocco delle guardie corrotte", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "A un incrocio prima dei bassifondi, due o tre guardie bloccano la strada. Non sono guardie d’élite: "
    "sono guardie cittadine comuni, stanche, ciniche e abituate a piccoli abusi. Hanno scelto un punto stretto "
    "dove il carretto non può passare facilmente."
)

doc.add_heading("NPC – Capoguardia Rutilio", 2)
doc.add_paragraph(
    "Uomo sulla quarantina, pancia leggera, barba corta, aria da “ho visto troppo e mi sono venduto per poco”. "
    "Non è un mostro. È corrotto, pratico e convinto che tutti lo siano."
)

doc.add_paragraph("Dialogo iniziale:")
doc.add_paragraph("\"Fermi. Distribuzione non autorizzata.\"")
doc.add_paragraph("Marcia:")
doc.add_paragraph("\"È pane, Rutilio.\"")
doc.add_paragraph("Rutilio:")
doc.add_paragraph("\"Appunto. Merce alimentare in movimento. Serve autorizzazione.\"")
doc.add_paragraph("Marcia:")
doc.add_paragraph("\"Da quando?\"")
doc.add_paragraph("Rutilio:")
doc.add_paragraph("\"Da quando la città ha iniziato ad andare a pezzi.\"")

doc.add_heading("Richiesta reale", 2)
doc.add_paragraph(
    "Le guardie vogliono:\n"
    "- una tangente in monete;\n"
    "- oppure una parte del carico;\n"
    "- oppure il nome di chi ha donato il pane."
)
doc.add_paragraph(
    "Il terzo punto è il più pericoloso, perché mette pressione sui bottegai che aiutano Marcia."
)

doc.add_heading("Frasi delle guardie", 2)
doc.add_paragraph("\"Nessuno vi impedisce di fare carità. Vi chiediamo solo di farla in modo ordinato.\"")
doc.add_paragraph("\"Lasciate due sacchi e passate. Così siamo tutti contenti.\"")
doc.add_paragraph("\"Oppure torniamo al mercato e chiediamo bottega per bottega chi vi ha dato questa roba.\"")

doc.add_heading("Reazione di Marcia", 2)
doc.add_paragraph("Marcia vorrebbe sfidarli, ma sa che una rissa può rovinare tutto.")
doc.add_paragraph(
    "\"Io posso cantare contro un uomo corrotto. Ma non posso sfamare la gente con una canzone se voi vi fate arrestare.\""
)
doc.add_paragraph(
    "Questo è importante: non deve spingere i player al fight. Deve lasciare scelta."
)

doc.add_heading("Fase 4 – Soluzioni possibili", 1)

doc.add_heading("1. Bribery", 2)
doc.add_paragraph("La soluzione più pragmatica. Non è moralmente pulita, ma funziona.")
doc.add_paragraph(
    "Costo consigliato: 5–10 monete d’argento, oppure una piccola parte del carico. "
    "Abbastanza da essere fastidioso, non devastante."
)
doc.add_paragraph("Diplomacy CD 12 + tangente: passano senza problemi.")
doc.add_paragraph("Diplomacy CD 15 + tangente bassa: passano, ma le guardie li insultano.")
doc.add_paragraph(
    "Sleight of Hand CD 14: possono far sembrare la tangente più alta di quanto sia, usando un sacchetto rumoroso ma con poche monete."
)
doc.add_paragraph("Rutilio, prendendo la tangente:")
doc.add_paragraph("\"Vedete? La legge funziona meglio quando tutti collaborano.\"")
doc.add_paragraph("Marcia dopo:")
doc.add_paragraph(
    "\"A volte per fare passare il pane devi ungere la porta. Non significa che la porta sia giusta.\""
)

doc.add_heading("2. Diplomazia senza pagare", 2)
doc.add_paragraph("Difficile, ma possibile.")
doc.add_paragraph("Diplomacy CD 17:")
doc.add_paragraph(
    "Successo: convincono le guardie che fermare il pane davanti a testimoni creerebbe più problemi che lasciarlo passare."
)
doc.add_paragraph(
    "Argomenti utili:\n"
    "- la folla potrebbe arrabbiarsi;\n"
    "- non è vendita, è carità;\n"
    "- bloccare cibo farà cattiva impressione;\n"
    "- Marcia può cantare la storia in piazza."
)
doc.add_paragraph("Rutilio:")
doc.add_paragraph("\"Passate. Ma oggi ho memoria corta. Domani potrei averla lunga.\"")

doc.add_heading("3. Intimidazione", 2)
doc.add_paragraph("Funziona, ma peggiora il rapporto con le guardie.")
doc.add_paragraph("Intimidation CD 15:")
doc.add_paragraph("Successo: le guardie si fanno da parte, ma si ricordano dei player.")
doc.add_paragraph("Fallimento: le guardie chiamano rinforzi o mettono mano alle armi.")
doc.add_paragraph("Marcia non approva del tutto:")
doc.add_paragraph(
    "\"Spaventare uomini corrotti è facile. Il difficile è non diventare la cosa che li sostituisce.\""
)

doc.add_heading("4. Inganno", 2)
doc.add_paragraph(
    "I player possono far passare il carico come:\n"
    "- consegna privata;\n"
    "- offerta religiosa;\n"
    "- scarti non commerciabili;\n"
    "- materiale per una taverna."
)
doc.add_paragraph("Bluff/Deception CD 15:")
doc.add_paragraph("Successo: le guardie esitano e lasciano passare.")
doc.add_paragraph("Con prova creativa o documenti falsi:")
doc.add_paragraph("Linguistics CD 14 per improvvisare una nota credibile.")
doc.add_paragraph("Sleight of Hand CD 13 per mostrare un sigillo o una carta senza farla leggere davvero.")

doc.add_heading("5. Passaggio alternativo", 2)
doc.add_paragraph("I player possono evitare il blocco passando da un vicolo stretto.")
doc.add_paragraph("Knowledge Local CD 13 o chiedere a un bambino dei vicoli.")
doc.add_paragraph("Athletics CD 12 per sollevare il carretto su un gradino o passaggio rotto.")
doc.add_paragraph("Stealth CD 14 per non attirare le guardie.")
doc.add_paragraph("Conseguenza: arrivano più tardi, ma senza pagare.")
doc.add_paragraph("Se falliscono: le guardie li intercettano in posizione peggiore.")

doc.add_heading("6. Combattimento", 2)
doc.add_paragraph(
    "Il fight parte se:\n"
    "- i player attaccano;\n"
    "- falliscono intimidazione in modo aggressivo;\n"
    "- le guardie cercano di sequestrare tutto;\n"
    "- Marcia viene afferrata o insultata pesantemente."
)

doc.add_paragraph(
    "Nemici:\n"
    "- 2 guardie corrotte;\n"
    "- 1 capoguardia Rutilio;\n"
    "- possibile rinforzo dopo 3 round se fanno troppo rumore."
)

doc.add_paragraph(
    "Tono:\n"
    "- non è eroico;\n"
    "- è una rissa sporca in strada;\n"
    "- la gente guarda dalle finestre;\n"
    "- se i player massacrano le guardie, Marcia si preoccupa."
)

doc.add_paragraph("Dialoghi durante il fight:")
doc.add_paragraph("\"È solo pane, idioti!\"")
doc.add_paragraph("\"Prendete il carretto!\"")
doc.add_paragraph("\"Non valgono una denuncia!\"")

doc.add_paragraph("Se le guardie stanno perdendo, una può gridare:")
doc.add_paragraph("\"Ci avevano detto solo di fermarla, non di morire!\"")
doc.add_paragraph(
    "Questo è un indizio utile: qualcuno voleva bloccare Marcia o controllare la distribuzione."
)

doc.add_heading("Fase 5 – Arrivo nei bassifondi", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Se superano il blocco, arrivano in una corte interna dei bassifondi. Le case sono strette, umide, troppo vicine. "
    "La gente non si ammassa subito: aspetta il cenno di Marcia. Questo mostra che lei è rispettata."
)
doc.add_paragraph(
    "Descrizione: quando il carretto entra nella corte, nessuno applaude. Nessuno urla. Le persone guardano prima Marcia, "
    "poi voi, poi il pane. Come se avessero paura che guardarlo troppo lo faccia sparire."
)

doc.add_heading("Distribuzione", 2)
doc.add_paragraph(
    "Marcia organizza la distribuzione con calma:\n"
    "- prima bambini;\n"
    "- poi anziani;\n"
    "- poi famiglie;\n"
    "- poi lavoratori."
)

doc.add_paragraph("Se i player aiutano bene:")
doc.add_paragraph("Diplomacy CD 12 per tenere ordine.")
doc.add_paragraph("Perception CD 13 per notare qualcuno troppo debole per mettersi in fila.")
doc.add_paragraph("Heal/Medicine CD 12 per individuare chi ha bisogno più urgente.")

doc.add_heading("Momento umano", 2)
doc.add_paragraph("Una donna anziana prende mezza pagnotta e dice:")
doc.add_paragraph("\"Dite alla cantante che oggi il piccolo dorme.\"")
doc.add_paragraph("Marcia risponde piano:")
doc.add_paragraph("\"No. Ditegli che domani canterà lui.\"")
doc.add_paragraph("Questo deve essere il premio emotivo della quest.")

doc.add_heading("Fase 6 – Chiusura con Marcia", 1)

doc.add_heading("Se i player hanno aiutato senza chiedere ricompensa", 2)
doc.add_paragraph("Marcia li guarda diversamente. Meno ironia, più fiducia.")
doc.add_paragraph("\"Non siete venuti qui per sembrare buoni. Questa è una differenza che noto.\"")
doc.add_paragraph("Oppure:")
doc.add_paragraph("\"Molti aiutano quando la folla guarda. Voi avete aiutato quando la folla aveva fame. Vale di più.\"")

doc.add_heading("Se hanno pagato la tangente", 2)
doc.add_paragraph("Marcia non li giudica troppo, se l’hanno fatto per far passare il cibo.")
doc.add_paragraph(
    "\"Non mi piace pagare uomini così. Ma stasera il pane è arrivato. Domani penseremo a chi ha messo il prezzo sulla strada.\""
)

doc.add_heading("Se hanno combattuto", 2)
doc.add_paragraph("Valuta come hanno combattuto.")
doc.add_paragraph("Se hanno usato forza moderata:")
doc.add_paragraph("\"Avete fatto rumore. Ma almeno il pane è arrivato.\"")
doc.add_paragraph("Se hanno ferito gravemente o umiliato le guardie:")
doc.add_paragraph(
    "\"Non confondete giustizia e sfogo. Una serve agli affamati. L’altro serve a voi.\""
)

doc.add_heading("Se hanno fallito", 2)
doc.add_paragraph("Se il carico viene sequestrato o disperso, Marcia è delusa ma non teatrale.")
doc.add_paragraph("\"La fame non aspetta il nostro prossimo tentativo.\"")
doc.add_paragraph("Se i player hanno provato davvero:")
doc.add_paragraph("\"Avete fatto quello che potevate. Non sempre basta. Ricordatevelo.\"")
doc.add_paragraph("Se hanno mollato presto:")
doc.add_paragraph("\"Non tutti sono fatti per le strade dove la gente ha bisogno.\"")

doc.add_heading("Esiti", 1)

doc.add_heading("Successo pieno", 2)
doc.add_paragraph(
    "Il pane arriva quasi tutto. Marcia guadagna fiducia nei player. I bassifondi li riconoscono come quelli che hanno aiutato col carretto."
)
doc.add_paragraph(
    "Effetto:\n"
    "- + fiducia Marcia;\n"
    "- piccoli NPC dei bassifondi più disponibili;\n"
    "- una futura testimonianza può arrivare più facilmente."
)

doc.add_heading("Successo sporco", 2)
doc.add_paragraph("Il pane arriva, ma con tangente, minacce o perdita parziale.")
doc.add_paragraph(
    "Effetto:\n"
    "- + fiducia Marcia moderata;\n"
    "- le guardie corrotte ricordano i player;\n"
    "- Rutilio può tornare come fastidio o informatore comprabile."
)

doc.add_heading("Fallimento", 2)
doc.add_paragraph("Il pane non arriva o arriva troppo poco.")
doc.add_paragraph(
    "Effetto:\n"
    "- Marcia non si fida di più, ma può rispettare il tentativo;\n"
    "- la situazione nei bassifondi peggiora leggermente;\n"
    "- se i player hanno peggiorato la scena, Marcia li giudica."
)

doc.add_heading("Fallimento violento", 2)
doc.add_paragraph("Le guardie vengono ferite gravemente, muore qualcuno o la scena diventa pubblica.")
doc.add_paragraph(
    "Effetto:\n"
    "- Marcia prende distanza;\n"
    "- la città può iniziare a parlare dei player come agitatori;\n"
    "- il governo può usare l’episodio come prova che la carità non autorizzata crea disordine."
)

doc.add_heading("Clues Summary", 1)

table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"
hdr = table.rows[0].cells
hdr[0].text = "Indizio"
hdr[1].text = "CD"
hdr[2].text = "Cosa sembra"
hdr[3].text = "Cosa implica"

rows = [
    ("Bottegaio spaventato", "13", "paura di problemi", "aiutare Marcia è già rischioso"),
    ("Uomo che osserva Marcia", "14–15", "curioso", "qualcuno tiene d’occhio le distribuzioni"),
    ("Guardie chiedono permesso nuovo", "nessuna", "burocrazia", "controllo informale sul cibo"),
    ("Tangente richiesta", "nessuna", "corruzione comune", "accesso al cibo monetizzato"),
    ("Ci avevano detto di fermarla", "fight", "guardie comprate", "Marcia è già considerata scomoda"),
    ("Folla ordinata nei bassifondi", "nessuna", "rispetto per Marcia", "lei ha influenza reale"),
]

for indizio, cd, sembra, implica in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = implica

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Non rendere questa quest troppo epica. È pane che deve arrivare prima del tramonto. Proprio per questo funziona: "
    "porta la crisi su scala umana. Il player non sta salvando Roma, sta aiutando una corte a cenare."
)
doc.add_paragraph(
    "Le guardie corrotte non devono sembrare boss. Sono sintomo del sistema: gente mediocre che usa una crisi per guadagnare "
    "o obbedisce a chi paga meglio."
)
doc.add_paragraph(
    "La bribery deve essere una soluzione valida, non un fallimento morale totale. In una città corrotta, a volte pagare una guardia "
    "è il modo più rapido per salvare chi ha fame. Però deve lasciare un sapore brutto."
)
doc.add_paragraph(
    "Marcia deve giudicare soprattutto l’intenzione e il metodo. Non pretende purezza. Pretende che i player non si divertano "
    "a schiacciare chi è più debole."
)
doc.add_paragraph("Feeling finale:")
doc.add_paragraph("\"Non abbiamo cambiato Roma. Ma stasera qualcuno mangia.\"")

doc.save("Day3_Pane_prima_del_tramonto.docx")
print("Documento creato: Day3_Pane_prima_del_tramonto.docx")