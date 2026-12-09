"""Treppenlauf 2027 – Tests zu Phase 3 „Daten einlesen und speichern“ (A-11 bis A-14).

Aufruf im Ordner 5_tests:   python pruefe_phase3.py
"""
import sqlite3
import sys
import tempfile
from datetime import datetime
from pathlib import Path

from pruefrahmen import Abweichung, DATEN, berichte, datenkopie, erwarte, gleich, modul, pruefung

FORMATE = "/datenmanagement/datenformate"
NUMMERN = set(range(1, 25))


def probedatei(name: str, inhalt: str) -> str:
    pfad = Path(tempfile.mkdtemp(prefix="treppenlauf_")) / name
    pfad.write_text(inhalt, encoding="utf-8")
    return str(pfad)


def paar(ergebnis, funktion: str):
    erwarte(isinstance(ergebnis, tuple) and len(ergebnis) == 2,
            f"{funktion} muss zwei Dinge zurückgeben: die Liste und die Zahl der abgelehnten Einträge (return liste, abgelehnt). "
            f"Erhalten: {ergebnis!r}. Steht im Rumpf noch pass?")
    return ergebnis


# ------------------------------------------------------------------ A-11
@pruefung("A-11", "Aus jeder gültigen Zeile wird ein Dictionary mit vier Schlüsseln; die Startnummer ist eine Zahl.",
          "einlesen.py, lies_teilnehmer; " + FORMATE + " (CSV)")
def test_a11_form():
    e = modul("einlesen")
    liste, abgelehnt = paar(e.lies_teilnehmer(probedatei("t.csv", "startnummer;vorname;klasse;betrieb\n3;Carla;ITM3;Probe GmbH\n")), "lies_teilnehmer")
    gleich(liste, [{"startnummer": 3, "vorname": "Carla", "klasse": "ITM3", "betrieb": "Probe GmbH"}],
           "Eine Zeile „3;Carla;ITM3;Probe GmbH“ ergibt nicht das verlangte Dictionary. "
           "Häufige Ursachen: Trennzeichen Komma statt Semikolon, Startnummer bleibt Text ('3' statt 3), andere Schlüsselnamen.")
    gleich(abgelehnt, 0, "Eine gültige Zeile wurde als abgelehnt gezählt.")


@pruefung("A-11", "Leerzeichen um die Werte werden entfernt.", "einlesen.py, lies_teilnehmer; strip()")
def test_a11_leerzeichen():
    e = modul("einlesen")
    liste, _ = paar(e.lies_teilnehmer(probedatei("t.csv", "startnummer;vorname;klasse;betrieb\n 7 ; Gregor ;ITM1 ; Probe GmbH\n")), "lies_teilnehmer")
    gleich(liste, [{"startnummer": 7, "vorname": "Gregor", "klasse": "ITM1", "betrieb": "Probe GmbH"}],
           "Die Zeile „ 7 ; Gregor ;ITM1 ; Probe GmbH“ enthält Leerzeichen um die Werte. Der Katalog sagt: entfernen.")


@pruefung("A-11", "Eine Zeile ohne Startnummer oder mit Text als Startnummer wird übersprungen und gezählt.",
          "einlesen.py, lies_teilnehmer; isdigit()")
def test_a11_ablehnen():
    e = modul("einlesen")
    liste, abgelehnt = paar(e.lies_teilnehmer(probedatei(
        "t.csv", "startnummer;vorname;klasse;betrieb\n;Lasse;ITM2;Probe GmbH\nzwölf;Mats;ITM3;Probe GmbH\n3;Carla;ITM3;Probe GmbH\n")), "lies_teilnehmer")
    gleich([eintrag["startnummer"] for eintrag in liste], [3],
           "Von drei Zeilen (ohne Startnummer, „zwölf“, 3) darf nur die Startnummer 3 in der Liste stehen.")
    gleich(abgelehnt, 2, "Zwei Zeilen sind ungültig. Sie müssen gezählt werden, nicht nur übersprungen.")


@pruefung("A-11", "Die echte Datei teilnehmer.csv ergibt 24 Angemeldete und 2 abgelehnte Zeilen.", "einlesen.py; 5_tests/KONTROLLWERTE.md")
def test_a11_datei():
    e = modul("einlesen")
    liste, abgelehnt = paar(e.lies_teilnehmer(str(DATEN / "teilnehmer.csv")), "lies_teilnehmer")
    gleich((len(liste), abgelehnt), (24, 2), "Die Zahlen für die echte Datei stimmen nicht (Angemeldete, abgelehnte Zeilen).")


# ------------------------------------------------------------------ A-12
SCANS = """[
 {"code": "TL-017-56", "station": "EG",  "zeit": "2027-03-12T10:00:00"},
 {"code": "TL-017-55", "station": "OG9", "zeit": "2027-03-12T10:01:00"},
 {"code": "TL-099-90", "station": "EG",  "zeit": "2027-03-12T10:02:00"},
 {"code": "TL-017-56", "station": "OG5", "zeit": "2027-03-12T10:03:00"},
 {"code": "TL-005-12", "station": "OG9", "zeit": "2027-03-12T10:04:00"}
]"""


@pruefung("A-12", "Aus einem gültigen Scan wird ein Dictionary; die Zeit ist ein Zeitpunkt, kein Text.",
          "einlesen.py, lies_scans; " + FORMATE + " (JSON), /datenmanagement/datentypen (Datum und Zeit)")
def test_a12_form():
    e = modul("einlesen")
    liste, _ = paar(e.lies_scans(probedatei("s.json", SCANS), NUMMERN), "lies_scans")
    erwarte(len(liste) > 0, "Die Liste der gültigen Scans ist leer.")
    gleich(liste[0], {"startnummer": 17, "station": "EG", "zeit": datetime(2027, 3, 12, 10, 0, 0)},
           "Der erste Scan (TL-017-56, EG, 10:00:00) ergibt nicht das verlangte Dictionary. "
           "Die Startnummer kommt aus dem Code (A-02), die Zeit wird mit datetime.fromisoformat ein Zeitpunkt.")


@pruefung("A-12", "Abgelehnt wird: falscher Prüfteil, nicht angemeldete Startnummer, unbekannte Station.", "einlesen.py, lies_scans")
def test_a12_ablehnen():
    e = modul("einlesen")
    liste, abgelehnt = paar(e.lies_scans(probedatei("s.json", SCANS), NUMMERN), "lies_scans")
    gueltig = [(scan["startnummer"], scan["station"]) for scan in liste]
    erwarte((17, "OG9") not in gueltig, "Der Scan mit dem Code TL-017-55 wurde angenommen. Sein Prüfteil ist falsch (richtig: 56).")
    erwarte(all(nummer != 99 for nummer, _ in gueltig), "Der Scan der Startnummer 99 wurde angenommen. Sie ist nicht angemeldet.")
    erwarte((17, "OG5") not in gueltig, "Der Scan an der Station OG5 wurde angenommen. Es gibt nur EG und OG9.")
    gleich(gueltig, [(17, "EG"), (5, "OG9")], "Von fünf Scans sind genau zwei gültig.")
    gleich(abgelehnt, 3, "Drei Scans sind ungültig. Jeder abgelehnte Scan wird gezählt, egal aus welchem Grund.")


@pruefung("A-12", "Die echte Datei scans.json ergibt 436 gültige und 4 abgelehnte Scans.", "einlesen.py; 5_tests/KONTROLLWERTE.md")
def test_a12_datei():
    e = modul("einlesen")
    liste, abgelehnt = paar(e.lies_scans(str(DATEN / "scans.json"), NUMMERN), "lies_scans")
    gleich((len(liste), abgelehnt), (436, 4), "Die Zahlen für die echte Datei stimmen nicht (gültige Scans, abgelehnte Scans).")


# ------------------------------------------------------------------ A-13
XML = """<?xml version="1.0" encoding="UTF-8"?>
<zusagen lauf="Probe">
  <zusage startnummer="3"><sponsor> Probe GmbH </sponsor>
    <betrag_je_10_punkte waehrung="EUR">4,50</betrag_je_10_punkte><hoechstbetrag waehrung="EUR">40,00</hoechstbetrag></zusage>
  <zusage startnummer="77"><sponsor>Fremd GmbH</sponsor>
    <betrag_je_10_punkte waehrung="EUR">3,00</betrag_je_10_punkte><hoechstbetrag waehrung="EUR">30,00</hoechstbetrag></zusage>
</zusagen>"""


@pruefung("A-13", "Ein Betrag mit Dezimalkomma wird eine Kommazahl.", "einlesen.py, euro; /datenmanagement/datentypen (Dezimalkomma)")
def test_a13_euro():
    e = modul("einlesen")
    gleich(e.euro("2,50"), 2.5, "euro(\"2,50\") liefert nicht die Zahl 2.5. Python rechnet mit Punkt, die Datei schreibt Komma.")
    gleich(e.euro(" 100,00 "), 100.0, "Leerzeichen um den Betrag müssen entfernt werden.")


@pruefung("A-13", "Aus einer Zusage wird ein Dictionary: Startnummer aus dem Attribut, Rest aus den Unterelementen.",
          "einlesen.py, lies_zusagen; " + FORMATE + " (XML)")
def test_a13_form():
    e = modul("einlesen")
    liste, abgelehnt = paar(e.lies_zusagen(probedatei("z.xml", XML), NUMMERN), "lies_zusagen")
    gleich(liste, [{"name": "Probe GmbH", "startnummer": 3, "betrag_je_10_punkte": 4.5, "hoechstbetrag": 40.0}],
           "Von zwei Zusagen ist eine gültig (Startnummer 3). Sie ergibt nicht das verlangte Dictionary. "
           "Prüft: Startnummer als Zahl aus dem Attribut, Beträge als Kommazahl, Name ohne Leerzeichen am Rand.")
    gleich(abgelehnt, 1, "Die Zusage für die Startnummer 77 gehört zu niemandem, der angemeldet ist. Sie wird abgelehnt und gezählt.")


@pruefung("A-13", "Die echte Datei sponsoren.xml ergibt 26 gültige Zusagen und 1 abgelehnte.", "einlesen.py; 5_tests/KONTROLLWERTE.md")
def test_a13_datei():
    e = modul("einlesen")
    liste, abgelehnt = paar(e.lies_zusagen(str(DATEN / "sponsoren.xml"), NUMMERN), "lies_zusagen")
    gleich((len(liste), abgelehnt), (26, 1), "Die Zahlen für die echte Datei stimmen nicht (gültige Zusagen, abgelehnte Zusagen).")


# ------------------------------------------------------------------ A-14
def leere_datenbank():
    d = modul("datenbank")
    verbindung = d.verbinde(str(datenkopie() / "treppenlauf.db"))
    d.leere_tabellen(verbindung)
    return d, verbindung


def zwei_laeufer():
    m = modul("modell")
    return [m.Laeufer(17, "Samir", "ITM2", "Probe GmbH"), m.Laeufer(5, "Emil", "ITM2", "Probe GmbH")]


def zeilen(verbindung, sql: str):
    return verbindung.execute(sql).fetchall()


@pruefung("A-14", "Läufer stehen nach dem Speichern in der Tabelle laeufer, mit ihrem Code.", "datenbank.py, speichere_laeufer; /sql (INSERT), 3_daten/schema.sql")
def test_a14_laeufer():
    d, verbindung = leere_datenbank()
    d.speichere_laeufer(verbindung, zwei_laeufer())
    gleich(zeilen(verbindung, "SELECT startnummer, vorname, klasse, betrieb, code FROM laeufer ORDER BY startnummer"),
           [(5, "Emil", "ITM2", "Probe GmbH", "TL-005-12"), (17, "Samir", "ITM2", "Probe GmbH", "TL-017-56")],
           "Nach speichere_laeufer mit zwei Läufern stehen nicht die zwei erwarteten Zeilen in der Tabelle. "
           "Die Spalte code bekommt den Wert von code().")


@pruefung("A-14", "Die Änderung ist festgeschrieben (commit).", "datenbank.py, speichere_laeufer; verbindung.commit()")
def test_a14_commit():
    d = modul("datenbank")
    pfad = str(datenkopie() / "treppenlauf.db")
    verbindung = d.verbinde(pfad)
    d.leere_tabellen(verbindung)
    d.speichere_laeufer(verbindung, zwei_laeufer())
    zweite = sqlite3.connect(pfad)
    gleich(zweite.execute("SELECT COUNT(*) FROM laeufer").fetchone()[0], 2,
           "Eine zweite Verbindung sieht die gespeicherten Läufer nicht. Ohne commit() bleiben die Zeilen nur vorläufig.")


@pruefung("A-14", "Werte gehen über Platzhalter in die Anweisung, nicht in den Text.", "datenbank.py, speichere_laeufer; /sql (Platzhalter ?)")
def test_a14_platzhalter():
    d, verbindung = leere_datenbank()
    m = modul("modell")
    try:
        d.speichere_laeufer(verbindung, [m.Laeufer(3, "D'Angelo", "ITM3", "Probe GmbH")])
    except sqlite3.Error as fehler:
        raise Abweichung(f"Der Vorname D'Angelo lässt die Anweisung scheitern ({fehler}). Das passiert, wenn Werte in den SQL-Text "
                         "eingesetzt werden: Das Hochkomma beendet dort den Text. Mit Platzhaltern (?) und einem Tupel der Werte passiert es nicht.")
    gleich(zeilen(verbindung, "SELECT vorname FROM laeufer"), [("D'Angelo",)], "Der Vorname D'Angelo steht nicht unverändert in der Tabelle.")


@pruefung("A-14", "Gültige Scans stehen in der Tabelle scan, die Zeit als Text nach ISO 8601.", "datenbank.py, speichere_scans; isoformat()")
def test_a14_scans():
    d, verbindung = leere_datenbank()
    d.speichere_laeufer(verbindung, zwei_laeufer())
    d.speichere_scans(verbindung, [{"startnummer": 17, "station": "EG", "zeit": datetime(2027, 3, 12, 10, 0, 5)},
                                   {"startnummer": 5, "station": "OG9", "zeit": datetime(2027, 3, 12, 10, 1, 0)}])
    gleich(zeilen(verbindung, "SELECT startnummer, station, zeit FROM scan ORDER BY zeit"),
           [(17, "EG", "2027-03-12T10:00:05"), (5, "OG9", "2027-03-12T10:01:00")],
           "Nach speichere_scans mit zwei Scans stehen nicht die zwei erwarteten Zeilen in der Tabelle. "
           "Die Zeit wird mit isoformat() zu Text (mit T zwischen Datum und Uhrzeit).")


@pruefung("A-14", "Gültige Zusagen stehen in der Tabelle sponsor.", "datenbank.py, speichere_zusagen")
def test_a14_zusagen():
    d, verbindung = leere_datenbank()
    d.speichere_laeufer(verbindung, zwei_laeufer())
    d.speichere_zusagen(verbindung, [{"name": "Probe GmbH", "startnummer": 17, "betrag_je_10_punkte": 4.5, "hoechstbetrag": 40.0}])
    gleich(zeilen(verbindung, "SELECT name, startnummer, betrag_je_10_punkte, hoechstbetrag FROM sponsor"),
           [("Probe GmbH", 17, 4.5, 40.0)], "Nach speichere_zusagen mit einer Zusage steht nicht die erwartete Zeile in der Tabelle.")


if __name__ == "__main__":
    sys.exit(1 if berichte("Phase 3: Daten einlesen und speichern") else 0)
