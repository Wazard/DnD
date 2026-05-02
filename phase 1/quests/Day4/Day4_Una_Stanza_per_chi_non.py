from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Giorno 5 Quest – Una stanza per chi non può tornare", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Funzione della quest: questa è una quest morale di Marcia. Non c’è paga. Serve a mettere i player davanti a una scelta concreta: "
    "rispettare la legge e lasciare persone vulnerabili in strada, oppure forzare una soluzione rischiando problemi con guardie, proprietari "
    "e autorità. È una quest piccola, ma deve pesare. Non deve sembrare “salvate i senzatetto” in modo generico: deve riguardare persone "
    "specifiche, spaventate, che quella notte non possono tornare a casa."
)

doc.add_heading("Hook", 1)
doc.add_paragraph(
    "Non va sulla quest board. Parte da Marcia, meglio verso sera, dopo che i player hanno già visto tensioni su prezzi, turni e magazzini."
)

doc.add_paragraph("Scena iniziale:")
doc.add_paragraph(
    "Trovate Marcia in una via laterale del mercato, senza strumento in mano. Davanti a lei ci sono cinque persone: una donna con due bambini, "
    "un uomo con il braccio fasciato e un vecchio scaricatore che continua a guardare verso i magazzini. Nessuno parla forte. Nessuno sembra voler essere visto."
)

doc.add_paragraph("Marcia, ai player:")
doc.add_paragraph("\"Mi serve una stanza. Una cantina. Un retrobottega. Un posto asciutto dove nessuno faccia domande fino all’alba.\"")

doc.add_paragraph("Se chiedono perché:")
doc.add_paragraph("\"Perché stanotte tornare a casa è più pericoloso che dormire per strada. E dormire per strada è già abbastanza pericoloso.\"")

doc.add_heading("Obiettivo percepito", 1)
doc.add_paragraph("Trovare un luogo sicuro dove far dormire alcune persone vulnerabili per una notte.")

doc.add_heading("Obiettivo reale", 1)
doc.add_paragraph(
    "Mostrare che la crisi sta creando persone fuori posto: lavoratori che non possono tornare ai magazzini, famiglie minacciate, poveri che non hanno protezione legale. "
    "La città non è ancora in rivolta, ma sta iniziando a produrre rifugiati interni."
)

doc.add_heading("Fase 1 – Chi deve essere protetto", 1)

doc.add_heading("Gruppo da aiutare", 2)

doc.add_heading("Livia e i due bambini", 3)
doc.add_paragraph("Moglie di un lavoratore dei magazzini che non è tornato dal turno.")
doc.add_paragraph("\"Se torno a casa e chiedono di lui, cosa rispondo? Che non so dov’è? È la risposta che fa sparire anche me.\"")

doc.add_heading("Nereo, scaricatore ferito", 3)
doc.add_paragraph("Ha rifiutato un turno in un magazzino “strano” e ora teme ritorsioni.")
doc.add_paragraph("\"Non sono un eroe. Ho solo detto no. A quanto pare era già troppo.\"")

doc.add_heading("Vecchio Toma", 3)
doc.add_paragraph("Ex lavoratore portuale, conosce troppa gente e ha visto uomini girare attorno alla casa di Livia.")
doc.add_paragraph("\"Quando gli uomini camminano piano davanti a una porta, non stanno cercando indicazioni.\"")

doc.add_heading("Cosa sa Marcia", 2)
doc.add_paragraph(
    "- Hanno bisogno di una sola notte.\n"
    "- Non devono essere registrati.\n"
    "- Non devono finire in mano alle guardie.\n"
    "- Non possono andare nei dormitori comuni perché lì qualcuno potrebbe riconoscerli.\n"
    "- Se si sparge la voce, altri arriveranno e la situazione diventerà ingestibile."
)

doc.add_heading("Dialogo di Marcia", 2)
doc.add_paragraph("\"Non vi sto chiedendo di salvare Roma. Vi sto chiedendo di trovare un tetto prima che la notte scelga per noi.\"")
doc.add_paragraph("Se chiedono perché proprio loro:")
doc.add_paragraph("\"Perché avete ancora la faccia di chi può entrare in certi posti senza essere cacciato subito.\"")

doc.add_heading("Fase 2 – Possibili soluzioni", 1)
doc.add_paragraph("I player possono scegliere dove cercare rifugio. Ogni opzione ha un costo morale o pratico.")

doc.add_heading("Opzione A – Taverne minori", 2)

doc.add_heading("Luogo", 3)
doc.add_paragraph(
    "Piccole taverne lontane dal Veliero, più povere e meno protette. Hanno stanze, ma i proprietari non vogliono ospiti che non pagano "
    "o che attirano problemi."
)

doc.add_heading("NPC – Oste minore, Celso", 3)
doc.add_paragraph("Uomo magro, mani nervose, occhi sempre sulla porta.")

doc.add_paragraph("Dialogo iniziale:")
doc.add_paragraph("\"No. Se non pagano, non entrano. E se portano guai, non entrate neanche voi.\"")
doc.add_paragraph("Marcia:")
doc.add_paragraph("\"Sono persone, Celso.\"")
doc.add_paragraph("Celso:")
doc.add_paragraph("\"Anche i miei debiti sono persone? Perché bussano più forte.\"")

doc.add_heading("Possibili approcci", 3)
doc.add_paragraph(
    "Pagare di tasca propria: soluzione pulita. Costo consigliato: 5–8 monete d’argento per una notte, poco ma fastidioso al livello 2."
)
doc.add_paragraph("Celso:")
doc.add_paragraph("\"Una notte. Niente rumore. Niente nomi. All’alba fuori.\"")
doc.add_paragraph("Diplomacy CD 15: convincerlo a prezzo ridotto o con promessa di favore.")
doc.add_paragraph("\"Va bene. Ma se mi chiudono la taverna, la prossima canzone di Marcia la canto io. E non sarà gentile.\"")
doc.add_paragraph("Intimidation CD 14: funziona, ma Marcia non approva.")
doc.add_paragraph("\"Se li fai entrare per paura, domani caccerà altri per sentirsi di nuovo forte.\"")
doc.add_paragraph("Bluff CD 15: farli passare come parenti, lavoratori pagati o gente di passaggio.")
doc.add_paragraph("Fallimento: Celso urla abbastanza da attirare una guardia o un vicino curioso.")

doc.add_heading("Esito", 3)
doc.add_paragraph("Buona soluzione se i player pagano o negoziano. Soluzione moralmente peggiore se minacciano.")

doc.add_heading("Opzione B – Magazzino vuoto", 2)

doc.add_heading("Luogo", 3)
doc.add_paragraph(
    "Un magazzino secondario nella zona dei magazzini, apparentemente vuoto. È asciutto, protetto dal vento, abbastanza grande. "
    "Problema: è sorvegliato di notte."
)

doc.add_heading("Perché è rischioso", 3)
doc.add_paragraph(
    "Entrare senza permesso è illegale. Se scoperti, i senzatetto rischiano accuse di furto, occupazione o complicità con sabotatori."
)

doc.add_heading("Guardie notturne", 3)
doc.add_paragraph("Due guardie controllano periodicamente la zona. Non sono necessariamente cattive, ma hanno ordini chiari.")

doc.add_paragraph("Dialogo se fermano i player:")
doc.add_paragraph("\"A quest’ora nessuno entra nei magazzini senza permesso.\"")
doc.add_paragraph("Se vedono il gruppo:")
doc.add_paragraph("\"E questi chi sarebbero? Facchini? Non sembrano facchini.\"")

doc.add_heading("Possibili approcci", 3)
doc.add_paragraph("Stealth CD 14: entrare senza essere visti.")
doc.add_paragraph("Disable Device CD 14: aprire una porta laterale senza rompere la serratura.")
doc.add_paragraph("Sleight of Hand CD 15: far passare una chiave o un sigillo falso abbastanza velocemente da non essere controllato.")
doc.add_paragraph("Bluff CD 16: fingere che siano lavoratori convocati per turno anticipato.")
doc.add_paragraph("Bribery: 5–10 monete d’argento.")
doc.add_paragraph("Guardia corrotta:")
doc.add_paragraph("\"Io non ho visto nessuno. Ma se domani manca anche solo una corda, vi ricordo benissimo.\"")

doc.add_heading("Se i player chiedono aiuto alle guardie", 3)
doc.add_paragraph("Guardia più giovane:")
doc.add_paragraph("\"Io non posso farli entrare.\"")
doc.add_paragraph("Se insistono con Diplomacy CD 16:")
doc.add_paragraph("\"Posso… posso non passare da questa porta per un’ora. Non di più.\"")

doc.add_heading("Esito", 3)
doc.add_paragraph(
    "Questa è l’opzione più contro la legge. Funziona molto bene per il tema della quest. Se riesce, Marcia apprezza molto, perché i player "
    "hanno rischiato qualcosa senza guadagnarci."
)

doc.add_heading("Opzione C – Il Veliero / Er Trace", 2)

doc.add_heading("Luogo", 3)
doc.add_paragraph(
    "Il Veliero è il posto migliore: sicuro, conosciuto dai player, vicino al loro hub. Proprio per questo non deve essere una soluzione automatica."
)

doc.add_heading("Er Trace", 3)
doc.add_paragraph(
    "Anche se è buono di cuore, non è ingenuo. Il Veliero è sotto gli occhi di marinai, mercanti, scaricatori, guardie e clienti. "
    "Ospitare persone ricercate o minacciate può portare problemi alla taverna."
)

doc.add_paragraph("Dialogo iniziale:")
doc.add_paragraph("\"No.\"")
doc.add_paragraph("Se i player insistono:")
doc.add_paragraph("\"Non ho detto no perché non mi importa. Ho detto no perché qui dentro ogni sedia ha orecchie e ogni boccale ha una lingua.\"")
doc.add_paragraph("Marcia:")
doc.add_paragraph("\"Sono solo per una notte.\"")
doc.add_paragraph("Er Trace:")
doc.add_paragraph("\"Nessuno è solo per una notte quando qualcuno lo sta cercando.\"")

doc.add_heading("Possibili approcci", 3)
doc.add_paragraph("Appello personale dei player: se hanno buon rapporto con Er Trace, può funzionare senza tiro o con Diplomacy CD 14.")
doc.add_paragraph("Diplomacy CD 16: convincerlo con garanzie: niente sala comune, niente nomi, entrata dal retro, uscita all’alba.")
doc.add_paragraph("Pagare di tasca propria: coprire il rischio con 10–15 monete d’argento. Er Trace potrebbe accettare, ma non per avidità.")
doc.add_paragraph("\"Non sto vendendo il letto. Sto comprando il silenzio degli altri.\"")
doc.add_paragraph("Promettere protezione: i player si assumono la responsabilità se qualcuno viene a cercarli.")
doc.add_paragraph("Er Trace:")
doc.add_paragraph("\"Se bussano alla mia porta, rispondete voi.\"")

doc.add_heading("Condizioni di Er Trace", 3)
doc.add_paragraph(
    "Se accetta:\n"
    "- entrano dal retro;\n"
    "- dormono in deposito, non nelle stanze migliori;\n"
    "- nessuno parla coi clienti;\n"
    "- all’alba se ne vanno;\n"
    "- i player devono coprire eventuali domande."
)

doc.add_heading("Esito", 3)
doc.add_paragraph("Soluzione sicura, ma costa fiducia e responsabilità. Marcia apprezza, ma nota che anche gli uomini buoni devono difendere il proprio mondo.")

doc.add_heading("Opzione D – Tempio di Sarenrae", 2)
doc.add_paragraph("Questa è una buona idea che i player potrebbero avere. Devi permetterla, ma non renderla semplice.")

doc.add_heading("Perché Marcia non ci ha pensato / non l’ha fatto", 3)
doc.add_paragraph(
    "Marcia ci ha pensato. Il problema è che non può entrare liberamente nel tempio o non può chiedere aiuto lì senza esporsi."
)
doc.add_paragraph(
    "Motivi possibili, scegli quello che preferisci:\n"
    "1. L’anello che la fa apparire umana reagisce male agli spazi consacrati. Non la smaschera automaticamente, ma nel tempio le provoca dolore, "
    "distorsioni nell’illusione o rischio di essere percepita.\n"
    "2. Il tempio registra chi riceve ospitalità notturna. Questo proteggerebbe le persone dalla strada, ma le renderebbe visibili a funzionari e guardie.\n"
    "3. Marcia ha già chiesto aiuto e le hanno detto di passare per canali ufficiali. Lei non si fida: canali ufficiali significa nomi, indirizzi, controlli.\n"
    "4. L’alto clero è caritatevole ma prudente. Aiuta chi arriva come povero, non chi arriva come persona da nascondere."
)
doc.add_paragraph("La migliore combinazione: 1 + 2. Così Marcia ha un motivo personale e pratico.")

doc.add_heading("Dialogo se i player propongono il tempio", 3)
doc.add_paragraph("Marcia si irrigidisce.")
doc.add_paragraph("\"Ci ho pensato.\"")
doc.add_paragraph("Se chiedono perché non farlo:")
doc.add_paragraph("\"Perché il tempio dà pane a chi ha fame, ma chiede nomi a chi dorme sotto il suo tetto.\"")
doc.add_paragraph("Se insistono:")
doc.add_paragraph("\"E perché io lì dentro non sono… benvenuta come sembro.\"")
doc.add_paragraph("Non spiegare subito il tiefling. Se i player chiedono:")
doc.add_paragraph("\"Un giorno forse ve lo dirò. O forse no. Ora mi serve una stanza, non una confessione.\"")

doc.add_heading("Al tempio", 3)
doc.add_paragraph("I chierici sono gentili, ma procedurali.")
doc.add_paragraph("Chierico:")
doc.add_paragraph("\"Possiamo offrire cibo, acqua e preghiera. Per ospitalità notturna servono nomi e provenienza.\"")
doc.add_paragraph("Se i player mentono: Bluff CD 15 per inventare una storia credibile.")
doc.add_paragraph("Se i player chiedono eccezione: Diplomacy CD 17 per ottenere una stanza laterale senza registrazione completa.")
doc.add_paragraph("Se falliscono:")
doc.add_paragraph("\"La carità non teme la luce. Chi deve nascondersi forse ha bisogno delle guardie, non del tempio.\"")
doc.add_paragraph("Questa frase deve suonare beneintenzionata ma pericolosamente ingenua.")

doc.add_heading("Esito", 3)
doc.add_paragraph(
    "Il tempio è moralmente pulito ma amministrativamente rischioso. Se i player riescono a usarlo senza registrare i nomi, "
    "Marcia aumenta molto la fiducia."
)

doc.add_heading("Fase 3 – Complicazione notturna", 1)
doc.add_paragraph(
    "Qualunque luogo scelgano, di notte c’è una piccola complicazione. Non deve essere sempre fight. Serve a far capire che nascondere persone è difficile."
)

doc.add_heading("Se sono in taverna minore", 2)
doc.add_paragraph("Una guardia passa chiedendo se sono arrivati “ospiti nuovi”.")
doc.add_paragraph("Bluff CD 14 o Diplomacy CD 15 per deviare.")
doc.add_paragraph("Fallimento: la guardia chiede una tangente o vuole vedere le stanze.")

doc.add_heading("Se sono in magazzino", 2)
doc.add_paragraph("Una ronda si avvicina prima del previsto.")
doc.add_paragraph("Stealth CD 14 per far stare tutti zitti.")
doc.add_paragraph("Perception CD 13 per sentirli arrivare.")
doc.add_paragraph("Disable Device CD 13 per richiudere in fretta una porta o una finestra laterale.")

doc.add_heading("Se sono al Veliero", 2)
doc.add_paragraph("Un cliente ubriaco vede entrare qualcuno dal retro.")
doc.add_paragraph("Intimidation CD 13 per zittirlo.")
doc.add_paragraph("Diplomacy CD 14 per convincerlo che ha visto male.")
doc.add_paragraph("Bribery: una bevuta o poche monete.")

doc.add_heading("Se sono al tempio", 2)
doc.add_paragraph("Un accolito troppo zelante chiede nomi per regolarizzare la presenza.")
doc.add_paragraph("Diplomacy CD 15 per convincerlo a rimandare all’alba.")
doc.add_paragraph("Bluff CD 16 per dare nomi falsi credibili.")
doc.add_paragraph("Sense Motive CD 13: l’accolito non è cattivo, ma potrebbe causare guai.")

doc.add_heading("Fase 4 – Mattina dopo", 1)

doc.add_heading("Successo", 2)
doc.add_paragraph("Le persone sono al sicuro fino all’alba. Non è una vittoria spettacolare. È solo una notte passata senza sparire.")
doc.add_paragraph("Livia:")
doc.add_paragraph("\"Non so come ringraziarvi.\"")
doc.add_paragraph("Marcia:")
doc.add_paragraph("\"Non ringraziarli troppo. Se si abituano, poi pretendono una statua.\"")
doc.add_paragraph("Poi, più seria:")
doc.add_paragraph("\"Stanotte avete capito una cosa che molti fingono di non sapere. A volte la legge protegge le porte. Non le persone.\"")

doc.add_heading("Successo con pagamento di tasca propria", 2)
doc.add_paragraph("Marcia apprezza, ma non li glorifica.")
doc.add_paragraph("\"Pagare non vi rende santi. Ma stasera ha reso qualcuno vivo e al coperto. Mi basta.\"")

doc.add_heading("Successo illegale", 2)
doc.add_paragraph("Se hanno scassinato, mentito o corrotto senza ferire innocenti:")
doc.add_paragraph("\"Non tutte le cose giuste sono pulite. Non tutte le cose pulite sono giuste.\"")
doc.add_paragraph("Questa è una frase importante per il futuro di Marcia.")

doc.add_heading("Fallimento", 2)
doc.add_paragraph(
    "Se non trovano un posto:\n"
    "- Livia e i bambini passano la notte nascosti in un vicolo;\n"
    "- Nereo sparisce per qualche giorno;\n"
    "- Toma viene visto parlare con guardie o uomini sconosciuti, forse per paura."
)
doc.add_paragraph("Marcia è dura, ma non necessariamente ostile se hanno provato.")
doc.add_paragraph("\"Non sempre basta voler aiutare. È una lezione crudele, ma almeno è vera.\"")
doc.add_paragraph("Se invece non hanno provato davvero:")
doc.add_paragraph("\"Avete guardato. Molti lo fanno. È così che certe città muoiono: con abbastanza testimoni.\"")

doc.add_heading("Esiti", 1)

doc.add_heading("Esito A – Rifugio sicuro trovato", 2)
doc.add_paragraph(
    "Marcia aumenta la fiducia nei player. Alcune famiglie dei bassifondi li riconoscono come persone affidabili. "
    "In futuro, i player possono ricevere testimonianze più facilmente da poveri e lavoratori."
)

doc.add_heading("Esito B – Rifugio trovato pagando", 2)
doc.add_paragraph(
    "Buon esito, ma costoso. Marcia capisce che i player sono disposti a perdere qualcosa per aiutare. "
    "È molto positivo, anche se meno ribelle."
)

doc.add_heading("Esito C – Rifugio ottenuto illegalmente", 2)
doc.add_paragraph(
    "Ottimo per Marcia, se non ci sono vittime innocenti. Lei vede che i player sanno infrangere una regola per proteggere qualcuno, "
    "non per arricchirsi."
)

doc.add_heading("Esito D – Rifugio negato o fallito", 2)
doc.add_paragraph(
    "Marcia resta più distante. Non per forza ostile, ma meno pronta a fidarsi. La città continua a schiacciare i vulnerabili."
)

doc.add_heading("Esito E – Violenza inutile", 2)
doc.add_paragraph(
    "Se i player pestano guardie, osti o civili senza necessità, Marcia li giudica male. Non chiude per forza il rapporto, ma segna la cosa."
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
    ("Famiglia non può tornare a casa", "nessuna", "paura personale", "pressione reale su lavoratori"),
    ("Taverne rifiutano senza pagamento", "nessuna", "avidità", "crisi rende la carità costosa"),
    ("Guardie controllano magazzini", "13–15", "sicurezza normale", "spazi utili sono già sorvegliati"),
    ("Er Trace rifiuta inizialmente", "nessuna", "durezza", "anche i buoni hanno rischi da gestire"),
    ("Tempio chiede nomi", "nessuna", "procedura", "la carità ufficiale rende visibili"),
    ("Marcia evita il tempio", "15–17", "sfiducia", "nasconde un problema personale/identitario"),
    ("Ronde notturne", "13–16", "controllo urbano", "aiutare diventa rischioso"),
]

for indizio, cd, sembra, implica in rows:
    cells = table.add_row().cells
    cells[0].text = indizio
    cells[1].text = cd
    cells[2].text = sembra
    cells[3].text = implica

doc.add_heading("DM Notes", 1)
doc.add_paragraph(
    "Questa quest deve essere intima e scomoda. Non deve trasformarsi in “troviamo un hotel”. Il punto è che nessun luogo sicuro "
    "è davvero gratuito: o si paga in monete, o in rischio, o in illegalità, o in fiducia."
)
doc.add_paragraph(
    "Er Trace deve essere restio, non crudele. È importante: se aiuta tutti senza esitare, il Veliero diventa soluzione universale "
    "e perdi tensione. Se rifiuta sempre, sembra insensibile. La risposta giusta è: aiuta, ma solo se i player si assumono parte del rischio."
)
doc.add_paragraph(
    "Il tempio deve essere moralmente complesso, non malvagio. Aiuta davvero, ma attraverso procedure che possono danneggiare persone vulnerabili. "
    "Questo rafforza il tema: le istituzioni possono fare bene e male nello stesso gesto."
)
doc.add_paragraph(
    "Marcia deve osservare come i player risolvono, non solo se risolvono. Per lei conta la differenza tra compassione, controllo, ego e violenza."
)
doc.add_paragraph("Feeling finale:")
doc.add_paragraph("\"Non avete cambiato la città. Avete impedito che questa notte la città si prendesse qualcun altro.\"")

doc.save("Day5_Una_stanza_per_chi_non_puo_tornare.docx")
print("Documento creato: Day5_Una_stanza_per_chi_non_puo_tornare.docx")