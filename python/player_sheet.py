from docx import Document

doc = Document()

doc.add_heading('Benvenuti a Roma', 0)

doc.add_paragraph(
"Siete arrivati a Roma.\n"
"Non per gloria. Non per dovere.\n"
"Solo per visitare un vecchio amico… e prendervi una pausa.\n\n"
"Ma Roma non è il tipo di città che resta tranquilla a lungo."
)


def add_block(title, content):
    doc.add_heading(title, 1)
    doc.add_paragraph(content)


# ---------------- LA CITTA ----------------
add_block(
"LA CITTÀ",
"""
Roma è grande, rumorosa e viva.

I quartieri cambiano rapidamente:
dalla ricchezza alla povertà nel giro di poche strade.

Il porto non dorme mai davvero.
I mercanti discutono, le guardie pattugliano,
e le voci corrono veloci.

Siete liberi di muovervi come preferite.

Alcuni luoghi sembrano sicuri.

Altri… meno.
"""
)


# ---------------- PERCHÉ SIETE QUI ----------------
add_block(
"PERCHÉ SIETE QUI",
"""
Siete partiti da Milano per visitare un vostro amico.

Gestisce una taverna, "Il Veliero", vicino al porto.

È un posto dove:
- i marinai fanno tappa
- i mercanti parlano d’affari
- e le storie circolano liberamente

Per ora, questo è il vostro punto di riferimento.
"""
)


# ---------------- LA TAVERNA ----------------
add_block(
"LA TAVERNA",
"""
La taverna è il vostro punto di ritrovo.

Qui potete:
- riposare
- parlare con la gente
- raccogliere informazioni
- trovare lavori

C’è una QUEST BOARD aggiornata regolarmente.
"""
)


# ---------------- BACHECA ----------------
add_block(
"QUEST BOARD",
"""
Ogni giorno possono comparire nuovi incarichi.

Alcuni sono semplici.
Alcuni meno.
Alcuni non sono esattamente ciò che sembrano.

Potete:
- accettarli
- ignorarli
- oppure seguirne le conseguenze

Non tutto passa necessariamente da una bacheca.
"""
)


# ---------------- TEMPO ----------------
add_block(
"IL TEMPO",
"""
Il tempo passa.

La città cambia anche senza di voi.

Le persone si muovono.
Le situazioni evolvono.
Le occasioni vanno e vengono.

Non potrete fare tutto.

Scegliete cosa seguire.
"""
)


# ---------------- VOCI ----------------
add_block(
"VOCI",
"""
Sentirete molte cose.

Alla taverna.
Per strada.
Da sconosciuti.

Alcune saranno vere.
Alcune no.
Alcune… a metà.

Sta a voi decidere cosa farne.
"""
)


# ---------------- AZIONI ----------------
add_block(
"AZIONI",
"""
Non siete obbligati a seguire incarichi precisi.

Potete:
- tornare in luoghi già visitati
- parlare con le persone
- seguire situazioni che vi incuriosiscono

Roma offre sempre qualcosa a chi sa dove guardare.
"""
)


# ---------------- SCELTE ----------------
add_block(
"SCELTE",
"""
Le vostre azioni hanno un peso.

Aiutare qualcuno può avere conseguenze.
Ignorare qualcosa può cambiarne l’esito.

Non esiste un unico percorso.

Solo quello che deciderete di seguire.
"""
)


# ---------------- TONO ----------------
add_block(
"COSA ASPETTARSI",
"""
Non è solo una serie di incarichi.

È un ambiente vivo.

Alcuni giorni saranno tranquilli.
Altri… meno.

Roma cambia.

E voi con lei.
"""
)


# ---------------- FINALE ----------------
add_block(
"NOTA FINALE",
"""
Alla fine, anche questo documento potrebbe non essere del tutto corretto.

E tutto il viaggio potrebbe essere soltanto una visita a un vecchio amico,
piena di risate e racconti.
"""
)


# SAVE
doc.save("Player_Handout_Italiano.docx")

print("Documento giocatori creato!")