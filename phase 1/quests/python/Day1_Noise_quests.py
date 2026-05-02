from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH


def setup_doc(title_text):
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Aptos"
    style.font.size = Pt(10.5)
    title = doc.add_heading(title_text, 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return doc


# ============================================================
# QUEST 1 – CETO MEDIO
# ============================================================

doc = setup_doc("Giorno 1 Quest Rumore – Disputa alla Bottega")

doc.add_paragraph(
    "Ruolo della quest: quest di rumore del Giorno 1. Serve a mostrare che il ceto medio percepisce piccoli problemi pratici, "
    "ma non ha ancora capito che esiste una crisi. Deve sembrare una quest cittadina normale."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Dispute at the workshop – neutral witnesses requested")
doc.add_paragraph(
    "Un artigiano richiede la presenza di testimoni neutrali per una disputa su materiali consegnati in cattivo stato. "
    "Pagamento modesto a confronto concluso."
)
doc.add_paragraph("Postata da: Marcellus Faber, rappresentante degli artigiani e piccolo proprietario di bottega.")
doc.add_paragraph("Pagamento: basso-medio.")
doc.add_paragraph("Durata prevista: 1–2 ore.")

doc.add_heading("Fase 1 – Arrivo alla bottega", 1)
doc.add_paragraph(
    "La bottega si trova tra mercato e quartiere artigiano. Non è povera, ma non è ricca. Gli strumenti sono ordinati, "
    "gli apprendisti lavorano in silenzio e l’atmosfera è tesa."
)
doc.add_paragraph("Descrizione:")
doc.add_paragraph(
    "L’odore di legno, metallo caldo e olio riempie l’aria. Un uomo sui quarant’anni vi aspetta con un registro in mano. "
    "Dietro di lui, due apprendisti fingono di lavorare ma ascoltano ogni parola."
)

doc.add_heading("NPC – Marcellus Faber", 2)
doc.add_paragraph("Artigiano rispettato, ceto medio. Educato, stanco, pratico.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Non cerco guai. Mi serve solo che qualcuno esterno ascolti entrambe le parti.\"")
doc.add_paragraph("\"Ho pagato per materiale buono. Questo non lo è.\"")
doc.add_paragraph("\"Se comincia così, tra una settimana nessuno potrà rispettare i propri ordini.\"")

doc.add_heading("Fase 2 – La disputa", 1)
doc.add_paragraph(
    "Il fornitore sostiene che il materiale consegnato sia accettabile. Marcellus sostiene che sia stato sostituito o rovinato."
)

doc.add_heading("NPC – Fornitore", 2)
doc.add_paragraph("Mercante minore, nervoso ma non criminale.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Io consegno quello che ricevo. Non posso fabbricare qualità dal nulla.\"")
doc.add_paragraph("\"Se i carichi arrivano male, non è colpa mia.\"")
doc.add_paragraph("\"Volete colpevoli? Chiedete al porto.\"")

doc.add_heading("Indizi leggeri", 1)
doc.add_paragraph("1. Materiali peggiori del normale – Intelligence (Investigation), CD 12.")
doc.add_paragraph(
    "Successo: i materiali sono effettivamente utilizzabili, ma di qualità inferiore rispetto a quanto dichiarato."
)
doc.add_paragraph("2. Registro di consegna corretto – Intelligence (Investigation), CD 13.")
doc.add_paragraph(
    "Successo: sulla carta non c’è nulla di illegale. La consegna risulta completa."
)
doc.add_paragraph("3. Nervosismo del fornitore – Wisdom (Insight), CD 14.")
doc.add_paragraph(
    "Successo: il fornitore non sembra mentire sulla propria innocenza. Sembra più spaventato di perdere lavoro che colpevole."
)

doc.add_heading("Risoluzioni possibili", 1)
doc.add_paragraph("Se i player danno ragione a Marcellus: il fornitore accetta uno sconto, ma lascia irritato.")
doc.add_paragraph("Se danno ragione al fornitore: Marcellus paga, ma perde fiducia nel sistema di consegna.")
doc.add_paragraph("Se trovano compromesso: entrambi accettano, ma nessuno è soddisfatto.")

doc.add_heading("Funzione al tavolo", 1)
doc.add_paragraph(
    "Questa quest non deve rivelare nulla. Deve solo mostrare che piccoli professionisti e artigiani iniziano a subire effetti "
    "dai ritardi e dalla cattiva qualità delle forniture."
)

doc.add_heading("DM Notes", 1)
doc.add_paragraph("- Non trasformarla in mistero grande.")
doc.add_paragraph("- Non collegarla apertamente a Varro.")
doc.add_paragraph("- Il punto è far sentire che anche la gente stabile comincia a essere nervosa.")
doc.add_paragraph("Feeling finale: \"Per ora è solo una disputa commerciale... ma qualcosa nei rifornimenti non è più affidabile.\"")

doc.save("Day1_Rumore_Disputa_Bottega.docx")


# ============================================================
# QUEST 2 – MARCIA / CANTO IN PIAZZA
# ============================================================

doc = setup_doc("Giorno 1 Quest Rumore – Voce in Piazza")

doc.add_paragraph(
    "Ruolo della quest: introdurre Marcia come bardo del ceto medio e figura amata nei bassifondi. "
    "La quest deve sembrare leggera e sociale, non politica in modo esplicito. Serve a creare un primo contatto con lei."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Voices wanted for public song – small pay, honest crowd")
doc.add_paragraph(
    "Cercasi voci forti, mani capaci o presenza scenica per canto pubblico in piazza. "
    "Non serve essere professionisti. Pagamento modesto, vino incluso."
)
doc.add_paragraph("Postata da: Marcia.")
doc.add_paragraph("Pagamento: basso, più consumazione gratuita.")
doc.add_paragraph("Durata prevista: 1 ora.")

doc.add_heading("Fase 1 – Incontro con Marcia", 1)
doc.add_paragraph(
    "Marcia si trova vicino a una piazza secondaria, non nella zona più ricca. Sta accordando uno strumento, "
    "parlando con venditori e bambini come se li conoscesse tutti."
)

doc.add_heading("NPC – Marcia", 2)
doc.add_paragraph("Bardo influente, carismatica, ironica, già benvoluta dai bassifondi.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Ah, facce nuove. Perfetto. Roma ascolta meglio gli stranieri quando non sa ancora se odiarli.\"")
doc.add_paragraph("\"Mi serve gente che regga un ritornello e non scappi se qualcuno lancia una buccia marcia.\"")
doc.add_paragraph("\"Tranquilli, oggi canto pane e mare. La rivoluzione la lasciamo per dopo pranzo.\"")

doc.add_heading("Fase 2 – Preparazione", 1)
doc.add_paragraph(
    "I player possono aiutare in modi diversi: cantare, suonare, tenere lontani disturbatori, attirare folla o fare presenza."
)
doc.add_paragraph("Prove possibili:")
doc.add_paragraph("Performance CD 12: cantare o suonare decentemente.")
doc.add_paragraph("Persuasion CD 12: attirare pubblico.")
doc.add_paragraph("Intimidation CD 13: scoraggiare disturbatori senza creare caos.")
doc.add_paragraph("Sleight of Hand CD 12: aiutare con piccoli trucchi scenici o raccolta offerte.")

doc.add_heading("Fase 3 – Il canto", 1)
doc.add_paragraph(
    "Marcia canta una canzone apparentemente popolare: parla di marinai stanchi, pane troppo caro e padroni che mangiano prima degli altri. "
    "Non nomina Varro, la Gilda o il governo."
)
doc.add_paragraph("Frasi da leggere:")
doc.add_paragraph("\"Quando il pane sale più del sole, qualcuno tiene la scala.\"")
doc.add_paragraph("\"Il mare porta pesce a chi ha reti, fame a chi ha solo mani.\"")
doc.add_paragraph("\"Roma ride coi denti dei ricchi e mastica con quelli dei poveri.\"")

doc.add_heading("Evento leggero", 1)
doc.add_paragraph(
    "Un piccolo mercante protesta, dicendo che certe canzoni mettono strane idee in testa alla gente."
)
doc.add_paragraph("Dialogo mercante:")
doc.add_paragraph("\"Bella voce, pessimo giudizio. Certe cose non andrebbero cantate in pubblico.\"")
doc.add_paragraph("Marcia risponde:")
doc.add_paragraph("\"Allora pagami per cantarle meglio.\"")

doc.add_heading("Risoluzioni possibili", 1)
doc.add_paragraph("Se i player aiutano bene: Marcia li nota e li saluta personalmente.")
doc.add_paragraph("Se causano caos: Marcia ride, ma dice che non tutti i fuochi vanno accesi il primo giorno.")
doc.add_paragraph("Se ignorano la parte politica: va benissimo. Deve sembrare solo colore cittadino.")

doc.add_heading("Funzione al tavolo", 1)
doc.add_paragraph(
    "Questa quest introduce Marcia senza renderla ancora capo ribelle. I player devono percepirla come una figura viva, "
    "amata, fastidiosa per chi ha potere, ma non ancora pericolosa."
)

doc.add_heading("DM Notes", 1)
doc.add_paragraph("- Non farla spiegare il piano di Varro.")
doc.add_paragraph("- Non farla parlare come un manifesto politico completo.")
doc.add_paragraph("- Deve essere memorabile, non informativa.")
doc.add_paragraph("Feeling finale: \"Questa città ha già voci contro il potere, ma per ora cantano soltanto.\"")

doc.save("Day1_Rumore_Marcia_Canto_Piazza.docx")


# ============================================================
# QUEST 3 – FETCH QUEST
# ============================================================

doc = setup_doc("Giorno 1 Quest Rumore – Pacco per la Spezieria")

doc.add_paragraph(
    "Ruolo della quest: fetch quest semplice per il Giorno 1. Serve a far muovere i player tra porto, mercato e strade interne, "
    "mostrando piccoli ritardi e fastidi logistici senza dare indizi importanti."
)

doc.add_heading("Hook sulla Quest Board", 1)
doc.add_paragraph("Parcel needed from the harbor – delivery to apothecary")
doc.add_paragraph(
    "Ritirare piccolo pacco sigillato presso il molo commerciale e consegnarlo alla spezieria vicino al mercato. "
    "Pagamento alla consegna. Non aprire."
)
doc.add_paragraph("Postata da: Publius Nerva o suo assistente.")
doc.add_paragraph("Pagamento: basso.")
doc.add_paragraph("Durata prevista: 45–90 minuti.")

doc.add_heading("Fase 1 – Ritiro al porto", 1)
doc.add_paragraph(
    "Il pacco è piccolo, avvolto in tela cerata e chiuso con corda semplice. Non è illegale, non è magico in modo rilevante, "
    "non è collegato direttamente a Varro. È solo una consegna che mostra il porto in attività."
)

doc.add_heading("NPC – Assistente portuale", 2)
doc.add_paragraph("Giovane, stanco, frettoloso.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Per la spezieria, sì? Firmate qui e portatelo intero.\"")
doc.add_paragraph("\"No, non so cosa ci sia dentro. No, non voglio saperlo.\"")
doc.add_paragraph("\"Oggi tutti chiedono dove siano le cose. Io so solo dove dovrebbero essere.\"")

doc.add_heading("Fase 2 – Tragitto", 1)
doc.add_paragraph("Durante il tragitto usa uno di questi piccoli eventi, non tutti.")

doc.add_heading("Evento A – Strada bloccata", 2)
doc.add_paragraph(
    "Un carretto blocca una via stretta. Due uomini litigano su chi abbia diritto di passare per primo."
)
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Ho una consegna in ritardo da ieri!\"")
doc.add_paragraph("\"E io da prima di te!\"")
doc.add_paragraph("Funzione: mostrare traffico e logistica disordinata.")

doc.add_heading("Evento B – Bambino curioso", 2)
doc.add_paragraph(
    "Un bambino chiede se nel pacco ci sia medicina, pane o veleno. Non sa nulla, vuole solo scherzare."
)
doc.add_paragraph("Dialogo:")
doc.add_paragraph("\"Se è veleno, non datelo a mia zia. A lei serve roba più forte.\"")
doc.add_paragraph("Funzione: alleggerire il tono.")

doc.add_heading("Evento C – Controllo leggero", 2)
doc.add_paragraph(
    "Una guardia chiede cosa trasportino. Non insiste troppo, ma il controllo sembra più noioso che necessario."
)
doc.add_paragraph("Dialogo guardia:")
doc.add_paragraph("\"Consegne, pacchi, casse... oggi tutti portano qualcosa e nessuno sa mai cosa.\"")
doc.add_paragraph("Funzione: primo segnale di città che controlla di più, senza renderlo drammatico.")

doc.add_heading("Fase 3 – Consegna alla spezieria", 1)
doc.add_paragraph(
    "La spezieria è ordinata, profuma di erbe, aceto e oli. Il destinatario è infastidito dal ritardo, non dai player."
)

doc.add_heading("NPC – Speziale", 2)
doc.add_paragraph("Preciso, irritabile, ceto medio.")
doc.add_paragraph("Dialoghi:")
doc.add_paragraph("\"Finalmente. Doveva arrivare stamattina.\"")
doc.add_paragraph("\"No, non con voi. Con il porto. Sempre con il porto.\"")
doc.add_paragraph("\"Se anche le cose piccole arrivano tardi, immaginate quelle importanti.\"")

doc.add_heading("Se i player aprono il pacco", 1)
doc.add_paragraph(
    "Dentro ci sono ampolle, erbe essiccate e una piccola lista di ingredienti. Nulla di illegale."
)
doc.add_paragraph("Con Medicine o Nature CD 12:")
doc.add_paragraph(
    "Capiscono che sono ingredienti per rimedi comuni: febbre, infezioni leggere, dolori articolari."
)
doc.add_paragraph("Con Investigation CD 14:")
doc.add_paragraph(
    "Notano che una fiala manca rispetto alla lista. Non è un mistero grosso: probabilmente errore di preparazione o ritardo nel rifornimento."
)

doc.add_heading("Risoluzioni possibili", 1)
doc.add_paragraph("Consegna integra: pagamento completo.")
doc.add_paragraph("Consegna aperta ma completa: pagamento ridotto, spezziale irritato.")
doc.add_paragraph("Consegna persa o rotta: niente pagamento, ma nessuna conseguenza grave.")

doc.add_heading("Funzione al tavolo", 1)
doc.add_paragraph(
    "Questa è una quest di movimento e atmosfera. Non deve rubare tempo alle quest principali. "
    "Serve a far vedere che anche piccole consegne stanno diventando meno affidabili."
)

doc.add_heading("DM Notes", 1)
doc.add_paragraph("- Non trasformarla in contrabbando.")
doc.add_paragraph("- Non aggiungere simboli o cultisti.")
doc.add_paragraph("- Deve essere una quest leggera, utile per ritmo e immersione.")
doc.add_paragraph("Feeling finale: \"Anche le cose banali sembrano funzionare peggio del normale.\"")

doc.save("Day1_Rumore_Fetch_Pacco_Spezieria.docx")

print("Documenti creati:")
print("- Day1_Rumore_Disputa_Bottega.docx")
print("- Day1_Rumore_Marcia_Canto_Piazza.docx")
print("- Day1_Rumore_Fetch_Pacco_Spezieria.docx")