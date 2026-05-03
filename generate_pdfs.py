#!/usr/bin/env python3
"""Generate fillable PDFs for Italian Consulate London birth registration forms."""

from fpdf import FPDF
from fpdf.enums import XPos, YPos
import os

os.makedirs("pdfs", exist_ok=True)


# ── Helpers ──────────────────────────────────────────────────────────────────

def text_field(pdf, label, x, y, w=80, h=8, label_w=None):
    pdf.set_xy(x, y)
    pdf.set_font("Helvetica", size=8)
    if label_w:
        pdf.cell(label_w, 5, label, border=0)
        field_x = x + label_w
        field_w = w - label_w
    else:
        pdf.multi_cell(w, 5, label, border=0)
        field_x = x
        field_w = w
        y = pdf.get_y()
    pdf.rect(field_x, y + 1, field_w, h - 2)


def two_fields(pdf, left_label, right_label, x=10, y=None, total_w=190, gap=2):
    if y is None:
        y = pdf.get_y()
    half = (total_w - gap) // 2
    text_field(pdf, left_label, x, y, w=half, h=8)
    text_field(pdf, right_label, x + half + gap, y, w=half, h=8)
    pdf.ln(10)


def checkbox_row(pdf, x, y, label, label_w=60):
    pdf.rect(x, y, 4, 4)
    pdf.set_xy(x + 6, y - 0.5)
    pdf.set_font("Helvetica", size=8)
    pdf.cell(label_w, 5, label)


def section_header(pdf, text):
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_fill_color(220, 230, 242)
    pdf.cell(0, 7, "  " + text, border=0, fill=True,
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(3)


def divider(pdf):
    pdf.set_draw_color(180, 180, 180)
    x = pdf.l_margin
    y = pdf.get_y()
    pdf.line(x, y, x + 190, y)
    pdf.ln(4)


def full_field(pdf, label, y=None, h=8):
    if y is None:
        y = pdf.get_y()
    text_field(pdf, label, 10, y, w=190, h=h)
    pdf.ln(10)


# ── PDF 1: MODUL-2 Caso 2 ─────────────────────────────────────────────────────

def make_modul2():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_margins(10, 10, 10)
    pdf.set_auto_page_break(auto=True, margin=15)

    # ── Header
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "CONSOLATO GENERALE D'ITALIA A LONDRA",
             align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 6, "RICHIESTA DI TRASCRIZIONE DI CERTIFICATO DI NASCITA",
             align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "I", 8)
    pdf.multi_cell(0, 4,
        "Caso 2 - Genitore cittadino italiano residente in Italia per almeno 2 anni "
        "continuativi prima della nascita del figlio/a",
        align="C")
    pdf.set_font("Helvetica", "I", 7)
    pdf.set_xy(10, pdf.get_y() + 1)
    pdf.cell(0, 4, "Spazio riservato al protocollo: ________________________",
             align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(3)
    divider(pdf)

    # ── Parent A
    section_header(pdf, "(A)  GENITORE CITTADINO ITALIANO / Italian Parent")
    y = pdf.get_y()
    checkbox_row(pdf, 10, y, "Padre / Father")
    checkbox_row(pdf, 55, y, "Madre / Mother")
    pdf.ln(8)
    two_fields(pdf, "Cognome / Surname", "Nome / Name")
    two_fields(pdf, "Nato/a a / Born in", "Stato / Country")
    full_field(pdf, "Data di nascita / Date of birth (dd/mm/yyyy)", h=8)
    full_field(pdf, "Residente a / Residing at (appartamento, n. civico, via, città, CAP, stato)", h=8)
    two_fields(pdf, "Telefono / Phone", "Email")
    pdf.ln(2)
    divider(pdf)

    # ── Parent B
    section_header(pdf, "(B)  ALTRO GENITORE / Other Parent")
    y = pdf.get_y()
    checkbox_row(pdf, 10, y, "Padre / Father")
    checkbox_row(pdf, 55, y, "Madre / Mother")
    pdf.ln(8)
    two_fields(pdf, "Cognome / Surname", "Nome / Name")
    two_fields(pdf, "Nato/a a / Born in", "Stato / Country")
    full_field(pdf, "Data di nascita / Date of birth (dd/mm/yyyy)", h=8)
    full_field(pdf, "Residente a / Residing at (appartamento, n. civico, via, città, CAP, stato)", h=8)
    two_fields(pdf, "Telefono / Phone", "Email")
    pdf.ln(2)
    divider(pdf)

    # ── Marriage
    section_header(pdf, "STATO CIVILE DEI GENITORI / Marital Status")
    pdf.set_font("Helvetica", size=8)
    pdf.multi_cell(0, 5,
        "I genitori erano CONIUGATI alla data di nascita del minore? / "
        "Were parents MARRIED at the time of the minor's birth?")
    y = pdf.get_y() + 1
    checkbox_row(pdf, 10, y, "Sì / Yes")
    checkbox_row(pdf, 40, y, "No")
    pdf.ln(8)
    full_field(pdf, "Se Sì - luogo e data del matrimonio / If Yes - place and date of marriage")
    pdf.set_font("Helvetica", size=8)
    pdf.cell(0, 5,
        "Eventuale precedente matrimonio con altra persona / Previous marriage to a third party (if applicable):",
        new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    full_field(pdf, "Luogo e data / Place and date")
    full_field(pdf, "Divorzio/vedovanza - luogo e data / Divorce/Widowhood - place and date")
    divider(pdf)

    # ── Child
    section_header(pdf, "MINORE / Child")
    two_fields(pdf, "Cognome / Surname", "Nome / Name")
    two_fields(pdf, "Nato/a a / Born in", "Stato / Country")
    full_field(pdf, "Data di nascita / Date of birth (dd/mm/yyyy)")
    full_field(pdf, "Altra cittadinanza / Other citizenship(s)")
    full_field(pdf, "Residente a / Residing at (appartamento, n. civico, via, città, CAP, stato)")
    divider(pdf)

    # ── AIRE Municipality
    section_header(pdf, "COMUNE DI ISCRIZIONE AIRE / AIRE Municipality")
    full_field(pdf, "Comune italiano (obbligatorio) / Italian Municipality (mandatory)")
    divider(pdf)

    # ── Declaration
    section_header(pdf, "DICHIARAZIONE / Declaration")
    pdf.set_font("Helvetica", size=8)
    items = [
        "Certificato integrale di nascita in originale debitamente legalizzato e tradotto in italiano",
        "Modulo di dichiarazione sostitutiva ex DPR 445/2000 debitamente compilato e firmato",
        "Fotocopie dei documenti d'identità di entrambi i genitori (e del minore se in possesso di altra cittadinanza)",
        "Fotocopia di precedenti documenti d'identità del genitore italiano emessi durante il periodo di residenza in Italia (se disponibili)",
    ]
    for item in items:
        y = pdf.get_y()
        pdf.rect(10, y + 1, 4, 4)
        pdf.set_xy(16, y)
        pdf.multi_cell(184, 5, item)
        pdf.ln(1)

    pdf.ln(3)
    pdf.multi_cell(0, 5,
        "Confermano che l'indirizzo di residenza dichiarato CORRISPONDE all'ultimo indirizzo comunicato al "
        "Consolato e presente nel profilo Fast It.")
    pdf.ln(3)
    pdf.multi_cell(0, 4,
        "I sottoscritti dichiarano di aver preso visione dell'informativa sulla protezione dei dati personali "
        "riguardante i servizi consolari, ai sensi del Regolamento Generale sulla Protezione dei Dati (UE) 2016/679.")
    pdf.ln(5)
    two_fields(pdf, "Data / Date (dd/mm/yyyy)", "Luogo / Place")
    y = pdf.get_y()
    text_field(pdf, "Firma Padre / Father's Signature", 10, y, w=93, h=12)
    text_field(pdf, "Firma Madre / Mother's Signature", 107, y, w=93, h=12)

    pdf.output("pdfs/modul2-caso2.pdf")
    print("✓ pdfs/modul2-caso2.pdf generated")


# ── PDF 2: Dichiarazione Sostitutiva DPR 445/2000 ────────────────────────────

def make_dpr445():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_margins(10, 10, 10)
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "DICHIARAZIONE SOSTITUTIVA DI CERTIFICAZIONE",
             align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", size=9)
    pdf.cell(0, 5, "(Art. 46 del D.P.R. 28 dicembre 2000, n. 445)",
             align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)
    divider(pdf)

    # ── Declarant
    section_header(pdf, "DATI DEL DICHIARANTE / Declarant Details")
    full_field(pdf, "Il/La sottoscritto/a / The undersigned")
    two_fields(pdf, "Nato/a a / Born in", "Il / On (dd/mm/yyyy)")
    full_field(pdf, "Residente a / Residing at")
    full_field(pdf, "Indirizzo (appartamento, n. civico, via, città, CAP) / Address")

    pdf.set_font("Helvetica", size=8)
    pdf.cell(0, 5, "Documento di identità allegato / Attached identity document:",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    y = pdf.get_y()
    text_field(pdf, "Tipo / Type", 10, y, w=60, h=8)
    text_field(pdf, "N.", 73, y, w=58, h=8)
    text_field(pdf, "Rilasciato da / Issued by", 133, y, w=67, h=8)
    pdf.ln(10)
    full_field(pdf, "Il / On (dd/mm/yyyy)")
    divider(pdf)

    # ── Declarations
    section_header(pdf, "DICHIARA SOTTO LA PROPRIA RESPONSABILITÀ / Declares under own responsibility")
    pdf.set_font("Helvetica", size=8)
    pdf.multi_cell(0, 5,
        "Consapevole delle responsabilità penali cui può andare incontro in caso di dichiarazioni mendaci, "
        "così come previsto dall'art. 76 del D.P.R. 28 dicembre 2000, n. 445:")
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 8)
    pdf.cell(0, 5, "a)  di essere cittadino/a italiano/a",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 8)
    pdf.cell(0, 5, "b)  che tale cittadinanza è stata acquisita:",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    two_fields(pdf, "In data / On date (dd/mm/yyyy)", "Per / By (nascita, matrimonio, residenza...)")

    pdf.set_font("Helvetica", "B", 8)
    pdf.cell(0, 5, "c)  di essere residente in (indirizzo completo / full address):",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    full_field(pdf, "")
    full_field(pdf, "Dal / From (dd/mm/yyyy)")

    pdf.set_font("Helvetica", "B", 8)
    pdf.multi_cell(0, 5,
        "d)  di aver risieduto precedentemente in Italia ai seguenti indirizzi "
        "(lasciare in bianco se non si è mai risieduto in Italia) / "
        "Previously resided in Italy (leave blank if never resided in Italy):")
    pdf.ln(3)

    for i in range(1, 4):
        pdf.set_font("Helvetica", "B", 8)
        pdf.cell(0, 5, f"{i})", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        two_fields(pdf, "Dal / From (dd/mm/yyyy)", "Al / To (dd/mm/yyyy)")
        full_field(pdf, "Indirizzo / Address (via, n. civico, città, provincia, CAP)")

    divider(pdf)

    two_fields(pdf, "Luogo / Place", "Data / Date (dd/mm/yyyy)")
    y = pdf.get_y()
    text_field(pdf, "Firma / Signature", 10, y, w=130, h=14)
    pdf.ln(18)

    pdf.set_font("Helvetica", "I", 7)
    pdf.multi_cell(0, 4,
        "Ai sensi del D.Lgs. 196/2003 e del Regolamento UE 2016/679, i dati personali forniti saranno "
        "trattati esclusivamente per le finalità istituzionali del Consolato Generale d'Italia a Londra.")

    pdf.output("pdfs/dichiarazione-dpr445.pdf")
    print("✓ pdfs/dichiarazione-dpr445.pdf generated")


if __name__ == "__main__":
    make_modul2()
    make_dpr445()
    print("\nAll PDFs generated successfully.")
