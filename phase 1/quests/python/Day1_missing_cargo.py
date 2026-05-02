from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Base style
style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

# Title
title = doc.add_heading("Giorno 1 Quest – Missing Cargo from the Docks", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Ruolo della quest: questa è la quest principale di apertura. Deve sembrare un furto portuale ordinario, "
    "con qualche dettaglio fuori posto. Non deve far capire Varro, Aulus o il culto. Deve solo lasciare ai player "
    "la sensazione che probabilmente sia un furto, ma che qualcosa non torni."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Cargo missing at the docks – payment on recovery")
doc.add_paragraph(
    "Un carico scaricato al porto non è mai arrivato al magazzino assegnato. Si richiede verifica discreta presso "
    "il molo commerciale. Pagamento garantito alla conferma della perdita o al recupero del carico."
)
doc.add_paragraph("Postata da: Gilda dei Mercanti / amministrazione portuale.")
doc.add_paragraph("Pagamento: basso-buono, abbastanza per attirare ma non sospetto.")
doc.add_paragraph("Durata prevista: 3–4 ore.")

doc.add_heading("Fase 1 – Investigazione al porto", 1)
doc.add_paragraph(
    "Obiettivo: far girare i player tra porto, molo e dintorni del Veliero. Devono capire che il porto è caotico, "
    "tutti lavorano, nessuno guarda davvero nulla."
)

doc.add_heading("Luoghi", 2)
doc.add_paragraph("- Porto principale\n- Area attorno al Veliero\n- Molo commerciale\n- Zona scarico merci\n- Nave La Chimera di Giada")

doc.add_heading("NPC interrogabili", 2)

doc.add_heading("Scaricatore stanco", 3)
doc.add_paragraph(
    "\"Io guardo le mie casse, non quelle degli altri. Se inizi a contare tutto il porto, ti ritrovano morto di fatica prima di sera.\""
)
doc.add_paragraph("Sa poco. Conferma solo che c’era molto lavoro.")

doc.add_heading("Pescivendolo vicino al molo", 3)
doc.add_paragraph(
    "\"Di notte? Sì, ho sentito rumore. Ma al porto c’è sempre rumore. Casse, corde, bestemmie... che volete che vi dica?\""
)
doc.add_paragraph("Può confermare che il lavoro è andato avanti anche dopo il tramonto.")

doc.add_heading("Magazziniere ufficiale", 3)
doc.add_paragraph("È quello utile.")
doc.add_paragraph(
    "\"Quel carico? È stato scaricato dalla Chimera di Giada. Almeno così dice il registro. Nave arrivata tardi, scarico iniziato fuori orario.\""
)
doc.add_paragraph("Se interrogato meglio:")
doc.add_paragraph(
    "\"Non è strano scaricare tardi se una nave arriva tardi. È fastidioso, non strano.\""
)

doc.add_heading("La Chimera di Giada", 2)
doc.add_paragraph(
    "Nave mercantile straniera, non losca. I marinai sono stanchi, irritati, vogliono solo finire."
)

doc.add_heading("Capitano / nostromo", 3)
doc.add_paragraph(
    "\"Abbiamo scaricato quello che ci è stato detto di scaricare. Non controlliamo ogni cassa una volta che tocca il molo.\""
)

doc.add_heading("Marinaio comune", 3)
doc.add_paragraph(
    "\"C’erano magazzinieri, scaricatori, gente della Gilda. Noi portiamo giù le casse, loro le contano.\""
)

doc.add_heading("Marinaio utile", 3)
doc.add_paragraph("Questo è l’unico che dà l’informazione importante:")
doc.add_paragraph(
    "\"Siamo arrivati tardi. Lo scarico è iniziato di notte. Non capita spesso, ma capita. Con poca luce e tanta fretta, nessuno si mette a guardare ogni marchio.\""
)

doc.add_heading("Informazione importante della fase", 2)
doc.add_paragraph(
    "I marinai non lavorano mai completamente da soli. Di norma scaricano i carichi, i magazzinieri censiscono, "
    "altri magazzinieri aiutano a smistare e qualcuno assegna le casse alle zone corrette. Questa informazione serve dopo, "
    "ma non deve suonare come una rivelazione."
)

doc.add_heading("Fase 2 – Ricerca di indizi", 1)
doc.add_paragraph(
    "I marinai mostrano ai player il punto dove il carico sarebbe stato scaricato, poi tornano al lavoro. "
    "Lascia i player soli nella zona."
)
doc.add_paragraph(
    "Descrizione: il punto indicato è un tratto largo del molo, vicino a una zona di scarico laterale. "
    "Ci sono segni di passaggio, schegge di legno, impronte confuse e tracce lasciate da casse trascinate. "
    "Nulla salta subito all’occhio come prova definitiva. Sembra più un angolo disordinato del porto che una scena del crimine."
)

doc.add_heading("Prove e indizi", 2)

doc.add_heading("1. Area di scarico sbagliata", 3)
doc.add_paragraph("Prova: Intelligenza (Investigation) o Saggezza (Survival), CD 12.")
doc.add_paragraph(
    "Successo: notate che questa zona non sembra adatta a carichi pesanti di pietra o metallo. I solchi, i residui "
    "e la disposizione dello spazio sembrano più compatibili con casse alimentari o merci leggere."
)
doc.add_paragraph("Interpretazione probabile: errore logistico, carico spostato di fretta, scarico confuso per via della notte.")
doc.add_paragraph("Verità nascosta: il carico è stato volutamente messo in una zona dove fosse più facile spostarlo verso il mare.")

doc.add_heading("2. Tracce di pietra rovinata verso il bordo", 3)
doc.add_paragraph("Prova: Intelligenza (Investigation), CD 14.")
doc.add_paragraph(
    "Successo: lungo le assi e vicino al bordo del molo trovate piccoli frammenti di pietra scheggiata e graffi profondi, "
    "come se qualcosa di duro fosse stato trascinato e poi spinto oltre il limite."
)
doc.add_paragraph(
    "Con CD 16 o superiore: non sembra una caduta accidentale. Qualcuno ha spostato il carico fino al bordo."
)
doc.add_paragraph("Interpretazione probabile: ladri maldestri, carico caduto, qualcuno ha buttato via prove.")
doc.add_paragraph("Verità nascosta: il carico è stato gettato in mare.")

doc.add_heading("3. Sigilli mercantili marchiati a fuoco", 3)
doc.add_paragraph("Prova: nessuna per notarli; Intelligenza (History/Locale), CD 10 per interpretarli.")
doc.add_paragraph(
    "Descrizione: su alcune assi e frammenti di cassa vedete resti di marchi mercantili impressi a fuoco. "
    "Sono sigilli normali, usati per indicare proprietà e destinazione del carico."
)
doc.add_paragraph("Successo: sono marchi comuni della Gilda dei Mercanti. Nulla di illegale o strano.")
doc.add_paragraph(
    "Con CD 15: alcuni marchi sembrano corretti, ma la disposizione delle casse non corrisponde bene alla zona di scarico."
)
doc.add_paragraph("Interpretazione probabile: errore di smistamento, furto interno, cattiva gestione della Gilda.")

doc.add_heading("4. Traccia quasi invisibile di carboncino", 3)
doc.add_paragraph("Prova: Saggezza (Perception), CD 18.")
doc.add_paragraph(
    "Successo: sotto al punto dove doveva trovarsi una delle casse, notate una traccia scura quasi cancellata. "
    "Sembra carboncino sfregato via dal legno."
)
doc.add_paragraph("Se i player esaminano meglio: Intelligenza (Investigation), CD 20.")
doc.add_paragraph(
    "Successo: la macchia non è casuale. Potrebbe essere il resto di un segno disegnato sotto una cassa, "
    "ma è troppo rovinato per ricostruirlo."
)
doc.add_paragraph("Importante: non dire \"simbolo del culto\".")
doc.add_paragraph("Interpretazione probabile: marchio di scarico, segno lasciato da ladri, sporco del porto.")
doc.add_paragraph("Verità nascosta: era il simbolo disegnato sulla cassa indicata dall’uomo incappucciato.")

doc.add_heading("5. Pezzi di legno rotto e schegge", 3)
doc.add_paragraph("Prova: Saggezza (Perception), CD 10.")
doc.add_paragraph(
    "Successo: trovate schegge di legno sparse vicino alle assi del molo. Alcune sembrano provenire da una cassa rotta o forzata."
)
doc.add_paragraph("Prova aggiuntiva: Intelligenza (Investigation), CD 13.")
doc.add_paragraph(
    "Successo: le schegge sembrano più compatibili con una cassa danneggiata durante il trasporto o aperta in fretta."
)
doc.add_paragraph("Interpretazione probabile: furto classico, carico aperto e svuotato.")
doc.add_paragraph("Funzione al tavolo: questo deve essere l’indizio normale, quello che porta verso l’idea del furto.")

doc.add_heading("6. Pezzo di stoffa nera strappata", 3)
doc.add_paragraph("Prova: Saggezza (Perception), CD 13.")
doc.add_paragraph(
    "Successo: attaccato a una trave del molo trovate un piccolo lembo di stoffa nera, strappato di netto."
)
doc.add_paragraph("Per capire la qualità: Intelligenza (Investigation) o Saggezza (Insight), CD 15.")
doc.add_paragraph(
    "Successo: non è stoffa da scaricatore o marinaio. È tessuto buono, morbido, probabilmente parte di un mantello o di un abito costoso."
)
doc.add_paragraph("Per collegarla a ceto sociale: Intelligenza (History/Locale), CD 17.")
doc.add_paragraph(
    "Successo: stoffe così sono più comuni tra nobili, funzionari, ricchi mercanti o figure cerimoniali. "
    "Non è impossibile trovarla al porto, ma è fuori posto."
)
doc.add_paragraph(
    "Se i player chiedono se è religiosa: potrebbe esserlo, ma non avete abbastanza per dirlo. "
    "Potrebbe anche essere semplicemente abito di pregio."
)
doc.add_paragraph("Interpretazione probabile: ladro nobile, uomo ricco coinvolto, funzionario corrotto, falso indizio.")
doc.add_paragraph("Verità nascosta: l’uomo di Aulus è stato pagato/corrotto con quella stoffa da un uomo incappucciato.")

doc.add_heading("7. Tracce seguibili verso una zona laterale", 3)
doc.add_paragraph("Prova: Saggezza (Survival), CD 12.")
doc.add_paragraph(
    "Successo: le tracce di trascinamento non vanno verso il magazzino corretto. Si spostano verso una zona meno illuminata del molo."
)
doc.add_paragraph("Con CD 16: a un certo punto le tracce si confondono con il traffico normale del porto. Non potete seguirle oltre con certezza.")
doc.add_paragraph("Funzione: deve dare movimento alla scena, ma non portare subito alla verità.")

doc.add_heading("Risultato corretto della fase", 2)
doc.add_paragraph(
    "I player possono capire che il carico è stato spostato, probabilmente non è stato rubato in modo normale, "
    "c’è stato un errore o una manipolazione logistica, qualcuno potrebbe aver buttato il carico in mare, "
    "e un individuo non comune potrebbe essere passato di lì."
)
doc.add_paragraph(
    "Non possono capire Aulus, Varro, il culto, l’uomo incappucciato, il simbolo del culto o la motivazione reale."
)

doc.add_heading("Fase 3 – Confronto con magazzinieri ubriachi", 1)
doc.add_paragraph(
    "Innesco: mentre i player investigano troppo a lungo o parlano di furto interno, arrivano alcuni magazzinieri ubriachi e diffidenti."
)
doc.add_paragraph(
    "Descrizione: tre uomini si avvicinano barcollando appena. Hanno mani grosse, vestiti da lavoro e l’odore acre di vino scadente addosso. "
    "Non sembrano guardie, ma si muovono come gente abituata a essere ascoltata almeno in questa parte del porto."
)

doc.add_heading("Tono", 2)
doc.add_paragraph(
    "Devono sembrare sospetti, ma non devono essere i veri colpevoli principali. Sono gente del porto, arrabbiata con gli stranieri, "
    "pronta a menare le mani."
)

doc.add_heading("Dialoghi", 2)
doc.add_paragraph("\"Avete finito di ficcare il naso?\"")
doc.add_paragraph("\"Questa è roba del porto. Tornatevene da dove siete venuti.\"")
doc.add_paragraph("\"Arrivano da Milano e pensano di capire Roma in un giorno.\"")
doc.add_paragraph(
    "Se nel party c’è un personaggio di razza molto insolita, prendono di mira lui. Evita gli elfi come bersaglio speciale, "
    "perché in questa città il problema sociale principale non sono loro. Più adatti: orchi/mezzorchi, tiefling, dragonborn o razze molto rare."
)
doc.add_paragraph("Battuta verso mezzorco/orco:")
doc.add_paragraph("\"Ecco, appunto. Prima ci rubate i posti nelle guarnigioni, ora pure le domande venite a fare.\"")
doc.add_paragraph("Se provocati, uno sputa ai piedi o addosso al personaggio.")

doc.add_heading("Possibili risposte dei player", 2)

doc.add_heading("Se parlano con calma", 3)
doc.add_paragraph("I magazzinieri non aiutano molto.")
doc.add_paragraph("\"Noi non abbiamo visto niente.\"")
doc.add_paragraph("\"Di notte lavorano tutti. Se mancava qualcuno, chiedete ai registri.\"")
doc.add_paragraph("\"E comunque non vi dobbiamo niente.\"")

doc.add_heading("Se intimiditi", 3)
doc.add_paragraph("Prova: Carisma (Intimidation), CD 14.")
doc.add_paragraph(
    "Successo: uno si irrigidisce e dice: \"C’era gente che non conoscevo, va bene? Ma al porto capita. Specialmente di notte.\""
)
doc.add_paragraph("Non sa abbastanza per dire altro.")

doc.add_heading("Se persuasi", 3)
doc.add_paragraph("Prova: Carisma (Persuasion), CD 15.")
doc.add_paragraph(
    "Successo: \"Una faccia nuova l’ho vista. Vestito come uno di noi, ma troppo pulito. Mani senza calli. Non mi è piaciuto.\""
)
doc.add_paragraph("Questo punta al falso magazziniere, ma non lo identifica.")

doc.add_paragraph("Se i player insistono o reagiscono male, parte il combattimento.")

doc.add_heading("Combattimento", 2)
doc.add_paragraph("Nemici iniziali: 3 magazzinieri ubriachi.")
doc.add_paragraph(
    "Stile: attacchi rozzi, pugni, bastoni, ganci da carico. Non combattono per uccidere. Morale bassa."
)

doc.add_heading("A metà combattimento", 3)
doc.add_paragraph("Dopo 2 round, arriva un quarto uomo.")
doc.add_paragraph(
    "Descrizione: dal lato del molo arriva un uomo che non barcolla. Non urla. Non chiede cosa stia succedendo. "
    "Guarda prima voi, poi il punto dello scarico, poi i magazzinieri. Solo dopo mette mano all’arma."
)
doc.add_paragraph("Questo è un uomo di Aulus. Era nei dintorni perché quel punto è delicato.")

doc.add_heading("Uomo di Aulus", 3)
doc.add_paragraph(
    "Caratteristiche narrative: più addestrato, meno emotivo, cerca di chiudere la scena rapidamente. "
    "Non vuole uccidere per forza, ma è disposto a ferire."
)
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Basta rumore.\"")
doc.add_paragraph("\"Avete visto abbastanza.\"")
doc.add_paragraph("\"Andatevene finché potete ancora farlo camminando.\"")
doc.add_paragraph("Se viene ferito o messo in difficoltà:")
doc.add_paragraph("\"Non ne vale la pena. Lasciateli.\"")
doc.add_paragraph("Può ritirarsi se la situazione peggiora.")

doc.add_heading("Se catturato", 3)
doc.add_paragraph("Non deve rivelare troppo.")
doc.add_paragraph("\"Sono stato mandato a controllare che nessuno facesse casino.\"")
doc.add_paragraph("Se pressato:")
doc.add_paragraph("\"Ordini. Io ricevo ordini.\"")
doc.add_paragraph("Se chiedono da chi:")
doc.add_paragraph("\"Da gente che paga meglio di voi.\"")
doc.add_paragraph("Non dice Aulus, Varro o culto.")
doc.add_paragraph("Insight CD 14: sta dicendo la verità sul non sapere il quadro completo.")
doc.add_paragraph(
    "Intimidation CD 18: rivela che non era lì per rubare, ma per \"controllare che il lavoro restasse finito\"."
)
doc.add_paragraph("Questo è il massimo che può dire.")

doc.add_heading("Fase 4 – Rientro / Ricompensa", 1)
doc.add_paragraph(
    "I player possono tornare alla Gilda, tornare in taverna, continuare a fare domande al porto o seguire piste deboli, "
    "ma senza risoluzione completa."
)
doc.add_paragraph(
    "La ricompensa viene data anche se non recuperano il carico, purché confermino che il carico è effettivamente sparito, "
    "probabilmente non è un semplice errore di registrazione, e c’è stato movimento non autorizzato."
)

doc.add_heading("Dialogo del referente della Gilda", 2)
doc.add_paragraph("\"Quindi il carico è perso.\"")
doc.add_paragraph("Se i player dicono \"probabilmente buttato in mare\":")
doc.add_paragraph("\"Buttato? Per quale motivo qualcuno dovrebbe buttare via merce buona?\"")
doc.add_paragraph("Se citano stoffa nera o tracce strane:")
doc.add_paragraph("\"Al porto passa ogni genere di persona. Non costruirei castelli su un pezzo di stoffa.\"")
doc.add_paragraph("Se citano uomini sospetti:")
doc.add_paragraph("\"Il porto è pieno di uomini sospetti.\"")

doc.add_heading("Ricompensa", 2)
doc.add_paragraph(
    "Pagamento pieno se hanno investigato, trovato almeno 2 indizi e confermato la perdita."
)
doc.add_paragraph(
    "Pagamento ridotto se hanno fatto caos, picchiato magazzinieri senza motivo o solo detto \"è sparito\" senza prove."
)

doc.add_heading("Clues summary per il DM", 1)

table = doc.add_table(rows=1, cols=4)
table.style = "Table Grid"
hdr = table.rows[0].cells
hdr[0].text = "Indizio"
hdr[1].text = "CD"
hdr[2].text = "Cosa sembra"
hdr[3].text = "Verità"

rows = [
    ("Area scarico sbagliata", "12", "Errore logistico", "Scelta intenzionale"),
    ("Frammenti pietra/graffi", "14–16", "Carico caduto o spostato", "Gettato in mare"),
    ("Sigilli mercantili", "10–15", "Carico regolare", "Copertura normale"),
    ("Carboncino sotto cassa", "18–20", "Sporco o segno rovinato", "Simbolo occulto"),
    ("Schegge di legno", "10–13", "Furto classico", "Rumore / misdirection"),
    ("Stoffa nera pregiata", "13–17", "Nobile o funzionario coinvolto", "Pagamento dell’uomo incappucciato"),
    ("Faccia nuova al porto", "Persuasion 15", "Falso lavoratore", "Uomo di Aulus"),
]

for indizio, cd, sembra, verita in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = verita

doc.add_heading("DM Notes", 1)

doc.add_heading("Cosa deve capire il party", 2)
doc.add_paragraph(
    "Alla fine dovrebbero pensare: \"Questo non è stato un furto pulito. Qualcuno ha spostato il carico, forse lo ha buttato in mare. "
    "C’è qualcosa di strano al porto.\""
)

doc.add_heading("Cosa NON deve capire", 2)
doc.add_paragraph(
    "Non devono capire che Aulus ha ordinato il sabotaggio, che Varro crea scarsità, che il culto ha deviato una parte del piano, "
    "che il punto vicino alle grotte è importante, o che il simbolo in carboncino è cultuale."
)

doc.add_heading("Errore da evitare", 2)
doc.add_paragraph(
    "Non rendere troppo speciale la stoffa nera. Se i player la percepiscono subito come indizio principale, rischiano di inseguire "
    "il culto già dal giorno 1. Deve sembrare uno dei tanti dettagli strani."
)

doc.add_heading("Tono corretto", 2)
doc.add_paragraph(
    "Porto caotico, furto plausibile, lavoratori ostili, nessuna prova pulita, ricompensa comunque ottenuta, fastidio più che paura."
)

doc.add_heading("Feeling finale", 2)
doc.add_paragraph(
    "\"Abbiamo fatto il lavoro... ma non abbiamo davvero capito cosa è successo.\""
)

doc.save("Day1_Missing_Cargo_Reworked.docx")
print("Documento creato: Day1_Missing_Cargo_Reworked.docx")