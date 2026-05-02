from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# Fonte di partenza: lista NPC caricata dall'utente. :contentReference[oaicite:0]{index=0}

OUTPUT_FILE = "Lista_NPC_Campagna_Riorganizzata.docx"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_text(cell, text, bold=False):
    cell.text = ""
    p = cell.paragraphs[0]
    run = p.add_run(text)
    run.bold = bold
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.name = "Aptos"
            run.font.size = Pt(9)


def style_table(table, header_fill="2F2F2F"):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"

    for row_idx, row in enumerate(table.rows):
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(2)
                paragraph.paragraph_format.space_before = Pt(0)
                for run in paragraph.runs:
                    run.font.name = "Aptos"
                    run.font.size = Pt(9)

            if row_idx == 0:
                set_cell_shading(cell, header_fill)
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.font.bold = True
                        run.font.color.rgb = RGBColor(255, 255, 255)


def add_heading(doc, text, level=1):
    heading = doc.add_heading(text, level)
    for run in heading.runs:
        run.font.name = "Aptos"
    return heading


def add_note(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.15)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.italic = True
    run.font.name = "Aptos"
    run.font.size = Pt(9.5)


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(item)
        run.font.name = "Aptos"
        run.font.size = Pt(10)


def add_npc_table(doc, rows):
    table = doc.add_table(rows=1, cols=4)
    headers = ["Nome", "Ruolo", "Descrizione fisica", "Carattere / uso al tavolo"]

    for i, h in enumerate(headers):
        set_cell_text(table.rows[0].cells[i], h, bold=True)

    for name, role, desc, personality in rows:
        cells = table.add_row().cells
        set_cell_text(cells[0], name, bold=True)
        set_cell_text(cells[1], role)
        set_cell_text(cells[2], desc)
        set_cell_text(cells[3], personality)

    style_table(table)
    return table


doc = Document()

section = doc.sections[0]
section.top_margin = Inches(0.6)
section.bottom_margin = Inches(0.6)
section.left_margin = Inches(0.6)
section.right_margin = Inches(0.6)

styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(10.5)

title = doc.add_heading("LISTA NPC – RETE MERCANTILE, CONTRABBANDO E MERCATO NERO", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = subtitle.add_run("Documento di supporto rapido per il DM")
r.italic = True
r.font.name = "Aptos"
r.font.size = Pt(11)

add_heading(doc, "Uso del documento", 1)
add_bullets(doc, [
    "Supporto rapido al tavolo per nomi, ruoli e fazioni.",
    "Tenere separati mercanti fedeli, mercanti indipendenti, contrabbandieri e mercato nero.",
    "Non introdurre tutti gli NPC subito: usa pochi nomi ricorrenti per creare familiarita.",
    "Gli NPC non devono essere tutti colpevoli allo stesso modo: alcuni sono corrotti, altri spaventati, altri semplicemente opportunisti.",
    "La rete di Varro deve sembrare commerciale e politica; Aulus rappresenta la parte violenta, Cassian quella istituzionale, Lucius quella mercantile."
])

add_heading(doc, "Mappa rapida delle fazioni", 1)

faction_table = doc.add_table(rows=1, cols=4)
for i, h in enumerate(["Fazione", "Volto pubblico", "Comportamento", "Uso in campagna"]):
    set_cell_text(faction_table.rows[0].cells[i], h, bold=True)

faction_rows = [
    (
        "Uomini fedeli a Gaius Varro",
        "Nobili, funzionari, intermediari e guardie private.",
        "Controllati, formali, mai apertamente criminali quando sono osservati.",
        "Servono a far sembrare Varro distante dalla violenza diretta."
    ),
    (
        "Mercanti fedeli a Varro",
        "Mercanti protetti, gilda corrotta, operatori favoriti.",
        "Stabili, poco inclini a discutere prezzi, stranamente meno colpiti dalla crisi.",
        "Rivelano il pattern economico senza puntare subito a Varro."
    ),
    (
        "Mercanti non fedeli a Varro",
        "Mercanti indipendenti, artigiani, bottegai, capitani commerciali.",
        "Instabili, sotto pressione, piu inclini a parlare se protetti o aiutati.",
        "Danno ai player prove, lamentele e punti di vista dal basso."
    ),
    (
        "Contrabbandieri della Ribellione",
        "Contrabbandieri ideologici, arrabbiati, poco organizzati.",
        "Diretti, nervosi, motivati piu dalla rabbia che dal profitto.",
        "Servono a preparare la fase ribelle senza renderla subito centrale."
    ),
    (
        "Mercato Nero",
        "Micro-citta sotterranea con regole, polizia, debiti e venditori.",
        "Freddo, coerente, pericoloso. Criminale ma non caotico.",
        "Rifugio per razze insolite, informazioni, contrabbando e materiali rari."
    ),
]

for row in faction_rows:
    cells = faction_table.add_row().cells
    for i, value in enumerate(row):
        set_cell_text(cells[i], value)

style_table(faction_table)

add_heading(doc, "1. Uomini fedeli a Gaius Varro", 1)
add_note(doc, "Questi NPC sono il nucleo operativo e politico di Varro. Non devono sembrare una banda: devono sembrare uomini rispettabili, utili o inevitabili.")

add_npc_table(doc, [
    (
        "Aulus Seneca",
        "Capo operativo criminale",
        "Uomo robusto, volto duro, barba corta, mani rovinate da vecchie risse. Veste in modo pratico, con mantello scuro e coltello sempre a portata.",
        "Brutale ma non stupido. Non nomina Varro, non spiega il piano completo ai suoi uomini. Usa protezione, minacce e paura come strumenti commerciali."
    ),
    (
        "Cassian Rulfo",
        "Funzionario nobile / braccio istituzionale",
        "Nobile asciutto, abiti formali, postura rigida, mani sempre pulite. Porta documenti, sigilli e anelli piu spesso di armi.",
        "Freddo, legale, pericoloso. Non minaccia: protocolla. Trasforma la corruzione in procedura e la violenza in regolamento."
    ),
    (
        "Titus Marcellus",
        "Bodyguard 1 di Varro",
        "Ex-soldato alto e largo, collo taurino, naso rotto, armatura sobria ma costosa. Tiene sempre una mano vicina all'elsa.",
        "Silenzioso, professionale, non provoca. Si muove prima che Varro debba chiedere. Perfetto per intimidire senza parlare."
    ),
    (
        "Septimus Lupo",
        "Bodyguard 2 di Varro",
        "Uomo piu magro e rapido di Titus, capelli scuri, occhi sempre in movimento, cicatrici piccole sulle dita.",
        "Osservatore, diffidente, piu pericoloso in mezzo alla folla. Nota pedinamenti, mani troppo vicine e sguardi insistenti."
    ),
])

add_heading(doc, "Note DM – Uomini di Varro", 2)
add_bullets(doc, [
    "Aulus non deve incontrare Varro direttamente in pubblico.",
    "Cassian puo incontrare Varro per motivi sociali o politici, ma mai con prove incriminanti evidenti.",
    "Le guardie di Varro servono a far capire che avvicinarlo e possibile, ma non gratuito.",
    "Se i player pedinano troppo spesso questi NPC, iniziano a essere ricordati."
])

add_heading(doc, "2. Mercanti fedeli a Varro", 1)
add_note(doc, "Questi mercanti non sono tutti fanatici di Varro. Molti sono opportunisti: si sono allineati per non perdere soldi, accesso o protezione.")

add_npc_table(doc, [
    (
        "Lucius Livius",
        "Secondo in carica della Gilda dei Mercanti",
        "Uomo del ceto medio ben vestito, ordinato, con mani macchiate d'inchiostro. Non appare ricco come un nobile, ma vive meglio della maggior parte dei mercanti.",
        "Controllato, amministrativo, prudente. Coordina mercanti corrotti e coperture interne alla gilda. Non incontra mai Aulus. E' la faccia pulita della corruzione commerciale."
    ),
    (
        "Marcus Livius",
        "Fratello mercante di Lucius",
        "Simile al fratello ma meno elegante, piu stanco e pratico. Porta spesso tavolette, ricevute e liste di carico.",
        "Meno politico di Lucius, piu operativo. Aiuta a coordinare mercanti corrotti di livello medio-basso e a mantenere versioni coerenti."
    ),
    (
        "Titus Falco",
        "Magazziniere fedele",
        "Uomo robusto, pelle segnata dal lavoro, mani forti, tunica sempre impolverata di farina, sale o polvere di legno.",
        "Parla poco e guarda sempre chi ascolta. Sa molto sui carichi, ma non vuole essere il primo a cadere. Utile come ponte tra magazzini e rete di Varro."
    ),
    (
        "Publius Nerva",
        "Apprendista di Titus",
        "Ragazzo giovane, magro, spesso con inchiostro sulle dita e occhi cerchiati. Si muove come chi ha paura di essere chiamato.",
        "Ansioso, impressionabile, piu facile da far parlare. Sa pezzi di verita, ma non capisce il piano. Ottimo per indizi incompleti."
    ),
    (
        "Quintus Salvius",
        "Capitano commerciante di mare",
        "Capitano abbronzato, capelli grigi legati, abiti da mare migliori del necessario. Odora di sale, metallo e stoffe umide.",
        "Commerciale, secco, poco sentimentale. Trasporta pesce, metalli, tessuti e riso. Se gli conviene, chiude un occhio su priorita sospette."
    ),
    (
        "Decimus Varian",
        "Mercante d'armi",
        "Uomo elegante ma con mani da fabbro, barba curata, anelli semplici, sguardo da negoziatore.",
        "Non ama la violenza gratuita, ma vende a chi paga. Fedelta a Varro basata su protezione e vantaggio commerciale."
    ),
    (
        "Brutus Verro",
        "Mercante di grano / falsa pista",
        "Mercante medio-alto, ventre pronunciato, tunica di buona qualita, anelli troppo visibili per sembrare discreto. Sempre accompagnato da un contabile o da due facchini.",
        "Opportunista e colpevole, ma non mastermind. Accumula scorte, compra priorita, falsifica registri e danneggia rivali. Perfetto come falsa pista tra giorno 3 e giorno 6."
    ),
    (
        "Servius Atranus",
        "Contabile di Brutus Verro",
        "Uomo magro, tunica troppo pulita per i magazzini, mani macchiate d'inchiostro, sguardo sempre basso.",
        "Vile ma non malvagio. Scrive cio che gli viene ordinato. Puo tradire Brutus se capisce che verra sacrificato come capro espiatorio."
    ),
    (
        "Flavius Corvin",
        "Mercante di pozioni e oggetti magici",
        "Uomo pallido, capelli lisci e neri, dita sottili, abiti con molte tasche interne. Profuma di alcool, erbe e cera.",
        "Educato, ambiguo, mai sorpreso. Vende oggetti utili e fa poche domande. Sa quali clienti sono protetti."
    ),
    (
        "Caius Rutilo",
        "Ferramenta umano",
        "Uomo massiccio, braccia forti, grembiule di cuoio, volto sempre sudato. Tiene armi, armature, grimaldelli, trappole e frecce.",
        "Pragmatico, poco empatico. Vende a chi paga e non discute prezzi. Fedelta a Varro dovuta a protezione e forniture garantite."
    ),
])

add_heading(doc, "Note DM – Mercanti fedeli a Varro", 2)
add_bullets(doc, [
    "Comportamento stabile: parlano poco, non discutono prezzi, non sembrano disperati.",
    "Non renderli tutti apertamente malvagi. Alcuni sono solo troppo comodi nella crisi.",
    "Brutus Verro deve sembrare abbastanza colpevole da diventare una pista seria, ma troppo piccolo per spiegare tutto.",
    "Se Brutus viene incastrato pubblicamente, Cassian puo usare il caso per giustificare controlli piu duri sulla gilda."
])

add_heading(doc, "3. Mercanti non fedeli a Varro", 1)
add_note(doc, "Questi NPC sono sotto pressione. Sono piu nervosi, piu inclini a parlare e piu esposti agli errori logistici, alla fame e alle minacce.")

add_npc_table(doc, [
    (
        "Bobbins McTwist",
        "Capo della Gilda dei Mercanti",
        "Gnomo energico, capelli spettinati, abiti eleganti ma sempre un po' stropicciati, occhiali piccoli e molte pergamene sotto braccio.",
        "Intelligente, sovraccarico, irritabile. Cerca di tenere insieme la gilda mentre una parte gli marcisce sotto. Puo aiutare i player, ma teme lo scandalo."
    ),
    (
        "Vibius Ennio",
        "Mercante di alimenti e materiali da cucina",
        "Uomo largo, mani da cuoco e mercante, grembiule spesso macchiato, volto stanco.",
        "Pratico e preoccupato. Capisce prima di altri che la crisi colpira cucine, taverne e famiglie comuni."
    ),
    (
        "Sergius Dato",
        "Mercante d'armi indipendente",
        "Uomo secco, barba corta, una cicatrice sulla guancia, armatura leggera anche dietro il banco.",
        "Diffidente ma diretto. Non ama Varro perche vede cambiare le forniture e i prezzi senza ragione militare."
    ),
    (
        "Maro Silanus",
        "Capitano commerciante di mare",
        "Capitano anziano, pelle bruciata dal sole, mani rovinate dalle corde, mantello salato dal mare.",
        "Orgoglioso, rumoroso, poco diplomatico. Trasporta pesce, metalli, pietre e artefatti. Parla se si sente rispettato."
    ),
    (
        "Gnaeus Petron",
        "Mercante di pozioni e pergamene",
        "Uomo sottile, occhi stanchi, dita macchiate di inchiostro e reagenti, abiti pieni di piccole tasche.",
        "Nervoso, preciso, sotto pressione. Piu disposto a parlare se i player dimostrano competenza magica o discrezione."
    ),
    (
        "Lartius Vero",
        "Panettiere",
        "Uomo con braccia infarinate, volto buono ma tirato dalla stanchezza, vestiti semplici e mani sempre screpolate.",
        "Onesto, arrabbiato, vicino alla gente comune. Perfetto per mostrare gli effetti reali della crisi: pane, farina, fame, famiglie."
    ),
    (
        "Octavius Brenno",
        "Gioielliere",
        "Uomo curato, capelli pettinati, mani fini, occhio esperto. Il suo banco e piccolo ma ordinato.",
        "Cauto, calcolatore, poco eroico. Nota movimenti strani di monete, metalli e pegni. Parla solo se gli conviene o se e spaventato."
    ),
    (
        "Borin Martelferro",
        "Ferramenta nano",
        "Nano robusto, barba intrecciata, mani enormi, grembiule da lavoro, sguardo duro e diretto.",
        "Orgoglioso, brusco, affidabile. Odia essere trattato come manodopera inferiore. Puo diventare un alleato forte se i player lo aiutano."
    ),
])

add_heading(doc, "Note DM – Mercanti non fedeli", 2)
add_bullets(doc, [
    "Sono instabili, sotto pressione e piu inclini a parlare.",
    "Non sanno tutto. Vedono effetti: ritardi, priorita strane, prezzi, minacce, controlli selettivi.",
    "Usali per far emergere il danno umano della crisi.",
    "Se i player li proteggono, possono diventare una rete informativa."
])

add_heading(doc, "4. Contrabbandieri della Ribellione", 1)
add_note(doc, "Questi contrabbandieri non sono professionisti puliti. Sono arrabbiati, disorganizzati e motivati piu da ideologia che da profitto. Non introdurli tutti in fase 1.")

add_npc_table(doc, [
    (
        "Brutus Cella",
        "Coordinatore ribelle minore",
        "Uomo dai capelli rasati, spalle larghe, occhi infossati, mantello logoro ma pulito.",
        "Diretto e sospettoso. Vuole aiutare la gente, ma usa metodi sempre piu duri. Non ama i nobili e non si fida dei mercanti."
    ),
    (
        "Naro \"il Magro\"",
        "Corriere e contrabbandiere",
        "Uomo altissimo e secco, volto scavato, dita lunghe, passo silenzioso.",
        "Veloce, nervoso, sempre pronto a scappare. Sa passaggi piccoli, porte secondarie e strade sporche."
    ),
    (
        "Silas Ferox",
        "Contrabbandiere armato",
        "Uomo massiccio, barba incolta, un orecchio tagliato, arma sempre visibile.",
        "Impulsivo, violento se provocato, ma non crudele senza motivo. Crede che la citta sopra capisca solo la forza."
    ),
    (
        "Dente",
        "Picchiatore ribelle",
        "Uomo basso e largo, sorriso rovinato, mani enormi, giacca senza maniche.",
        "Poco raffinato, molto fedele. Utile per intimidazioni e trasporti rischiosi."
    ),
    (
        "Corvo Nero",
        "Vedetta e messaggero",
        "Figura sottile sempre incappucciata, voce bassa, movimenti rapidi.",
        "Osservatore, parla poco, vede molto. Potrebbe essere uomo o donna: nessuno nel giro lo specifica."
    ),
    (
        "Lico",
        "Giovane contrabbandiere",
        "Ragazzo sporco di fuliggine, occhi accesi, coltello troppo grande per la sua mano.",
        "Idealista, arrabbiato, facilmente manipolabile. Rappresenta la parte giovane e disperata della ribellione."
    ),
    (
        "Tiber \"Mani Rotte\"",
        "Ex-lavoratore portuale",
        "Uomo con dita storte e mal guarite, schiena curva, voce ruvida.",
        "Odia il sistema portuale e chi lo ha sfruttato. Conosce carichi, turni e magazzini meglio di molti funzionari."
    ),
    (
        "Varo Scuro",
        "Contatto ribelle ambiguo",
        "Uomo dalla pelle olivastra, barba corta, cappuccio scuro, occhi sempre mezzi chiusi.",
        "Piu freddo degli altri. Potrebbe essere utile o doppiogiochista. Perfetto se serve una figura ambigua nella ribellione."
    ),
])

add_heading(doc, "Note DM – Ribellione", 2)
add_bullets(doc, [
    "Diretti, disorganizzati, motivati piu da ideologia che profitto.",
    "Non devono sembrare subito 'i buoni'. Devono essere comprensibili, ma pericolosi.",
    "Usali per far capire che la crisi economica sta creando risposta politica violenta.",
    "Marcia non deve guidarli subito: la sua fase ribelle arriva dopo."
])

add_heading(doc, "5. Mercato Nero – Autorita e gestione", 1)
add_note(doc, "Il mercato nero non e un negozio illegale: e una micro-citta sotterranea. Ha regole, polizia, debiti, residenti e una propria idea di ordine.")

add_npc_table(doc, [
    (
        "Arach-Sul \"Il Tessitore\"",
        "Capo del mercato nero",
        "Drider enorme, elegante e spaventoso. Corpo aracnide nero-bluastro, busto drow magro, sete scure, anelli d'argento e maschera sottile sul volto.",
        "Calmo, controllato, mai impulsivo. Vede il mercato come una tela di debiti, favori e minacce. Non e sadico gratuitamente, ma chi rompe le regole viene rimosso senza teatralita."
    ),
    (
        "Veyra Nhal",
        "Mano destra / diplomatica",
        "Drow donna, pelle grigio-violacea, capelli bianchi raccolti con spine d'osso, occhi color ambra, abiti sobri ma impeccabili.",
        "Fredda, precisa, quasi notarile. Gestisce accordi, accessi, permessi, clienti pericolosi e trattative delicate."
    ),
    (
        "Borso \"Tre Denti\"",
        "Capo della sicurezza",
        "Mezzorco massiccio, un occhio cieco, tre denti d'oro, braccia piene di cicatrici, corazza composta da pezzi non abbinati.",
        "Diretto, pragmatico, poco paziente. Finge di essere piu stupido di quanto sia. Rispetta chi segue le regole."
    ),
    (
        "I Fratelli Muta",
        "Polizia del mercato",
        "Due gemelli changeling o umani deformi, altissimi, rasati, volti quasi identici, bocche cucite solo in parte. Comunicano con gesti e fischi bassi.",
        "Silenziosi, brutali, efficienti. Intervengono quando qualcuno ruba, porta guardie dall'alto, rompe patti o minaccia venditori autorizzati."
    ),
])

add_heading(doc, "6. Mercato Nero – Informazioni, denaro e servizi", 1)

add_npc_table(doc, [
    (
        "Mira dei Sussurri",
        "Informazioni / spionaggio",
        "Halfling minuta, capelli neri cortissimi, occhi vivaci, abiti comuni e anonimi.",
        "Allegra, curiosa, insopportabilmente informata. Sa chi deve soldi, chi tradisce, chi mente e chi ha paura. Non vende informazioni: vende conseguenze."
    ),
    (
        "Kharim il Pesatore",
        "Banchiere / cambiavalute",
        "Nano calvo, barba intrecciata con fili di rame, mani sporche di polvere metallica, banco protetto da grate e serrature.",
        "Ossessivo, sospettoso, incorruttibile nel modo peggiore. Valuta monete, gemme, debiti, ostaggi e promesse."
    ),
    (
        "Sibilla Rossa",
        "Curatrice illegale / chirurgia",
        "Tiefling anziana, pelle color rame scuro, piccole corna levigate, occhi lattiginosi, mani ferme, grembiuli sempre puliti.",
        "Burbera, materna in modo aggressivo. Cura chi paga, ma non lascia morire i bambini. Odia nobili, preti ipocriti e gente che urla nel suo ambulatorio."
    ),
    (
        "Padre Senza Campana",
        "Predicatore clandestino",
        "Umano anziano, ex-sacerdote, barba grigia, mani tremanti, veste religiosa senza simboli ufficiali, campanella senza batacchio al collo.",
        "Dolce, inquietante, ambiguo. Offre conforto a chi non puo pregare nei templi sopra. Crede che chi vive sotto sia gia stato dimenticato dagli dei ufficiali."
    ),
])

add_heading(doc, "7. Mercato Nero – Merci rare, alchimia e oggetti proibiti", 1)

add_npc_table(doc, [
    (
        "Nereth Kaul",
        "Alchimista e veleni",
        "Drow maschio pallido, dita macchiate di reagenti, occhiali con lenti verdi, capelli bianchi sporchi di fuliggine.",
        "Nervoso, geniale, moralmente flessibile. Non ama la violenza diretta, ma vende cose che la rendono molto piu efficiente."
    ),
    (
        "Eshka Vetro-Nero",
        "Contrabbandiera di oggetti rari",
        "Mezzelfa o drow mezzosangue, pelle cenere chiara, capelli rasati da un lato, un occhio coperto da lente nera, guanti sottili.",
        "Affascinante, veloce, bugiarda professionista. Ama gli oggetti proibiti piu delle persone, ma non tradisce Arach-Sul."
    ),
    (
        "Olma la Tessicarne",
        "Riparatrice di oggetti organici / materiali strani",
        "Goblin anziana, gobba, occhiali troppo grandi, dita sorprendentemente delicate. Vende ossa levigate, pelle trattata, fili, colle, denti, scaglie e materiali recuperati.",
        "Entusiasta, macabra, priva di senso del disgusto. Non e crudele: considera tutto materiale. Perfetta per rifinire drop mostruosi."
    ),
    (
        "Zhara delle Lame Basse",
        "Addestratrice / duellante",
        "Drow giovane, atletica, capelli bianchi corti, cicatrice diagonale sul labbro, due lame curve.",
        "Competitiva, feroce, ma con un codice. Addestra guardie, tagliagole e chi vuole sopravvivere nei tunnel. Non tollera vigliacchi che colpiscono bambini o clienti disarmati dentro il mercato."
    ),
])

add_heading(doc, "8. Mercato Nero – Guide, messaggi e ricettazione", 1)

add_npc_table(doc, [
    (
        "Nico \"Lanterna\"",
        "Guida dei tunnel",
        "Gnomo magrissimo, pelle olivastra, occhi grandi, capelli pieni di polvere bianca, lanterna con vetri colorati e cintura piena di chiavi inutili.",
        "Parla troppo, ride nei momenti sbagliati, ma conosce ogni tunnel, passaggio e uscita secondaria. Codardo in combattimento, coraggioso quando si tratta di perdersi al posto degli altri."
    ),
    (
        "Lyr \"Mezza-Notte\"",
        "Cantore / intrattenitore / messaggero",
        "Drow nonbinary, corpo sottile, abiti neri e blu, voce bellissima e innaturalmente bassa, tatuaggi sulle mani simili a spartiti.",
        "Seducente, malinconico, attento. Lavora come musicista, ma trasporta messaggi tra tavoli e fazioni. Non mente spesso: preferisce dire verita incomplete."
    ),
    (
        "Gavro il Topo Pulito",
        "Ricettatore minore",
        "Umano basso, sempre profumato, capelli impomatati, baffi sottili. Veste troppo bene per il posto e troppo male per sembrare nobile.",
        "Viscido, codardo, utilissimo. Compra roba rubata, vende mappe mezze vere e sa dove trovare quasi tutto. NPC che i player odieranno ma continueranno a cercare."
    ),
])

add_heading(doc, "Note DM – Mercato Nero", 2)
add_bullets(doc, [
    "Non introdurre tutti subito.",
    "Alla prima visita mostra solo Nico, Borso o una sentinella, piu 2-3 venditori minori.",
    "Arach-Sul deve comparire solo quando i player rompono una regola grossa, portano un'offerta importante o diventano abbastanza interessanti.",
    "Il mercato nero non e piu buono della citta sopra: e solo piu coerente.",
    "Sopra fingono giustizia e praticano corruzione. Sotto ammettono il prezzo di ogni cosa."
])

add_heading(doc, "9. Frasi utili al tavolo", 1)

quote_table = doc.add_table(rows=1, cols=2)
set_cell_text(quote_table.rows[0].cells[0], "NPC / fazione", bold=True)
set_cell_text(quote_table.rows[0].cells[1], "Frase", bold=True)

quote_rows = [
    ("Arach-Sul", "\"Qui non vendiamo merci. Vendiamo possibilita.\""),
    ("Varro", "\"La carita non basta. Serve ordine.\""),
    ("Cassian", "\"La legge non e crudele. E precisa.\""),
    ("Aulus", "\"Protezione non e una tassa. E un favore che ti conviene accettare.\""),
    ("Brutus Verro", "\"Io non ho creato la fame. Ho solo capito prima degli altri che stava arrivando.\""),
    ("Lucius Livius", "\"Un ritardo e un errore. Dieci ritardi sono una storia da raccontare bene.\""),
    ("Bobbins McTwist", "\"La gilda non cade per un carico perso. Cade quando tutti fingono che nessuno l'abbia visto cadere.\""),
    ("Marcia", "\"Quando la legge arriva solo nei bassifondi, non e legge. E bastone.\""),
    ("Mercato Nero", "\"Sopra vi mentono gratis. Qui almeno vi dicono quanto costa la verita.\""),
]

for faction, quote in quote_rows:
    cells = quote_table.add_row().cells
    set_cell_text(cells[0], faction, bold=True)
    set_cell_text(cells[1], quote)

style_table(quote_table)

add_heading(doc, "10. Regole pratiche di introduzione", 1)
add_bullets(doc, [
    "Fase 1, giorni 1-5: mostra soprattutto mercanti, magazzinieri, Varro, Cassian, Marcia e qualche uomo di Aulus.",
    "Giorno 3: fai emergere Brutus Verro come falsa pista credibile.",
    "Giorno 5-6: permetti ai player di incastrare Brutus Verro, ma non far crollare il piano di Varro.",
    "Mercato nero: mostrane solo una parte alla prima visita. Deve sembrare piu grande di quello che i player riescono a vedere.",
    "Ribellione: non introdurre troppi nomi prima che Marcia inizi davvero a politicizzarsi.",
    "Riutilizza gli stessi NPC per creare familiarita. Un NPC visto due volte vale piu di cinque nomi nuovi."
])

add_heading(doc, "11. Sintesi delle colpe", 1)

guilt_table = doc.add_table(rows=1, cols=3)
for i, h in enumerate(["Figura", "Colpa reale", "Cosa NON deve sapere / fare"]):
    set_cell_text(guilt_table.rows[0].cells[i], h, bold=True)

guilt_rows = [
    ("Gaius Varro", "Regia politica ed economica del collasso.", "Non si sporca direttamente le mani in pubblico."),
    ("Cassian Rulfo", "Copertura istituzionale, controlli selettivi, pressione legale.", "Non agisce come criminale da strada."),
    ("Lucius Livius", "Copertura commerciale e coordinamento dei mercanti corrotti.", "Non incontra Aulus e non usa violenza diretta."),
    ("Aulus Seneca", "Minacce, protezione forzata, circolazione sporca, pressione sui lavoratori.", "Non deve rivelare Varro o il piano completo."),
    ("Brutus Verro", "Accumulo scorte, falsificazione registri, priorita comprate.", "Non e il mastermind. Deve essere colpevole ma insufficiente."),
    ("Mercanti non fedeli", "Possono mentire o difendersi, ma sono soprattutto vittime della pressione.", "Non devono sapere tutto troppo presto."),
    ("Mercato Nero", "Compra e vende possibilita, anche pericolose.", "Non e dalla parte di nessuno se non della propria sopravvivenza."),
]

for row in guilt_rows:
    cells = guilt_table.add_row().cells
    for i, value in enumerate(row):
        set_cell_text(cells[i], value)

style_table(guilt_table)

doc.add_page_break()

add_heading(doc, "Appendice rapida – Nomi per comparse", 1)
add_note(doc, "Usali quando i player parlano con qualcuno che non avevi preparato. Non serve introdurli tutti nella lista principale.")

add_npc_table(doc, [
    (
        "Serva di Varro",
        "Domestica nobiliare",
        "Donna ordinata, capelli raccolti, abito semplice ma pulito.",
        "Non parla mai male del padrone. Se spaventata, dice solo mezze frasi."
    ),
    (
        "Guardia portuale stanca",
        "Comparsa investigativa",
        "Uomo con armatura consumata, occhi rossi, odore di vino leggero.",
        "Ha visto qualcosa ma non vuole problemi. Parla solo se trattato con rispetto o pagato poco."
    ),
    (
        "Facchino dei magazzini",
        "Testimone minore",
        "Ragazzo robusto, mani rovinate, tunica sporca di polvere.",
        "Sa turni e movimenti, ma non nomi importanti."
    ),
    (
        "Mercante minore impaurito",
        "Vittima della pressione",
        "Uomo o donna ben vestito ma nervoso, con borsa stretta al petto.",
        "Vuole parlare, ma teme controlli, tasse e protezione forzata."
    ),
    (
        "Ragazzo dei bassifondi",
        "Messaggero occasionale",
        "Bambino magro, veloce, vestiti troppo grandi.",
        "Sa chi entra e chi esce, ma vende informazioni a pezzi."
    ),
])

doc.save(OUTPUT_FILE)
print(f"Documento creato: {OUTPUT_FILE}")