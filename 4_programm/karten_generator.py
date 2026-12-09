"""Treppenlauf 2027 – Kartengenerator.   (fertig, nicht ändern)

Diese Datei liegt fertig im Startpaket. Sie wird NICHT geändert, sondern benutzt.
Sie braucht zwei Bibliotheken (siehe INSTALLATION.md):
    segno   erzeugt den QR-Code
    fpdf2   erzeugt die PDF-Datei

Schnittstelle:
    erzeuge_karten(karten, zieldatei, titel="Treppenlauf 2027", logo=None)

    karten     Liste von Dictionaries. Jedes Dictionary braucht GENAU diese Schlüssel:
                   "startnummer"  int   z. B. 17
                   "vorname"      str   z. B. "Samir"
                   "klasse"       str   z. B. "ITM2"
                   "code"         str   z. B. "TL-017-56"  (dieser Text steht im QR-Code)
    zieldatei  Pfad der PDF-Datei, die entsteht
    titel      Zeile über der Startnummer
    logo       Pfad zu einem Logo als PNG oder None

    Rückgabe:  Zahl der erzeugten Karten
    Fehler:    ValueError, wenn ein Schlüssel fehlt oder ein Wert den falschen Typ hat
"""
import io

import segno
from fpdf import FPDF

PFLICHT = {"startnummer": int, "vorname": str, "klasse": str, "code": str}
KARTEN_JE_SEITE = 4          # vier Karten im Format A6 auf einer Seite A4
BREITE, HOEHE = 105.0, 148.5


def erzeuge_karten(karten: list[dict], zieldatei: str, titel: str = "Treppenlauf 2027", logo: str | None = None) -> int:
    for nummer, karte in enumerate(karten):
        for schluessel, typ in PFLICHT.items():
            if schluessel not in karte:
                raise ValueError(f"Karte {nummer}: Schlüssel '{schluessel}' fehlt")
            if not isinstance(karte[schluessel], typ):
                raise ValueError(f"Karte {nummer}: '{schluessel}' muss {typ.__name__} sein")

    pdf = FPDF(orientation="portrait", unit="mm", format="A4")
    pdf.set_auto_page_break(False)
    for nummer, karte in enumerate(karten):
        platz = nummer % KARTEN_JE_SEITE
        if platz == 0:
            pdf.add_page()
        x = (platz % 2) * BREITE
        y = (platz // 2) * HOEHE
        pdf.set_draw_color(160, 160, 160)
        pdf.rect(x, y, BREITE, HOEHE)                              # Schnittlinie
        if logo is not None:
            pdf.image(logo, x=x + 8, y=y + 8, h=11)
        pdf.set_font("helvetica", "B", 15)
        pdf.set_xy(x, y + 22)
        pdf.cell(BREITE, 8, _latin(titel), align="C")
        pdf.set_font("helvetica", "B", 62)
        pdf.set_xy(x, y + 33)
        pdf.cell(BREITE, 26, str(karte["startnummer"]), align="C")
        qr = io.BytesIO()
        # micro=False: ein normaler QR-Code, den jede Kamera und jeder Handscanner liest
        segno.make(karte["code"], error="m", micro=False).save(qr, kind="png", scale=10, border=4)
        qr.seek(0)
        pdf.image(qr, x=x + (BREITE - 52) / 2, y=y + 62, w=52)
        pdf.set_font("helvetica", "B", 22)
        pdf.set_xy(x, y + 117)
        pdf.cell(BREITE, 10, _latin(karte["vorname"]), align="C")
        pdf.set_font("helvetica", "", 14)
        pdf.set_xy(x, y + 128)
        pdf.cell(BREITE, 7, _latin(karte["klasse"]), align="C")
        pdf.set_font("helvetica", "", 8)
        pdf.set_xy(x, y + 138)
        pdf.cell(BREITE, 5, karte["code"], align="C")
    pdf.output(zieldatei)
    return len(karten)


def erzeuge_stationskarten(zieldatei: str) -> None:
    """Erzeugt die zwei Stationskarten für scan_station.py (Station umschalten an einem Rechner)."""
    pdf = FPDF(orientation="portrait", unit="mm", format="A4")
    pdf.set_auto_page_break(False)
    pdf.add_page()
    for platz, station in enumerate(("EG", "OG9")):
        x = platz * BREITE
        pdf.set_draw_color(160, 160, 160)
        pdf.rect(x, 0, BREITE, HOEHE)
        pdf.set_font("helvetica", "B", 15)
        pdf.set_xy(x, 22)
        pdf.cell(BREITE, 8, "Station", align="C")
        pdf.set_font("helvetica", "B", 62)
        pdf.set_xy(x, 33)
        pdf.cell(BREITE, 26, station, align="C")
        qr = io.BytesIO()
        segno.make("STATION-" + station, error="m", micro=False).save(qr, kind="png", scale=10, border=4)
        qr.seek(0)
        pdf.image(qr, x=x + (BREITE - 52) / 2, y=62, w=52)
        pdf.set_font("helvetica", "", 8)
        pdf.set_xy(x, 138)
        pdf.cell(BREITE, 5, "STATION-" + station, align="C")
    pdf.output(zieldatei)


def _latin(text: str) -> str:
    """Die eingebaute Schrift kennt nur westeuropäische Zeichen; alles andere wird ersetzt."""
    return text.encode("latin-1", "replace").decode("latin-1")
