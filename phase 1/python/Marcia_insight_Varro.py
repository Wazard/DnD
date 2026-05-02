from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

style = doc.styles["Normal"]
style.font.name = "Aptos"
style.font.size = Pt(10.5)

title = doc.add_heading("Varro – Racconto di Marcia", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Uso consigliato: da leggere ai giocatori nel Giorno 9, solo se hanno interagito più volte con Marcia "
    "e hanno guadagnato la sua fiducia. Marcia non fa un rapporto politico: racconta, accusa, interpreta. "
    "È una barda influente, amata nei bassifondi e ascoltata dal ceto medio. Il suo discorso deve sembrare "
    "una confessione rabbiosa, quasi una ballata detta a bassa voce."
)

doc.add_heading("Nota di tono per il DM", 1)
doc.add_paragraph(
    "Marcia deve parlare come chi sa usare le parole per accendere una stanza. "
    "Non è una funzionaria, non è una spia, non è una contabile. "
    "È una barda: trasforma voci e sospetti in immagini. "
    "Non dire tutto in modo pulito. Lascia che alcune frasi sembrino più sentite che provate."
)

doc.add_heading("Racconto di Marcia", 1)

doc.add_paragraph(
    "Marcia guarda verso la strada, dove il rumore del mercato arriva stanco, più basso del solito."
)

doc.add_paragraph(
    "«Roma ha cambiato musica.»"
)

doc.add_paragraph(
    "«All’inizio era solo una nota stonata. Un carico in ritardo. Un banco senza farina. "
    "Un mercante che rideva meno del giorno prima. Roba piccola. Roba che la gente ricca chiama "
    "fluttuazione, e la gente povera chiama cena saltata.»"
)

doc.add_paragraph(
    "Sorride appena, ma senza allegria."
)

doc.add_paragraph(
    "«Poi le note sono diventate due. Poi tre. Poi tutta la città ha iniziato a suonare male.»"
)

doc.add_paragraph(
    "«I sacchi spariscono, ma non sempre. Le rotte si chiudono, ma non per tutti. "
    "I prezzi salgono, ma alcune tavole restano piene. E quando una canzone cambia solo per alcuni, "
    "non è il vento. È qualcuno che tira le corde.»"
)

doc.add_heading("Il nome che torna", 2)

doc.add_paragraph(
    "«Io canto nelle sale dove i mercanti bevono per sembrare coraggiosi. "
    "Canto nelle strade dove i bambini rubano croste di pane e fingono che sia un gioco. "
    "Canto nei cortili dove le donne parlano sottovoce perché le pareti hanno orecchie.»"
)

doc.add_paragraph(
    "«E sapete cosa succede quando ascolti abbastanza a lungo? I nomi tornano. "
    "Cambiano le bocche, cambia il vino, cambia la paura. Ma certi nomi tornano.»"
)

doc.add_paragraph(
    "Fa una pausa."
)

doc.add_paragraph(
    "«Varro.»"
)

doc.add_paragraph(
    "«Mai urlato. Mai sporco di fango. Mai visto rompere una porta o rubare un sacco. "
    "Quelli come lui non rubano con le mani. Fanno in modo che altri chiamino furto ciò che loro hanno già venduto.»"
)

doc.add_heading("La rete", 2)

doc.add_paragraph(
    "«Non immaginatevi un uomo al centro di una stanza buia che dà ordini a tutti. "
    "Sarebbe troppo semplice. Troppo onesto, quasi.»"
)

doc.add_paragraph(
    "«No. Varro non ha una catena. Ha una rete. A uno promette una rotta sicura. "
    "A un altro un permesso più veloce. A un altro ancora dice soltanto: collabora, e i tuoi carri arriveranno.»"
)

doc.add_paragraph(
    "«E così ognuno tiene un filo. Uno solo. Nessuno pensa di reggere il cappio.»"
)

doc.add_paragraph(
    "«Il bello delle reti è questo: da lontano sembrano protezione. Da vicino, scopri che servono anche a trattenere.»"
)

doc.add_heading("La fame", 2)

doc.add_paragraph(
    "«La fame è una brutta bestia, ma è paziente. Non entra sfondando la porta. "
    "Si siede prima accanto al fuoco. Aspetta. Ti guarda dividere il pane più sottile. "
    "Poi ti guarda mentire ai bambini dicendo che hai già mangiato.»"
)

doc.add_paragraph(
    "«E mentre questo succede nei bassifondi, nei quartieri alti discutono di procedure. "
    "Procedure. Che bella parola. Una parola pulita per dire: aspetta ancora.»"
)

doc.add_paragraph(
    "«Ma la fame non aspetta. E qualcuno lo sa.»"
)

doc.add_paragraph(
    "«Qualcuno sa che un popolo affamato non chiede giustizia. Prima chiede pane. "
    "Poi chiede guardie. Poi chiede un uomo che dica: posso rimettere ordine.»"
)

doc.add_heading("La ribellione", 2)

doc.add_paragraph(
    "«Non crediate che io sia cieca. La rabbia là fuori è vera. "
    "La gente urla perché ha fame. Spinge perché ha paura. Rompe perché nessuno la ascolta finché non rompe qualcosa.»"
)

doc.add_paragraph(
    "«Ma ogni volta che la città si agita, Varro diventa più immobile. "
    "Ogni volta che qualcuno lancia una pietra, lui sembra più ragionevole. "
    "Ogni volta che un povero perde il controllo, un ricco può dire: vedete? Serve ordine.»"
)

doc.add_paragraph(
    "«Forse non ha scritto lui ogni rivolta. Ma sa benissimo leggere il copione.»"
)

doc.add_heading("Il governo", 2)

doc.add_paragraph(
    "«Il governo? Il governo è un coro di uomini eleganti che cantano sempre dopo che la scena è già finita.»"
)

doc.add_paragraph(
    "«Alcuni non vedono. Alcuni vedono e voltano lo sguardo. Alcuni aspettano di capire da che parte cade la moneta.»"
)

doc.add_paragraph(
    "«E Cassian...»"
)

doc.add_paragraph(
    "Marcia fa una smorfia."
)

doc.add_paragraph(
    "«Cassian parla come un registro contabile. Tutto in ordine, tutto legale, tutto necessario. "
    "Non so se sappia davvero per chi sta aprendo le porte. Forse sì. Forse no. "
    "Ma ogni volta che una cosa sporca ha bisogno di sembrare pulita, c’è sempre qualcuno come lui con un sigillo in mano.»"
)

doc.add_heading("La maschera di Varro", 2)

doc.add_paragraph(
    "«Varro non vuole entrare con una spada. Non gli serve. "
    "Vuole entrare con applausi stanchi, con bocche affamate, con funzionari che dicono: è temporaneo.»"
)

doc.add_paragraph(
    "«Temporaneo. Un’altra bella parola. Le catene migliori iniziano sempre temporanee.»"
)

doc.add_paragraph(
    "«Lo chiameranno coordinatore. Commissario. Responsabile delle scorte. "
    "Gli daranno un titolo lungo abbastanza da nascondere la verità semplice: "
    "chi controlla il grano controlla il giorno. Chi controlla i porti controlla il domani.»"
)

doc.add_paragraph(
    "«E se gli lasciano anche le guardie, allora Roma non avrà più bisogno di votare per obbedire.»"
)

doc.add_heading("Ciò che Marcia sa e ciò che teme", 2)

doc.add_paragraph(
    "«Non posso provarvi tutto. Non ancora. Le mie prove sono voci, graffi sui registri, "
    "mercanti che cambiano discorso, madri che non comprano più carne, scaricatori che spariscono dopo il turno di notte.»"
)

doc.add_paragraph(
    "«Ma io vivo di voci. Le voci sono il primo fumo prima dell’incendio.»"
)

doc.add_paragraph(
    "«E vi dico questo: Varro sta guadagnando troppo bene da una tragedia che dice di voler risolvere.»"
)

doc.add_paragraph(
    "Marcia si avvicina appena, abbassando la voce."
)

doc.add_paragraph(
    "«Quando un uomo vende acqua vicino a una casa che brucia, chiedetevi sempre chi ha acceso la torcia.»"
)

doc.add_heading("Chiusura", 2)

doc.add_paragraph(
    "«Io non vi chiedo di credere alla mia canzone. Le canzoni mentono, a volte. "
    "Rendono belli anche gli orrori.»"
)

doc.add_paragraph(
    "«Vi chiedo di guardare la scena quando gli attori pensano che nessuno stia guardando. "
    "Seguite chi resta pieno quando tutti hanno fame. Seguite chi passa quando tutti vengono fermati. "
    "Seguite chi sorride quando la città chiede aiuto.»"
)

doc.add_paragraph(
    "«E quando Varro salirà davanti a tutti per dire che può salvarci...»"
)

doc.add_paragraph(
    "Marcia stringe la mascella."
)

doc.add_paragraph(
    "«...guardate bene le sue mani. Non saranno sporche. È questo che dovrebbe farvi paura.»"
)

doc.add_heading("Versione breve se i player non hanno abbastanza fiducia", 1)

doc.add_paragraph(
    "Usa questa versione se i giocatori hanno parlato con Marcia solo una o due volte."
)

doc.add_paragraph(
    "«Non so ancora provarlo, ma Varro è troppo vicino a ogni problema e troppo lontano da ogni colpa. "
    "I carichi mancano, i prezzi salgono, la gente ha fame, e lui è l’unico che sembra sempre pronto con una soluzione. "
    "Io canto per vivere, e so riconoscere un ritornello quando torna. Questo torna troppo spesso.»"
)

doc.add_paragraph(
    "«Se volete capire chi muove Roma, non guardate chi urla. Guardate chi resta calmo mentre tutti gli altri urlano.»"
)

doc.add_heading("Note per il DM", 1)

doc.add_paragraph(
    "- Non farla parlare come una funzionaria.\n"
    "- Non farle dare prove complete.\n"
    "- Deve essere convincente, non onnisciente.\n"
    "- Deve accendere dubbi nei player, non chiudere l’indagine.\n"
    "- Se i player hanno già sospetti forti, Marcia li conferma emotivamente.\n"
    "- Se i player sono ancora confusi, Marcia dà loro una lente: guardare chi beneficia dal caos."
)

doc.save("Marcia_Racconto_Varro_Bardo.docx")

print("Documento creato: Marcia_Racconto_Varro_Bardo.docx")