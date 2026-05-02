from docx import Document

doc = Document()

doc.add_heading('LISTA NPC – RETE MERCANTILE E CONTRABBANDO', 0)

doc.add_paragraph(
    "Uso:\n"
    "- Supporto rapido al tavolo\n"
    "- Nomi distinti per fazione\n"
    "- Evitare confusione tra gruppi\n"
)

# MERCANTI FEDELI
doc.add_heading('Mercanti fedeli a Varro', 1)
doc.add_paragraph(
    "- Lucius Marcellus\n"
    "- Gaius Verro\n"
    "- Titus Falco\n"
    "- Aulus Seneca\n"
    "- Decimus Varian\n"
    "- Publius Nerva\n"
    "- Marcus Livius\n"
    "- Quintus Salvius\n"
)

doc.add_paragraph(
    "Note:\n"
    "Comportamento stabile, parlano poco, non discutono prezzi."
)

# MERCANTI NON FEDELI
doc.add_heading('Mercanti NON fedeli a Varro', 1)
doc.add_paragraph(
    "- Flavius Corvin\n"
    "- Sergius Dato\n"
    "- Vibius Ennio\n"
    "- Maro Silanus\n"
    "- Gnaeus Petron\n"
    "- Lartius Vero\n"
    "- Octavius Brenno\n"
    "- Caius Rutilo\n"
)

doc.add_paragraph(
    "Note:\n"
    "Instabili, sotto pressione, più inclini a parlare."
)

# CONTRABBANDIERI RIBELLIONE
doc.add_heading('Contrabbandieri della Ribellione', 1)
doc.add_paragraph(
    "- Brutus Cella\n"
    "- Naro \"il Magro\"\n"
    "- Silas Ferox\n"
    "- Dente\n"
    "- Corvo Nero\n"
    "- Lico\n"
    "- Tiber \"Mani Rotte\"\n"
    "- Varo Scuro\n"
)

doc.add_paragraph(
    "Note:\n"
    "Diretti, disorganizzati, motivati più da ideologia che profitto."
)

# CONTRABBANDIERI MERCATO NERO
doc.add_heading('Contrabbandieri del Mercato Nero', 1)
doc.add_paragraph(
    "- Cassus Virex\n"
    "- Elio Var\n"
    "- Septim Raal\n"
    "- Nemeo\n"
    "- Falx\n"
    "- Dario Sen\n"
    "- Kervo\n"
    "- Malix\n"
)

doc.add_paragraph(
    "Note:\n"
    "Professionali, freddi, parlano poco, altamente efficienti."
)

# CAPO MERCATO NERO
doc.add_heading('Capo del Mercato Nero', 1)
doc.add_paragraph(
    "Aurelio Keth\n\n"
    
    "Alternative:\n"
    "- Severus Keth\n"
    "- Valen Keth\n"
)

doc.add_paragraph(
    "Carattere:\n"
    "- Calmo\n"
    "- Controllato\n"
    "- Mai impulsivo\n\n"
    
    "Dialogo esempio:\n"
    "\"Qui non vendiamo merci. Vendiamo possibilità.\""
)

# NOTE FINALI
doc.add_heading('Note per il DM', 1)
doc.add_paragraph(
    "- Non introdurre tutti i nomi subito\n"
    "- Riutilizza gli stessi NPC per creare familiarità\n"
    "- Fai emergere le fazioni gradualmente\n"
)

doc.save('Lista_NPC_Campagna.docx')

print("Documento creato: Lista_NPC_Campagna.docx")