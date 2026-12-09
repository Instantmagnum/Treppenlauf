"""Treppenlauf 2027 – Tests zu Phase 5 „Oberfläche anbinden“ (A-21, A-22).

Aufruf im Ordner 5_tests:   python pruefe_phase5.py
Die Tests starten keinen Server und öffnen keinen Browser.
"""
import json
import sys

from pruefrahmen import berichte, datenkopie, erwarte, gleich, modul, pruefung

WO = "app.py; 6_werkzeug/ANLEITUNG_OBERFLAECHE.md"


def app_mit_kopie():
    """Lädt app.py und lässt es mit einer Kopie der Daten arbeiten."""
    app = modul("app")
    daten = datenkopie()
    app.DATEN, app.AUSGABE = daten, daten.parent / "ausgabe"
    return app, daten


def paar(app, wartet_auf: str = ""):
    """Holt das Paar aus neu_auswerten. wartet_auf: Dieser Test baut auf einem anderen auf und meldet dann nur das."""
    if wartet_auf:
        try:
            return paar(app)
        except Exception:
            raise NotImplementedError(f"noch nicht prüfbar, weil {wartet_auf} offen ist. Erledigt zuerst {wartet_auf}, dann läuft dieser Test.") from None
    rueckgabe = app.neu_auswerten()
    erwarte(isinstance(rueckgabe, tuple) and len(rueckgabe) == 2,
            f"neu_auswerten muss das Paar (Spendenlauf, Sponsoren) zurückgeben. Erhalten: {rueckgabe!r}. Sind Schritt 1 und 2 ausgefüllt?")
    return rueckgabe


@pruefung("A-21", "neu_auswerten liefert den ausgewerteten Spendenlauf und die Liste der Sponsoren.", WO + " (Schritt 1 und 2)")
def test_a21_paar():
    app, _ = app_mit_kopie()
    lauf, sponsoren = paar(app)
    m = modul("modell")
    erwarte(isinstance(lauf, m.Spendenlauf), "Der erste Wert des Paares ist kein Spendenlauf-Objekt. Reihenfolge: erst der Lauf, dann die Sponsoren.")
    erwarte(isinstance(sponsoren, list) and all(isinstance(s, m.Sponsor) for s in sponsoren), "Der zweite Wert des Paares ist keine Liste von Sponsor-Objekten.")
    gleich((len(lauf.get_laeufer()), lauf.punkte_gesamt(), len(sponsoren)), (24, 2050, 25),
           "Der Lauf ist nicht ausgewertet (Läufer, Punkte, Sponsoren). Die Oberfläche braucht die Objekte nach der Auswertung, nicht frisch gebildete.")


@pruefung("A-21", "Die Startprüfung der Oberfläche meldet keine fehlende Methode.", WO + "; oberflaeche.py nennt die verlangten Methoden")
def test_a21_anbindung():
    app, _ = app_mit_kopie()
    lauf, sponsoren = paar(app, "der erste Test zu A-21 (Schritt 1 und 2)")
    meldungen = modul("oberflaeche").Oberflaeche(lauf, sponsoren, neu_laden=app.neu_auswerten).pruefe_anbindung()
    erwarte(not meldungen, "Die Oberfläche vermisst etwas an euren Klassen: " + " | ".join(meldungen))


@pruefung("A-21", "Die Übersichtsseite zeigt die Summen des Laufs.", WO + " (Schritt 3)")
def test_a21_seite():
    app, _ = app_mit_kopie()
    lauf, sponsoren = paar(app, "der erste Test zu A-21 (Schritt 1 und 2)")
    seite = modul("oberflaeche").Oberflaeche(lauf, sponsoren).seite("/")
    erwarte("2050" in seite and "721,00" in seite, "Auf der Übersichtsseite fehlen die Summen 2050 Punkte und 721,00 €.")
    quelle = open(app.__file__, encoding="utf-8").read()
    erwarte("Oberflaeche(" in quelle and ".starte(" in quelle,
            "In app.py wird die Oberfläche noch nicht gebildet und gestartet (Schritt 3): Oberflaeche(lauf, sponsoren, neu_laden=neu_auswerten), dann starte().")


@pruefung("A-22", "Ein neuer Scan in scans.json ist nach „Neu auswerten“ in der Auswertung.", "app.py, Schritt 3: Die Oberfläche bekommt neu_laden=neu_auswerten. Anleitung: 6_werkzeug/ANLEITUNG_OBERFLAECHE.md")
def test_a22():
    app, daten = app_mit_kopie()
    lauf, _ = paar(app, "A-21")
    gleich(lauf.finde(23).punkte(), 0, "Die Startnummer 23 hat in den gelieferten Daten keinen Scan und 0 Punkte.")
    scans = json.loads((daten / "scans.json").read_text(encoding="utf-8"))
    scans += [{"code": "TL-023-78", "station": "EG", "zeit": "2027-03-12T11:30:00"},
              {"code": "TL-023-78", "station": "OG9", "zeit": "2027-03-12T11:31:00"}]
    (daten / "scans.json").write_text(json.dumps(scans), encoding="utf-8")
    lauf, sponsoren = paar(app)
    gleich(lauf.finde(23).punkte(), 5, "Nach zwei neuen Scans für die Startnummer 23 (EG, eine Minute später OG9) und erneutem Auswerten "
                                       "hat sie nicht 5 Punkte. neu_auswerten muss die Dateien wirklich neu einlesen, nicht alte Objekte zurückgeben.")
    quelle = open(app.__file__, encoding="utf-8").read()
    erwarte("neu_laden" in quelle, "Die Oberfläche bekommt neu_auswerten noch nicht mit (neu_laden=neu_auswerten). Ohne das hat der Knopf nichts zu tun.")


if __name__ == "__main__":
    sys.exit(1 if berichte("Phase 5: Oberfläche anbinden") else 0)
