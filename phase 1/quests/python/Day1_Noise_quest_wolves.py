from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 1 – Quest di Rumore: Lupi fuori dalle mura", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è una quest di rumore per il Giorno 1. Deve essere semplice, concreta e normale. "
    "Serve a far uscire i player dalla città senza aprire grandi piste, mostrando che Roma non è solo porto e politica: "
    "fuori dalle mura ci sono greggi, contadini, strade secondarie e problemi pratici. Nessun indizio del culto. Nessun collegamento a Varro. "
    "Nessuna rivelazione nascosta."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Lupi fuori dalle mura – aiuto richiesto per gregge")
doc.add_paragraph(
    "Un piccolo allevatore cerca aiuto per scacciare alcuni lupi che si aggirano vicino al suo gregge, poco fuori dalle mura. "
    "Pagamento modesto. Si richiede intervento prima del tramonto."
)
doc.add_paragraph("Postata da: Faustus, pastore e piccolo allevatore.")
doc.add_paragraph("Pagamento: basso.")
doc.add_paragraph("Durata prevista: 2 ore.")
doc.add_paragraph("Tono: rurale, pratico, leggermente teso ma non misterioso.")

doc.add_heading("Funzione al tavolo", 1)
doc.add_paragraph(
    "Questa quest serve a dare ai player una piccola uscita fuori città già dal primo giorno, ma senza caricarla di significato. "
    "È utile per variare ritmo dopo porto, taverna e mercato. Deve sembrare una normale richiesta di un pastore preoccupato."
)

doc.add_heading("Fase 1 – Incontro con Faustus", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Faustus aspetta vicino a una porta secondaria della città, con un bastone da pastore, un mantello vecchio e fango secco sugli stivali. "
    "Non sembra disperato, ma è visibilmente stanco. Ha passato la notte a controllare il gregge e non vuole perdere altri animali."
)

doc.add_heading("NPC – Faustus", 2)
doc.add_paragraph("Pastore umano, povero ma dignitoso. Non è stupido, non è superstizioso, non sta nascondendo nulla.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Non mi servono eroi. Mi serve gente che faccia abbastanza rumore da convincere i lupi a cercare cena altrove.\"")
doc.add_paragraph("\"Ne hanno preso uno ieri notte. Una pecora giovane. Se tornano stasera, ne prendono un’altra.\"")
doc.add_paragraph("\"Le guardie mi hanno detto che fuori dalle mura non è problema loro. Quindi eccomi qui.\"")

doc.add_heading("Cosa sa Faustus", 2)
doc.add_paragraph(
    "- I lupi sono almeno tre.\n"
    "- Si muovono vicino a un piccolo bosco e a un muretto di pietra crollato.\n"
    "- Hanno già preso una pecora.\n"
    "- Non sembrano mostri, solo animali affamati.\n"
    "- Faustus preferirebbe scacciarli, non per forza ucciderli."
)

doc.add_heading("Fase 2 – Fuori dalle mura", 1)

doc.add_heading("Descrizione del tragitto", 2)
doc.add_paragraph(
    "Uscendo dalla città, il rumore del porto resta alle spalle. La strada diventa più stretta, meno lastricata, con erba secca ai lati e muretti bassi "
    "che dividono piccoli campi. Si vedono capanne agricole, qualche albero contorto dal vento e fumo sottile da un forno lontano. Roma è ancora vicina, "
    "ma qui sembra già un altro mondo."
)

doc.add_heading("Rumore casuale senza significato", 2)
doc.add_paragraph(
    "- Una ruota rotta è abbandonata vicino al bordo della strada.\n"
    "- Un corvo becca qualcosa nel fango e vola via appena qualcuno si avvicina.\n"
    "- Su un sasso c’è una vecchia macchia rossa secca: è ruggine o terra ferruginosa, non sangue rituale.\n"
    "- Un contadino urla contro un mulo che non vuole muoversi.\n"
    "- Una bottiglia vuota rotola nel vento e si ferma contro un cespuglio."
)

doc.add_heading("Fase 3 – Il recinto e il gregge", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Il gregge si trova in un recinto basso fatto di legno, pietre e corde. Non è una struttura robusta: basta poco per spaventare gli animali "
    "o aprire un varco. Alcune pecore sono agitate. Un cane da pastore anziano ringhia verso il bosco, ma non si allontana dal recinto."
)

doc.add_heading("Indizi normali", 2)
doc.add_paragraph("Survival CD 11: trovano tracce di lupo vicino al margine del bosco.")
doc.add_paragraph("Perception CD 12: notano un punto del recinto dove le corde sono state tese e poi allentate dal passaggio degli animali.")
doc.add_paragraph("Handle Animal / Nature CD 12: capiscono che il gregge è spaventato, ma non in modo innaturale.")
doc.add_paragraph("Investigation CD 13: trovano lana strappata su una pietra bassa, compatibile con una pecora trascinata via.")
doc.add_paragraph("Knowledge Nature CD 13: i lupi probabilmente torneranno verso il tramonto o appena cala il rumore umano.")

doc.add_heading("Cosa NON c'è", 2)
doc.add_paragraph(
    "Non ci sono simboli. Non ci sono impronte strane. Non ci sono cadaveri deformi. Non ci sono segni di magia. "
    "È un problema di animali affamati e recinto debole."
)

doc.add_heading("Fase 4 – Preparare il recinto", 1)

doc.add_paragraph(
    "I player possono semplicemente aspettare i lupi, oppure preparare il terreno. Premia soluzioni pratiche."
)

doc.add_heading("Azioni possibili", 2)
doc.add_paragraph("Survival CD 12: preparare torce, rumori e posizioni per spaventare i lupi.")
doc.add_paragraph("Craft / Professione falegname CD 12: rinforzare temporaneamente il punto debole del recinto.")
doc.add_paragraph("Handle Animal CD 13: calmare il cane e usarlo come avviso senza farlo scappare.")
doc.add_paragraph("Stealth CD 13: nascondersi vicino al muretto per sorprendere i lupi se arrivano.")
doc.add_paragraph("Perception CD 13: scegliere un buon punto di osservazione.")
doc.add_paragraph("Intimidation non funziona sui lupi prima che appaiano, ma può aiutare narrativamente quando si fanno rumori e torce.")

doc.add_heading("Fase 5 – Arrivo dei lupi", 1)

doc.add_heading("Scena", 2)
doc.add_paragraph(
    "Quando il sole si abbassa, il cane smette di ringhiare e inizia a mostrare i denti. Tra gli alberi compaiono sagome basse, grigie, "
    "magre. Non avanzano subito. Guardano il recinto, il cane, le torce, voi."
)

doc.add_heading("Opzione A – Scacciarli senza ucciderli", 2)
doc.add_paragraph(
    "Questa dovrebbe essere la soluzione migliore se i player pensano in modo pratico. I lupi sono affamati, non malvagi."
)
doc.add_paragraph("Survival CD 13 + torce/rumore: i lupi arretrano.")
doc.add_paragraph("Handle Animal / Nature CD 14: capire come spingerli via senza farli attaccare.")
doc.add_paragraph("Intimidation CD 15 con fuoco, urla, colpi su pentole o scudi: li spaventano abbastanza da farli scappare.")
doc.add_paragraph("Fallimento: i lupi attaccano o provano a prendere una pecora.")

doc.add_heading("Opzione B – Combattimento", 2)
doc.add_paragraph(
    "Se i player attaccano o falliscono nel tenerli lontani, parte un breve combattimento."
)
doc.add_paragraph(
    "Nemici consigliati:\n"
    "- 3 lupi normali per un party di livello 2;\n"
    "- oppure 2 lupi se il party è piccolo o già provato;\n"
    "- i lupi fuggono quando uno viene ferito gravemente o ucciso."
)
doc.add_paragraph(
    "Tono: non è un fight eroico. È un problema rurale. I lupi cercano cibo, non la morte."
)

doc.add_heading("Opzione C – Esche", 2)
doc.add_paragraph(
    "I player possono lasciare carne, ossa o una razione lontano dal recinto."
)
doc.add_paragraph("Survival CD 12: posizionare l’esca bene.")
doc.add_paragraph("Knowledge Nature CD 13: capire che questo non risolve per sempre, ma può salvare la notte.")
doc.add_paragraph("Faustus non ama l’idea, ma la accetta se funziona.")

doc.add_heading("Fase 6 – Chiusura", 1)

doc.add_heading("Se i lupi vengono scacciati", 2)
doc.add_paragraph("Faustus è sinceramente sollevato.")
doc.add_paragraph("\"Bene. Meglio così. Non ho mai odiato le bestie affamate. Odio solo essere più povero di loro.\"")
doc.add_paragraph("Se hanno rinforzato anche il recinto:")
doc.add_paragraph("\"Questo mi regge qualche giorno. Più di quanto mi aspettassi.\"")

doc.add_heading("Se i lupi vengono uccisi", 2)
doc.add_paragraph("Faustus paga comunque, ma è più cupo.")
doc.add_paragraph("\"Almeno stanotte non tornano. È una soluzione, anche se non è quella che speravo.\"")
doc.add_paragraph(
    "Può offrire la pelle o un po’ di carne se il sistema del tavolo lo rende utile, ma non trasformarla in loot importante."
)

doc.add_heading("Se falliscono", 2)
doc.add_paragraph(
    "I lupi prendono un’altra pecora o il gregge si disperde parzialmente. Faustus paga poco o nulla, ma non li insulta se hanno provato."
)
doc.add_paragraph("\"Non sempre si vince contro la fame. Anche quando ha quattro zampe.\"")

doc.add_heading("Esiti", 1)
doc.add_paragraph(
    "Successo pieno: il gregge è salvo e il recinto rinforzato. Faustus paga e ricorda i player con gratitudine.\n"
    "Successo parziale: i lupi vengono allontanati per la notte, ma il problema potrebbe tornare.\n"
    "Combattimento risolto: i lupi fuggono o muoiono. Quest completata, ma tono più amaro.\n"
    "Fallimento: una pecora viene presa o il gregge si spaventa. Nessuna conseguenza grande, solo un piccolo danno reale per un povero allevatore."
)

doc.add_heading("Rumore casuale senza significato", 1)
doc.add_paragraph(
    "- Il cane da pastore abbaia a un cespuglio vuoto.\n"
    "- Una pecora mastica il bordo del mantello di un player.\n"
    "- Un sasso rotola giù dal muretto senza motivo importante.\n"
    "- Un ramo secco si spezza sotto il peso di un uccello.\n"
    "- Una vecchia campanella del gregge suona due volte anche se la pecora è ferma.\n"
    "- Nel fango c’è l’impronta di uno stivale vecchio, probabilmente di Faustus o di un contadino."
)

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve rimanere normalissima. Non aggiungere cultisti, banditi, simboli, monete false, messaggi nascosti o collegamenti economici. "
    "È rumore sano: fa respirare il mondo e ricorda ai player che non ogni problema è parte della trama principale."
)
doc.add_paragraph(
    "Se i player iniziano a overthinkare il lupo, il corvo, la bottiglia o il ramo spezzato, normalizza subito con risposte semplici. "
    "Il valore della quest è proprio che non c’è un secondo fondo."
)
doc.add_paragraph(
    "Questa quest è buona anche per far usare Survival, Nature, Handle Animal, Perception e soluzioni non letali. "
    "Non spingerla verso il combattimento se i player trovano un modo sensato per evitarlo."
)

doc.add_paragraph("Feeling finale:")
doc.add_paragraph("\"Fuori dalle mura, a volte il problema è davvero solo che i lupi hanno fame.\"")

doc.save("Day1_Rumore_Lupi_fuori_dalle_mura.docx")
print("Documento creato: Day1_Rumore_Lupi_fuori_dalle_mura.docx")