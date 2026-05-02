from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 2 Quest – Delayed Shipment, Mediation Needed", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è la quest principale del Giorno 2. Deve mostrare che i ritardi nei carichi non sono ancora percepiti "
    "come corruzione, ma come disorganizzazione, incompetenza o litigio tra mercanti. I player devono inizialmente pensare che i mercanti "
    "colpiti stiano esagerando o abbiano sbagliato procedura. Solo se proseguono oltre la mediazione devono capire il primo vero pattern: "
    "non tutti i carichi vengono trattati allo stesso modo."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Delayed shipment – mediation needed")
doc.add_paragraph(
    "Un carico regolarmente atteso non è stato consegnato nei tempi stabiliti. Si richiede presenza neutrale per chiarire una disputa "
    "tra mercanti e magazzini. Pagamento a mediazione conclusa."
)
doc.add_paragraph("Postata da: piccolo mercante non fedele a Varro.")
doc.add_paragraph("Pagamento: basso-medio.")
doc.add_paragraph("Durata prevista: 3 ore se chiusa in mediazione, 4–5 ore se investigata.")
doc.add_paragraph("Tono: commerciale, irritato, apparentemente banale.")

doc.add_heading("Fase 1 – Presa in carico della quest", 1)

doc.add_heading("Scena iniziale", 2)
doc.add_paragraph(
    "I player incontrano il richiedente presso un magazzino secondario, non al porto. Il luogo è pieno di casse ordinate, carrettieri in attesa "
    "e piccoli mercanti irritati. Non c’è panico. C’è burocrazia, frustrazione e gente che ha perso tempo e denaro."
)

doc.add_heading("NPC principale – Vibius Ennio", 2)
doc.add_paragraph(
    "Piccolo mercante di beni alimentari conservati e materiali da cucina. Non è povero, ma non ha protezioni alte. Sta perdendo clienti perché "
    "il suo carico non arriva."
)
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Non chiedo miracoli. Chiedo che qualcuno dica chiaramente chi ha sbagliato.\"")
doc.add_paragraph("\"Il carico era registrato. Il trasporto era pagato. Il magazzino era avvisato. Eppure, quando tocca a me, nessuno sa niente.\"")
doc.add_paragraph("\"Se ho torto, pago e sto zitto. Ma voglio che qualcuno lo dica davanti a tutti.\"")

doc.add_heading("Cosa si pensa sia successo", 2)
doc.add_paragraph(
    "- Il carico è in ritardo.\n"
    "- Probabilmente il mercante richiedente ha sbagliato registrazione.\n"
    "- Forse il carico è stato assegnato a un altro magazzino.\n"
    "- Forse il trasportatore ha perso tempo lungo la strada.\n"
    "- Non sembra un furto."
)

doc.add_heading("Prima impressione corretta per i player", 2)
doc.add_paragraph(
    "I player devono pensare: \"Sembra una disputa commerciale. Forse Vibius ha sbagliato qualcosa e vuole scaricare la colpa.\""
)

doc.add_heading("Primo punto osservazione", 2)
doc.add_paragraph(
    "Durante la presa in carico, un uomo seduto su alcune casse osserva la scena troppo a lungo."
)
doc.add_paragraph("Perception CD 14:")
doc.add_paragraph(
    "Successo: noti un uomo con mantello corto e mani pulite per essere un lavoratore. Sta guardando più voi che la discussione. "
    "Quando incrocia il tuo sguardo, si alza e si allontana senza fretta."
)
doc.add_paragraph("Se seguito o affrontato:")
doc.add_paragraph("\"Sto aspettando un carico, come tutti.\"")
doc.add_paragraph("Sense Motive CD 15: sta mentendo sul motivo per cui è lì, ma non sembra pronto a combattere.")
doc.add_paragraph("Se pressato troppo: si allontana verso una strada laterale e si perde nella folla.")

doc.add_heading("Fase 2 – Ascolto dei racconti discordanti", 1)

doc.add_paragraph(
    "Struttura: i player ascoltano almeno 7 racconti. Devono essere discordanti, incompleti e parziali. Alcuni devono far sembrare i mercanti "
    "colpiti incompetenti o lamentosi. Non ci deve essere un NPC che spiega il pattern."
)

doc.add_heading("Racconto 1 – Vibius Ennio, mercante colpito", 2)
doc.add_paragraph(
    "\"Il mio carico doveva arrivare ieri mattina. Ho pagato il trasporto, ho mandato due uomini al magazzino, ho registrato tutto. "
    "Poi mi dicono che non c’è spazio. Non c’è spazio? Per casse già previste?\""
)
doc.add_paragraph("Tono: frustrato, personale.")
doc.add_paragraph("Cosa suggerisce: il magazzino ha cambiato priorità.")
doc.add_paragraph("Percezione iniziale: Vibius potrebbe essere disorganizzato.")

doc.add_heading("Racconto 2 – Maro Silanus, mercante colpito", 2)
doc.add_paragraph(
    "\"Anche a me è successo. Prima mi dicono: aspetta. Poi: torna domani. Poi scopro che un altro carico è entrato al posto mio. "
    "Stessa merce, stesso settore. Ma il suo è entrato.\""
)
doc.add_paragraph("Tono: amareggiato.")
doc.add_paragraph("Cosa suggerisce: precedenza selettiva.")
doc.add_paragraph("Percezione iniziale: sta facendo paragoni senza prove.")

doc.add_heading("Racconto 3 – Lartius Vero, mercante colpito", 2)
doc.add_paragraph(
    "\"Io ho sbagliato una volta un timbro. Una volta. Da allora ogni mio carico viene controllato due volte. Però altri passano senza aprire una cassa.\""
)
doc.add_paragraph("Tono: paranoico, ma forse non del tutto.")
doc.add_paragraph("Cosa suggerisce: controlli mirati.")
doc.add_paragraph("Percezione iniziale: potrebbe avere cattiva reputazione.")

doc.add_heading("Racconto 4 – Titus Falco, mercante non colpito/fedele", 2)
doc.add_paragraph(
    "\"Consegne regolari da parte mia. Se i documenti sono corretti, i carichi arrivano. Forse qualcuno dovrebbe imparare a compilare meglio i registri.\""
)
doc.add_paragraph("Tono: calmo, superiore.")
doc.add_paragraph("Cosa suggerisce: i colpiti sono incompetenti.")
doc.add_paragraph("Verità parziale: Titus ha canali preferenziali.")

doc.add_heading("Racconto 5 – Publius Nerva, mercante non colpito/opportunista", 2)
doc.add_paragraph(
    "\"I ritardi capitano. Ultimamente più spesso, certo. Ma io non ho avuto problemi seri. Forse perché non lavoro con trasportatori improvvisati.\""
)
doc.add_paragraph("Tono: diplomatico.")
doc.add_paragraph("Cosa suggerisce: problema di qualità dei contatti.")
doc.add_paragraph("Verità parziale: sa che alcuni carichi vengono trattati meglio, ma non vuole parlarne.")

doc.add_heading("Racconto 6 – Magazziniere addetto ai turni", 2)
doc.add_paragraph(
    "\"Noi seguiamo l’ordine che ci danno. Se arriva una nota di priorità, quel carico passa prima. Non decido io.\""
)
doc.add_paragraph("Tono: pratico, difensivo.")
doc.add_paragraph("Cosa suggerisce: esiste una priorità, ma sembra normale.")
doc.add_paragraph("Punto chiave: \"nota di priorità\".")

doc.add_heading("Racconto 7 – Carrettiere", 2)
doc.add_paragraph(
    "\"Io porto dove mi dicono. Ieri ho aspettato due ore con Vibius, poi mi hanno mandato via. Dopo dieci minuti hanno fatto entrare un altro carro. "
    "Non so di chi fosse. Aveva più sigilli del solito.\""
)
doc.add_paragraph("Tono: stanco, non coinvolto.")
doc.add_paragraph("Cosa suggerisce: carichi simili trattati diversamente.")
doc.add_paragraph("Percezione iniziale: forse non ha visto bene.")

doc.add_heading("Racconto 8 opzionale – Scriba di magazzino", 2)
doc.add_paragraph(
    "\"Sulla carta è tutto regolare. Il carico di Vibius non è stato respinto. È stato rinviato. Sono cose diverse.\""
)
doc.add_paragraph("Tono: burocratico.")
doc.add_paragraph("Cosa suggerisce: cavillo amministrativo.")
doc.add_paragraph("Importante: non sta necessariamente mentendo.")

doc.add_heading("Fase 3.0 – I player decidono di proseguire", 1)

doc.add_paragraph(
    "Obiettivo: se i player non si accontentano della mediazione, vanno nei luoghi citati: magazzini, zona carovane, zona scarico interna. "
    "Non al porto. Devono raccogliere prove per capire che alcuni carichi hanno precedenza sistematica."
)
doc.add_paragraph(
    "Devono visitare almeno: luogo del mercante colpito Vibius, luogo di un secondo mercante colpito, luogo di un mercante non colpito/fedele."
)

doc.add_heading("Luogo 1 – Magazzino assegnato a Vibius", 2)
doc.add_paragraph(
    "Descrizione: magazzino secondario, ordinato ma pieno. Le casse di Vibius non ci sono. Lo spazio dove dovevano andare è occupato da merci simili, "
    "ma con sigilli diversi."
)

doc.add_heading("Prova 1 – Spazio occupato da altro carico", 3)
doc.add_paragraph("Investigation CD 12:")
doc.add_paragraph("Successo: lo spazio riservato a Vibius non è vuoto. È stato riempito da un altro carico dopo l’orario previsto.")
doc.add_paragraph("Con CD 15: il carico sostitutivo è entrato dopo, ma risulta registrato come prioritario.")

doc.add_heading("Prova 2 – Registro dei turni", 3)
doc.add_paragraph("Linguistics / Professione scriba / Knowledge local CD 14:")
doc.add_paragraph("Successo: il registro non dice “respinto”. Dice “rinviato per priorità superiore”.")
doc.add_paragraph("Con CD 17: la formula è troppo precisa per essere casuale. Sembra una dicitura usata più volte.")

doc.add_heading("Prova 3 opzionale – Rapidità di Mano", 3)
doc.add_paragraph("Sleight of Hand CD 15:")
doc.add_paragraph("Successo: i player riescono a copiare rapidamente una nota di priorità senza farsi vedere.")
doc.add_paragraph("Fallimento: lo scriba nota il gesto e chiude subito il registro.")

doc.add_heading("Luogo 2 – Zona carovane di Maro Silanus", 2)
doc.add_paragraph(
    "Descrizione: area di scarico per merci provenienti dalle strade interne. Carri fermi, animali stanchi, uomini irritati. "
    "Qui non c’è furto: c’è attesa forzata."
)

doc.add_heading("Prova 1 – Carro rimasto fuori turno", 3)
doc.add_paragraph("Perception CD 13:")
doc.add_paragraph("Successo: il carro di Maro è ancora lì, con il carico coperto e legato. Non sembra scaricato né ispezionato.")

doc.add_heading("Prova 2 – Ordine di ingresso alterato", 3)
doc.add_paragraph("Sense Motive su capocarovana CD 14:")
doc.add_paragraph("Successo: il capocarovana è arrabbiato, ma non con Maro. Sembra convinto che qualcuno abbia cambiato l’ordine dall’alto.")
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Noi eravamo i prossimi. Poi arriva uno con una tavoletta sigillata e tutti cambiano faccia.\"")

doc.add_heading("Prova 3 – Sigillo di priorità", 3)
doc.add_paragraph("Investigation CD 15:")
doc.add_paragraph("Successo: su una tavoletta di smistamento notate un segno aggiunto dopo la registrazione iniziale. Non è un errore: è una modifica.")

doc.add_heading("Luogo 3 – Zona scarico interna di Titus Falco, mercante fedele/non colpito", 2)
doc.add_paragraph(
    "Descrizione: questa zona è più pulita, più controllata. Meno persone urlano, meno carri aspettano. Il carico di Titus è stato scaricato senza problemi."
)

doc.add_heading("Prova 1 – Documenti perfettamente in ordine", 3)
doc.add_paragraph("Investigation CD 12:")
doc.add_paragraph("Successo: i documenti sono completi, sigillati e approvati. Tutto appare regolare.")
doc.add_paragraph("Con CD 16: sono fin troppo completi rispetto agli altri. Ci sono autorizzazioni che gli altri mercanti non avevano.")

doc.add_heading("Prova 2 – Reazione dei lavoratori", 3)
doc.add_paragraph("Sense Motive CD 14:")
doc.add_paragraph("Successo: i lavoratori sembrano più cauti quando parlano di Titus. Non lo ammirano: lo evitano.")
doc.add_paragraph("Dialogo breve di un lavoratore, se persuaso:")
doc.add_paragraph("\"Con certi carichi non fai domande. Li scarichi e basta.\"")

doc.add_heading("Prova 3 – Priorità scritta", 3)
doc.add_paragraph("Perception CD 15:")
doc.add_paragraph("Successo: su una tavoletta di consegna vedete una piccola annotazione: “precedenza concessa”.")
doc.add_paragraph("Knowledge local CD 16:")
doc.add_paragraph("La formula sembra amministrativa, ma non è una formula standard governativa.")

doc.add_heading("Secondo punto osservazione", 2)
doc.add_paragraph(
    "Dopo che i player hanno visitato almeno due luoghi, qualcuno li segue da distanza maggiore."
)
doc.add_paragraph("Perception CD 18:")
doc.add_paragraph(
    "Successo: tra i carretti e le colonne dei magazzini, noti lo stesso mantello scuro comparire due volte in punti diversi. "
    "Non guarda mai direttamente verso di voi, ma si ferma quando vi fermate."
)
doc.add_paragraph("Se i player provano a intercettarlo:")
doc.add_paragraph("L’uomo accelera senza correre. Cerca la folla, non il confronto.")
doc.add_paragraph("Se bloccato:")
doc.add_paragraph("\"State facendo domande a gente che non vuole rispondere.\"")
doc.add_paragraph("Se intimidito:")
doc.add_paragraph("\"Io guardo. Altri decidono.\"")
doc.add_paragraph("Se attaccato, non combatte fino alla morte. Cerca di fuggire. È un osservatore di Aulus/Varro, non un boss.")

doc.add_heading("Fase 3.1 – I player decidono di non continuare", 1)

doc.add_heading("Innesco", 2)
doc.add_paragraph(
    "I player ascoltano i racconti e concludono che i mercanti colpiti hanno sbagliato registri, turni o procedure. "
    "Se lo dicono apertamente davanti agli altri, la situazione si scalda."
)

doc.add_heading("Dialogo acceso", 2)
doc.add_paragraph("Vibius:")
doc.add_paragraph(
    "\"Quindi è colpa mia? Io pago il trasporto, pago il magazzino, pago il turno, e quando il carico sparisce dietro una parola scritta su una tavoletta è colpa mia?\""
)
doc.add_paragraph("Maro:")
doc.add_paragraph("\"Certo. Sempre colpa nostra. Mai di chi entra prima. Mai di chi ha il sigillo giusto.\"")
doc.add_paragraph("Titus Falco, freddo:")
doc.add_paragraph("\"Chi lavora con ordine riceve ordine. Gli altri ricevono conseguenze.\"")
doc.add_paragraph("Questa frase deve sembrare arrogante, ma non confessione.")

doc.add_heading("Se i player non placano la scena", 2)
doc.add_paragraph("Dopo qualche minuto arriva una pattuglia cittadina o guardie di magazzino.")
doc.add_paragraph("Capoguardia:")
doc.add_paragraph("\"Basta. Questa è una disputa commerciale, non una rissa da strada.\"")
doc.add_paragraph("Se i player insistono:")
doc.add_paragraph("\"O ve ne andate voi, o vi accompagniamo noi.\"")

doc.add_heading("Prove per placare", 2)
doc.add_paragraph("Diplomacy CD 14: abbassano i toni, nessuna conseguenza.")
doc.add_paragraph("Intimidation CD 15: la folla si disperde, ma i mercanti colpiti li odiano.")
doc.add_paragraph("Perform / Oratoria CD 15: possono ridicolizzare la disputa e chiuderla senza violenza.")
doc.add_paragraph("Fallimento: arrivano guardie, la quest si chiude male.")

doc.add_heading("Esito", 2)
doc.add_paragraph(
    "I player se ne vanno. Possono ricevere una ricompensa minima per aver “ascoltato le parti”, ma Vibius è furioso e non li considera affidabili. "
    "Il sistema prosegue indisturbato."
)

doc.add_heading("Fase 4.0 – Realizzazione se hanno proseguito", 1)

doc.add_heading("Cosa dovrebbero capire", 2)
doc.add_paragraph(
    "Dopo aver confrontato racconti e luoghi, i player non hanno prove di corruzione, ma hanno un pattern:"
)
doc.add_paragraph(
    "- I carichi non sono semplicemente in ritardo.\n"
    "- Alcuni carichi vengono rinviati.\n"
    "- Altri, simili, passano subito.\n"
    "- La parola “priorità” compare più volte.\n"
    "- I mercanti non colpiti hanno documenti più completi o sigilli migliori.\n"
    "- I lavoratori non decidono davvero l’ordine."
)
doc.add_paragraph("Conclusione corretta:")
doc.add_paragraph("\"Ci sono carichi e CARICHI. Alcuni hanno la precedenza.\"")
doc.add_paragraph(
    "Non devono ancora arrivare a Varro, Aulus, Cassian, pizzo o controllo economico completo."
)

doc.add_heading("Confronto finale con Vibius", 2)
doc.add_paragraph("Se tornano con prove deboli ma coerenti:")
doc.add_paragraph("\"Quindi non sono pazzo.\"")
doc.add_paragraph("Se i player dicono che alcuni carichi hanno precedenza:")
doc.add_paragraph("\"E chi decide? Perché non è scritto da nessuna parte chi decide.\"")
doc.add_paragraph("Questa è la domanda giusta. Non dare ancora risposta.")

doc.add_heading("Pagamento", 2)
doc.add_paragraph("Vibius paga pieno se i player hanno portato almeno 2 prove concrete. Se hanno solo sospetti, paga metà ma resta grato.")

doc.add_heading("Fase 4.1 – Se hanno incolpato i mercanti colpiti", 1)

doc.add_heading("Chiusura", 2)
doc.add_paragraph(
    "I player se ne vanno dopo aver concluso che il problema è cattiva gestione dei mercanti colpiti. "
    "Le guardie o i magazzinieri chiudono la disputa."
)

doc.add_heading("Conseguenza leggera", 2)
doc.add_paragraph(
    "Il giorno dopo:\n"
    "- Vibius non parla più volentieri con loro.\n"
    "- Titus Falco li tratta con sottile rispetto.\n"
    "- Nei magazzini la parola “priorità” compare ancora, ma nessuno la spiega.\n"
    "- I mercanti colpiti iniziano a perdere terreno."
)

doc.add_heading("Feeling finale", 2)
doc.add_paragraph("\"Abbiamo chiuso la lite. Non siamo sicuri di aver risolto il problema.\"")

doc.add_heading("Clues Summary", 1)

table = doc.add_table(rows=1, cols=5)
table.style = "Table Grid"
hdr = table.rows[0].cells
hdr[0].text = "Indizio"
hdr[1].text = "CD"
hdr[2].text = "Tipo"
hdr[3].text = "Cosa sembra"
hdr[4].text = "Cosa implica"

rows = [
    ("Racconti discordanti", "nessuna", "sociale", "confusione tra mercanti", "sistema non visibile"),
    ("Nota di priorità", "12–14", "testimonianza", "procedura normale", "precedenza selettiva"),
    ("Spazio di Vibius occupato", "12–15", "fisico/logistico", "errore magazzino", "carico sostituito"),
    ("Registro “rinviato”", "14–17", "documento", "cavillo", "formula ricorrente"),
    ("Carro di Maro fermo", "13", "fisico", "ritardo", "blocco selettivo"),
    ("Tavoletta modificata", "15", "documento", "correzione", "priorità aggiunta dopo"),
    ("Documenti di Titus troppo completi", "12–16", "documento", "efficienza", "canale preferenziale"),
    ("Lavoratori cauti con Titus", "14", "sociale", "rispetto", "paura / abitudine"),
    ("Osservatore 1", "14", "percezione", "curioso", "controllo leggero"),
    ("Osservatore 2", "18", "percezione", "pedinamento", "interesse di Varro / Aulus"),
]

for indizio, cd, tipo, sembra, implica in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = tipo
    cells[3].text = sembra
    cells[4].text = implica

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest funziona solo se all’inizio sembra davvero colpa dei mercanti colpiti. Non fare Vibius troppo vittima. "
    "Deve essere irritante, insistente, forse anche antipatico. I mercanti fedeli devono sembrare più professionali, non palesemente corrotti. "
    "Titus Falco deve sembrare uno che “sa lavorare”, non un criminale."
)
doc.add_paragraph(
    "Il punto non è dare una prova. Il punto è far nascere un confronto: chi segue le stesse regole non riceve lo stesso trattamento."
)
doc.add_paragraph(
    "Non usare il porto. Questa quest deve spostare il focus su magazzini, carovane e logistica interna, così non sembra una ripetizione della Missing Cargo."
)
doc.add_paragraph(
    "Se i player mollano presto, va bene. Il fallimento non deve bloccare la campagna. Deve solo far avanzare il sistema senza opposizione."
)
doc.add_paragraph("Feeling finale se investigano:")
doc.add_paragraph("\"Non è un ritardo. È una precedenza data a qualcun altro.\"")
doc.add_paragraph("Feeling finale se non investigano:")
doc.add_paragraph("\"Forse era solo una lite commerciale. Ma la lite non ha risolto nulla.\"")

doc.save("Day2_Delayed_Shipment_Mediation_Needed.docx")
print("Documento creato: Day2_Delayed_Shipment_Mediation_Needed.docx")