"""Treppenlauf 2027 – Tests zu Phase 4 „Auswerten und vorführen“ (A-15 bis A-20).

Aufruf im Ordner 5_tests:   python pruefe_phase4.py
"""
import json
import sys
import tempfile
import types
from pathlib import Path

from pruefrahmen import Abweichung, berichte, datenkopie, erwarte, gleich, modul, pruefung

SQL = "datenbank.py; /sql"


def gefuellt():
    """Datenbank mit drei Läufern, drei Scans und drei Zusagen, direkt mit SQL gefüllt."""
    d = modul("datenbank")
    verbindung = d.verbinde(str(datenkopie() / "treppenlauf.db"))
    d.leere_tabellen(verbindung)
    verbindung.executemany("INSERT INTO laeufer VALUES (?, ?, ?, ?, ?)", [
        (17, "Samir", "ITM2", "Probe GmbH", "TL-017-56"), (5, "Emil", "ITM2", "Probe GmbH", "TL-005-12"),
        (13, "Malik", "ITM1", "Probe GmbH", "TL-013-08")])
    verbindung.executemany("INSERT INTO scan (startnummer, station, zeit) VALUES (?, ?, ?)", [
        (17, "EG", "2027-03-12T10:00:00"), (17, "OG9", "2027-03-12T10:01:30"), (5, "EG", "2027-03-12T10:00:10")])
    verbindung.executemany("INSERT INTO sponsor (name, startnummer, betrag_je_10_punkte, hoechstbetrag) VALUES (?, ?, ?, ?)", [
        ("Probe GmbH", 17, 4.5, 40.0), ("Probe GmbH", 5, 3.0, 30.0), ("Zweite GmbH", 17, 5.0, 50.0)])
    verbindung.commit()
    return d, verbindung


# ------------------------------------------------------------------ A-15
@pruefung("A-15", "Aus jeder Zeile der Tabelle laeufer wird ein Laeufer-Objekt.", SQL + " (SELECT); lade_laeufer")
def test_a15_laeufer():
    d, verbindung = gefuellt()
    m = modul("modell")
    liste = d.lade_laeufer(verbindung)
    erwarte(isinstance(liste, list) and len(liste) == 3, f"lade_laeufer muss eine Liste mit drei Objekten liefern. Erhalten: {liste!r}.")
    erwarte(all(isinstance(person, m.Laeufer) for person in liste),
            "In der Liste stehen keine Laeufer-Objekte, sondern die rohen Zeilen. Der Katalog sagt: Aus den Zeilen werden Objekte gebildet.")
    gleich([(p.get_startnummer(), p.get_vorname(), p.get_klasse(), p.get_betrieb()) for p in liste],
           [(5, "Emil", "ITM2", "Probe GmbH"), (13, "Malik", "ITM1", "Probe GmbH"), (17, "Samir", "ITM2", "Probe GmbH")],
           "Die Objekte tragen nicht die Werte der Zeilen, oder sie sind nicht nach der Startnummer geordnet.")


@pruefung("A-15", "Scans eines Läufers und alle Zusagen lassen sich lesen.", SQL + " (SELECT mit WHERE); lade_scans, lade_zusagen")
def test_a15_lesen():
    d, verbindung = gefuellt()
    gleich(sorted(d.lade_scans(verbindung, 17) or []), [("EG", "2027-03-12T10:00:00"), ("OG9", "2027-03-12T10:01:30")],
           "lade_scans(verbindung, 17) muss genau die zwei Scans der Startnummer 17 liefern, als Paare (station, zeit). "
           "Kommen drei Paare zurück, fehlt die Bedingung WHERE.")
    gleich(d.lade_zusagen(verbindung), [("Probe GmbH", 17, 4.5, 40.0), ("Probe GmbH", 5, 3.0, 30.0), ("Zweite GmbH", 17, 5.0, 50.0)],
           "lade_zusagen muss alle drei Zusagen liefern, in der Reihenfolge der Tabelle (ORDER BY sponsor_id).")


@pruefung("A-15", "Das Ergebnis eines Läufers steht als Zeile in der Tabelle ergebnis.", SQL + " (INSERT); speichere_ergebnis")
def test_a15_ergebnis():
    d, verbindung = gefuellt()
    person = modul("modell").Laeufer(17, "Samir", "ITM2", "Probe GmbH")
    person.buche_aufstieg(); person.buche_aufstieg(); person.buche_abstieg(); person.buche_verworfen()
    d.speichere_ergebnis(verbindung, person, 4.5)
    gleich(verbindung.execute("SELECT startnummer, aufstiege, abstiege, verworfen, punkte, spende FROM ergebnis").fetchall(),
           [(17, 2, 1, 1, 15, 4.5)], "Für einen Läufer mit 2 Aufstiegen, 1 Abstieg, 1 verworfenen Strecke und 4,50 € Spende steht nicht die erwartete Zeile in ergebnis.")


# ------------------------------------------------------------------ A-16
@pruefung("A-16", "Die Rangliste ordnet nach Punkten, bei Gleichstand nach der kleineren Startnummer.", SQL + " (zwei Tabellen, ORDER BY); rangliste")
def test_a16_rangliste():
    d, verbindung = gefuellt()
    verbindung.executemany("INSERT INTO ergebnis VALUES (?, ?, ?, ?, ?, ?)", [(17, 2, 2, 0, 20, 9.0), (5, 1, 1, 0, 10, 3.0), (13, 2, 2, 1, 20, 0.0)])
    verbindung.commit()
    liste = d.rangliste(verbindung)
    erwarte(liste is not None, "rangliste liefert nichts zurück (None). Steht im Rumpf noch pass?")
    gleich([zeile[0] for zeile in liste], [13, 17, 5],
           "Drei Läufer mit 20, 10 und 20 Punkten: Vorn stehen die beiden mit 20 Punkten, davon zuerst die kleinere Startnummer 13. "
           "Erwartet ist die Reihenfolge der Startnummern.")
    gleich(liste[0], (13, "Malik", "ITM1", 20, 0.0), "Eine Zeile der Rangliste besteht aus (startnummer, vorname, klasse, punkte, spende). "
                                                     "Vorname und Klasse kommen aus laeufer, Punkte und Spende aus ergebnis.")


@pruefung("A-16", "Der Spendenlauf kennt die Summe aller Punkte.", "modell.py, Spendenlauf.punkte_gesamt")
def test_a16_summe():
    m = modul("modell")
    lauf = m.Spendenlauf("Probe")
    gleich(lauf.punkte_gesamt(), 0, "Ein Lauf ohne Läufer hat 0 Punkte.")
    for nummer, strecken in ((1, 3), (2, 0), (3, 4)):
        person = m.Laeufer(nummer, "X", "ITM1", "Probe GmbH")
        for _ in range(strecken):
            person.buche_aufstieg()
        lauf.registriere(person)
    gleich(lauf.punkte_gesamt(), 35, "Drei Läufer mit 3, 0 und 4 Strecken haben zusammen 35 Punkte.")


# ------------------------------------------------------------------ A-17, A-18
@pruefung("A-17", "Die Klasse genau eines Läufers wird geändert.", SQL + " (UPDATE mit WHERE); aendere_klasse")
def test_a17():
    d, verbindung = gefuellt()
    gleich(d.aendere_klasse(verbindung, 17, "ITM1"), 1, "aendere_klasse muss die Zahl der geänderten Zeilen zurückgeben (cursor.rowcount), hier 1.")
    gleich(verbindung.execute("SELECT startnummer, klasse FROM laeufer ORDER BY startnummer").fetchall(), [(5, "ITM2"), (13, "ITM1"), (17, "ITM1")],
           "Nach der Korrektur für die Startnummer 17 stimmen die Klassen nicht. Steht bei allen ITM1, fehlt die Bedingung WHERE.")
    gleich(d.aendere_klasse(verbindung, 99, "ITM1"), 0, "Für eine Startnummer, die es nicht gibt, wird keine Zeile geändert: Rückgabe 0.")


@pruefung("A-18", "Genau eine Zusage wird gelöscht: die eines Sponsors für einen Läufer.", SQL + " (DELETE mit WHERE und AND); loesche_zusage")
def test_a18():
    d, verbindung = gefuellt()
    gleich(d.loesche_zusage(verbindung, 17, "Probe GmbH"), 1, "loesche_zusage muss die Zahl der gelöschten Zeilen zurückgeben, hier 1.")
    gleich(verbindung.execute("SELECT name, startnummer FROM sponsor ORDER BY sponsor_id").fetchall(), [("Probe GmbH", 5), ("Zweite GmbH", 17)],
           "Gelöscht werden soll nur die Zusage der Probe GmbH für die Startnummer 17. Die Zusage derselben Firma für die Nr. 5 "
           "und die Zusage der Zweiten GmbH für die Nr. 17 bleiben. Die Bedingung braucht beide Teile, verbunden mit AND.")


# ------------------------------------------------------------------ A-19 und der ganze Ablauf
def ganzer_lauf():
    daten = datenkopie()
    ausgabe = daten.parent / "ausgabe"
    rueckgabe = modul("main").fuehre_aus(daten, ausgabe)
    erwarte(isinstance(rueckgabe, tuple) and len(rueckgabe) == 3,
            "fuehre_aus muss drei Dinge zurückgeben: Spendenlauf, Sponsoren, Ergebnis. Sind alle acht Schritte in main.py ausgefüllt?")
    return rueckgabe, ausgabe


@pruefung("A-19", "Der ganze Ablauf liefert die Kontrollwerte: 24 Angemeldete, 2050 Punkte, 721,00 € Spenden.", "main.py, Schritte 1 bis 7; 5_tests/KONTROLLWERTE.md")
def test_a19_kontrollwerte():
    (lauf, sponsoren, ergebnis), _ = ganzer_lauf()
    gleich(ergebnis.get("angemeldet"), 24, "Die Zahl der Angemeldeten stimmt nicht. Prüft Phase 3 (A-11).")
    gleich(ergebnis.get("abgelehnt"), {"zeilen": 2, "scans": 4, "zusagen": 1}, "Die Zahlen der abgelehnten Datensätze stimmen nicht. Prüft Phase 3 (A-11 bis A-13).")
    gleich(ergebnis.get("punkte_gesamt"), 2050, "Die Summe der Punkte stimmt nicht. Sind es mehr, werden ungültige Strecken gezählt (A-07, A-08). "
                                                 "Sind es 0, fehlt Schritt 5: der Prüfalgorithmus je Läufer.")
    gleich(ergebnis.get("spende_gesamt"), 721.0, "Die Summe der Spenden stimmt nicht. Ist es deutlich mehr, fehlt der Höchstbetrag (A-10). "
                                                  "Sonst prüft die Spende je Sponsor: volle 10 Punkte mal Betrag.")


@pruefung("A-18", "Im ganzen Ablauf werden beide Korrekturen ausgeführt: eine Klasse geändert, eine Zusage gelöscht.", "main.py, Schritt 3; datenbank.py, aendere_klasse und loesche_zusage")
def test_a18_ablauf():
    (lauf, sponsoren, ergebnis), _ = ganzer_lauf()
    gleich(ergebnis.get("korrekturen"), {"klasse_geaendert": 1, "zusage_geloescht": 1},
           "Im Ergebnis stehen unter „korrekturen“ nicht die Rückgaben der zwei Korrekturen. Jede ändert oder löscht genau eine Zeile. "
           "Steht dort 0, hat die Anweisung keine Zeile getroffen: Prüft die Werte in der Bedingung (Startnummer 12, Startnummer 14 und der Name des Betriebs).")
    gleich(len(sponsoren), 25, "Nach der Löschung der zurückgezogenen Zusage bleiben 25 Zusagen. Sind es 26, wurde nicht gelöscht, "
                               "oder die Zusagen wurden vor der Korrektur aus der Datenbank geladen. Die Reihenfolge der Schritte in main.py zählt.")


@pruefung("A-19", "Die Rangliste im Ergebnis hat 24 Zeilen mit sechs Angaben, Platz 1 ist die Startnummer 13.", "main.py, Schritt 7 und 8")
def test_a19_rangliste():
    (_, _, ergebnis), _ = ganzer_lauf()
    rangliste = ergebnis.get("rangliste") or []
    gleich(len(rangliste), 24, "Die Rangliste im Ergebnis muss für jeden der 24 Läufer eine Zeile haben, auch für Läufer mit 0 Punkten.")
    gleich(rangliste[0], {"platz": 1, "startnummer": 13, "vorname": "Malik", "klasse": "ITM1", "punkte": 200, "spende": 30.0},
           "Die erste Zeile der Rangliste stimmt nicht. Jede Zeile hat die Schlüssel platz, startnummer, vorname, klasse, punkte, spende.")
    gleich([(z["platz"], z["startnummer"]) for z in rangliste[6:8]], [(7, 11), (8, 20)],
           "Die Startnummern 11 und 20 haben beide 110 Punkte. Die kleinere Startnummer steht vorn (A-16).")
    gleich(next(z["klasse"] for z in rangliste if z["startnummer"] == 12), "ITM1", "Die Startnummer 12 steht nicht in der ITM1. Die Korrektur aus A-17 fehlt in Schritt 3.")


@pruefung("A-19", "ergebnis.json wird geschrieben und enthält dasselbe wie das Ergebnis im Programm.", "main.py, Schritt 8; /datenmanagement/datenformate (JSON schreiben)")
def test_a19_datei():
    (_, _, ergebnis), ausgabe = ganzer_lauf()
    datei = ausgabe / "ergebnis.json"
    erwarte(datei.exists(), "Im Ausgabeordner liegt keine Datei ergebnis.json.")
    text = datei.read_text(encoding="utf-8")
    gleich(json.loads(text), ergebnis, "Der Inhalt von ergebnis.json weicht vom Ergebnis im Programm ab.")
    gleich(sorted(ergebnis), ["abgelehnt", "angemeldet", "korrekturen", "lauf", "punkte_gesamt", "rangliste", "spende_gesamt"],
           "Das Ergebnis hat nicht genau die sieben verlangten Schlüssel (siehe Beschreibung von fuehre_aus).")


@pruefung("A-19", "Ein zweiter Programmlauf liefert dasselbe Ergebnis (R-04).", "main.py, Schritt 2: leere_tabellen vor dem Speichern")
def test_r04_wiederholbar():
    daten = datenkopie()
    m = modul("main")
    erstes = m.fuehre_aus(daten, daten.parent / "ausgabe")
    erwarte(isinstance(erstes, tuple) and len(erstes) == 3, "fuehre_aus muss drei Dinge zurückgeben. Sind alle acht Schritte ausgefüllt?")
    try:
        zweites = m.fuehre_aus(daten, daten.parent / "ausgabe")
    except Exception as fehler:
        raise Abweichung(f"Der zweite Lauf mit denselben Dateien bricht ab ({type(fehler).__name__}: {fehler}). "
                         "Vor dem Speichern müssen die Tabellen geleert werden (datenbank.leere_tabellen), sonst sind die Schlüssel doppelt.")
    gleich(zweites[2], erstes[2], "Der zweite Lauf liefert ein anderes Ergebnis als der erste.")


# ------------------------------------------------------------------ A-20
def karten_modul():
    """Lädt karten_speisen auch dann, wenn die Bibliotheken für den Kartengenerator nicht installiert sind."""
    for name in ("segno", "fpdf"):
        try:
            __import__(name)
        except ImportError:
            ersatz = types.ModuleType(name)
            ersatz.FPDF = object
            sys.modules[name] = ersatz
    return modul("karten_speisen")


@pruefung("A-20", "Aus jeder Zeile der Datenbank wird ein Dictionary mit den vier Schlüsseln des Kartengenerators.", "karten_speisen.py, baue_karten; Beschreibung in karten_generator.py")
def test_a20_struktur():
    k = karten_modul()
    gleich(k.baue_karten([(17, "Samir", "ITM2", "TL-017-56"), (5, "Emil", "ITM2", "TL-005-12")]),
           [{"startnummer": 17, "vorname": "Samir", "klasse": "ITM2", "code": "TL-017-56"},
            {"startnummer": 5, "vorname": "Emil", "klasse": "ITM2", "code": "TL-005-12"}],
           "Zwei Zeilen ergeben nicht die zwei verlangten Dictionaries. Die Schlüssel heißen startnummer, vorname, klasse, code.")


@pruefung("A-20", "Ein Code, der nicht zur Startnummer gehört, kommt nicht auf eine Karte.", "karten_speisen.py, baue_karten; A-02")
def test_a20_pruefung():
    k = karten_modul()
    gleich(len(k.baue_karten([(17, "Samir", "ITM2", "TL-017-56")]) or []), 1, "Erst muss eine gültige Zeile eine Karte ergeben.")
    try:
        k.baue_karten([(17, "Samir", "ITM2", "TL-018-93")])
    except ValueError:
        return
    raise Abweichung("Die Zeile (17, …, TL-018-93) wurde angenommen. Der Code gehört zur Startnummer 18. "
                     "Eine Karte mit falschem Code bucht jeden Scan auf einen anderen Läufer; verlangt ist ein Fehler (raise ValueError).")


@pruefung("A-20", "Die Datenbank liefert die Kartendaten: Startnummer, Vorname, Klasse, Code, geordnet nach Klasse und Startnummer.", SQL + " (ORDER BY mit zwei Spalten); karten_daten")
def test_a20_daten():
    d, verbindung = gefuellt()
    gleich(d.karten_daten(verbindung), [(13, "Malik", "ITM1", "TL-013-08"), (5, "Emil", "ITM2", "TL-005-12"), (17, "Samir", "ITM2", "TL-017-56")],
           "karten_daten liefert nicht die drei erwarteten Zeilen in der Reihenfolge Klasse, dann Startnummer.")


if __name__ == "__main__":
    sys.exit(1 if berichte("Phase 4: Auswerten und vorführen") else 0)
