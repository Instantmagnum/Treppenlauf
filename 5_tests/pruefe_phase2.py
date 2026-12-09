"""Treppenlauf 2027 – Tests zu Phase 2 „Fachklassen“ (A-01 bis A-10).

Aufruf im Ordner 5_tests:   python pruefe_phase2.py
"""
import sys
from datetime import datetime

from pruefrahmen import Abweichung, berichte, erwarte, gleich, modul, pruefung

KLASSE = "modell.py; Erklärung unter /modellieren/klasse"
ALGO = "modell.py, werte_scans_aus; euer Aktivitätsdiagramm und euer Pseudocode aus Phase 1"


def t(uhrzeit: str) -> datetime:
    return datetime.fromisoformat("2027-03-12T" + uhrzeit)


def neuer_laeufer(nr: int = 17):
    return modul("modell").Laeufer(nr, "Samir", "ITM2", "Systemhaus Averbeck GmbH")


def ausgewertet(scans):
    """Bildet einen Lauf mit einem Läufer und wertet die Scans aus. Liefert (aufstiege, abstiege, verworfen, punkte)."""
    m = modul("modell")
    lauf = m.Spendenlauf("Probe")
    person = neuer_laeufer()
    lauf.registriere(person)
    lauf.werte_scans_aus(person, scans)
    return person.get_aufstiege(), person.get_abstiege(), person.get_verworfen(), person.punkte()


# ------------------------------------------------------------------ A-01
@pruefung("A-01", "Ein Läufer merkt sich Startnummer, Vorname, Klasse und Betrieb.", KLASSE + " (Konstruktor, lesende Methoden)")
def test_a01_werte():
    person = neuer_laeufer()
    gleich(person.get_startnummer(), 17, "get_startnummer() liefert nicht die Startnummer aus dem Konstruktor.")
    gleich(person.get_vorname(), "Samir", "get_vorname() liefert nicht den Vornamen aus dem Konstruktor.")
    gleich(person.get_klasse(), "ITM2", "get_klasse() liefert nicht die Klasse aus dem Konstruktor.")
    gleich(person.get_betrieb(), "Systemhaus Averbeck GmbH", "get_betrieb() liefert nicht den Betrieb aus dem Konstruktor.")
    erwarte(isinstance(person.get_startnummer(), int), "Die Startnummer ist keine Ganzzahl. Der Katalog verlangt eine Ganzzahl.")


@pruefung("A-01", "Die Werte eines Läufers sind von außen nur lesbar.", KLASSE + " (Sichtbarkeit: privat)")
def test_a01_privat():
    person = neuer_laeufer()
    gleich(person.get_startnummer(), 17, "Erst muss der Konstruktor die Werte ablegen.")
    offen = [name for name in vars(person) if not name.startswith("_Laeufer__")]
    erwarte(not offen, f"Diese Attribute sind von außen erreichbar und änderbar: {', '.join(offen)}. "
                       "Der Katalog sagt: von außen nur lesbar. Private Attribute beginnen in Python mit zwei Unterstrichen.")


# ------------------------------------------------------------------ A-02
@pruefung("A-02", "Der Prüfteil folgt der Rechenregel (Startnummer · 37 + 2027) MOD 100.", "modell.py, pruefteil; MOD unter /modellieren/pseudocode")
def test_a02_pruefteil():
    m = modul("modell")
    gleich(m.pruefteil(17), 56, "Für die Startnummer 17 stimmt der Prüfteil nicht (17 · 37 + 2027 = 2656, Rest bei Teilung durch 100 ist 56).")
    gleich(m.pruefteil(13), 8, "Für die Startnummer 13 stimmt der Prüfteil nicht (13 · 37 + 2027 = 2508, Rest 8).")


@pruefung("A-02", "Der Code hat die Form TL-017-56, mit führenden Nullen.", "modell.py, Laeufer.code; /datenmanagement/datentypen")
def test_a02_code():
    gleich(neuer_laeufer(17).code(), "TL-017-56", "Der Code der Startnummer 17 stimmt nicht.")
    gleich(neuer_laeufer(5).code(), "TL-005-12", "Die Startnummer muss dreistellig im Code stehen, mit führenden Nullen.")
    gleich(neuer_laeufer(13).code(), "TL-013-08", "Der Prüfteil muss zweistellig im Code stehen, auch wenn er kleiner als 10 ist.")


@pruefung("A-02", "Ein gültiger Code liefert die Startnummer, ein ungültiger nichts.", "modell.py, startnummer_aus_code; /datenmanagement/datenformate")
def test_a02_lesen():
    m = modul("modell")
    gleich(m.startnummer_aus_code("TL-017-56"), 17, "Der gültige Code TL-017-56 wird nicht als Startnummer 17 erkannt.")
    erwarte(m.startnummer_aus_code("TL-017-55") is None,
            "Der Code TL-017-55 wurde angenommen. Sein Prüfteil ist falsch (richtig wäre 56); der Katalog sagt: ungültig.")
    erwarte(m.startnummer_aus_code("17") is None, "Der Text „17“ wurde als Code angenommen. Ein Code hat drei Teile, getrennt durch Bindestriche.")
    erwarte(m.startnummer_aus_code("XX-017-56") is None, "Ein Code, der nicht mit TL beginnt, wurde angenommen.")
    erwarte(m.startnummer_aus_code("TL-0a7-56") is None, "Ein Code mit Buchstaben in der Startnummer wurde angenommen.")
    erwarte(m.startnummer_aus_code("TL-17-56") is None,
            "Der Code TL-17-56 wurde angenommen. Die Startnummer muss im Code dreistellig stehen (TL-017-56); prüft die Länge des mittleren Teils.")
    erwarte(m.startnummer_aus_code("TL-021-4") is None,
            "Der Code TL-021-4 wurde angenommen. Der Prüfteil muss im Code zweistellig stehen (TL-021-04); prüft die Länge des letzten Teils.")


# ------------------------------------------------------------------ A-03
@pruefung("A-03", "Die drei Zähler beginnen bei 0 und zählen einzeln hoch.", KLASSE + " (Methoden, die den Zustand ändern)")
def test_a03_zaehler():
    person = neuer_laeufer()
    gleich((person.get_aufstiege(), person.get_abstiege(), person.get_verworfen()), (0, 0, 0), "Ein neuer Läufer muss drei Zähler mit dem Wert 0 haben.")
    person.buche_aufstieg(); person.buche_aufstieg(); person.buche_abstieg(); person.buche_verworfen()
    gleich(person.get_aufstiege(), 2, "Nach zwei Aufrufen von buche_aufstieg() steht der Zähler der Aufstiege nicht auf 2.")
    gleich(person.get_abstiege(), 1, "Nach einem Aufruf von buche_abstieg() steht der Zähler der Abstiege nicht auf 1.")
    gleich(person.get_verworfen(), 1, "Nach einem Aufruf von buche_verworfen() steht der Zähler der verworfenen Strecken nicht auf 1.")


@pruefung("A-03", "Punkte sind (Aufstiege + Abstiege) · 5; verworfene Strecken zählen nicht.", "modell.py, Laeufer.punkte")
def test_a03_punkte():
    person = neuer_laeufer()
    gleich(person.punkte(), 0, "Ein neuer Läufer hat 0 Punkte.")
    person.buche_aufstieg(); person.buche_abstieg(); person.buche_aufstieg()
    gleich(person.punkte(), 15, "Zwei Aufstiege und ein Abstieg sind drei Strecken zu je 5 Punkten.")
    person.buche_verworfen()
    gleich(person.punkte(), 15, "Eine verworfene Strecke hat die Punkte verändert. Sie zählt nicht.")


# ------------------------------------------------------------------ A-04, A-05
@pruefung("A-04", "Der Spendenlauf nimmt Läufer auf und lehnt eine doppelte Startnummer ab.", KLASSE + " (Aggregation: Liste von Objekten)")
def test_a04():
    m = modul("modell")
    lauf = m.Spendenlauf("Probe")
    gleich(lauf.get_titel(), "Probe", "Der Spendenlauf legt seinen Titel nicht ab: get_titel() liefert nicht den Titel aus dem Konstruktor. "
                                      "Der Test zu A-04 braucht den Titel, bevor er die Aufnahme prüft.")
    lauf.registriere(neuer_laeufer(17)); lauf.registriere(neuer_laeufer(18))
    gleich(len(lauf.get_laeufer()), 2, "Nach zwei Aufnahmen enthält der Lauf nicht zwei Läufer.")
    try:
        lauf.registriere(neuer_laeufer(17))
    except ValueError:
        gleich(len(lauf.get_laeufer()), 2, "Die doppelte Startnummer wurde gemeldet, der Läufer aber trotzdem aufgenommen.")
        return
    raise Abweichung("Die Startnummer 17 wurde ein zweites Mal aufgenommen, ohne Fehler. "
                     "Der Katalog sagt: Die Aufnahme wird mit einem Fehler abgelehnt (raise ValueError).")


@pruefung("A-05", "Der Spendenlauf findet einen Läufer über die Startnummer.", "modell.py, Spendenlauf.finde; Suche in einer Liste unter /modellieren/pseudocode")
def test_a05():
    m = modul("modell")
    lauf = m.Spendenlauf("Probe")
    erste, zweite = neuer_laeufer(17), neuer_laeufer(18)
    lauf.registriere(erste); lauf.registriere(zweite)
    erwarte(lauf.finde(18) is zweite, "finde(18) liefert nicht das Objekt mit der Startnummer 18. "
                                      "Wird der erste Läufer der Liste zurückgegeben, statt verglichen?")
    erwarte(lauf.finde(17) is erste, "finde(17) liefert nicht das Objekt mit der Startnummer 17.")
    erwarte(lauf.finde(99) is None, "finde(99) liefert etwas, obwohl es die Startnummer nicht gibt. Der Katalog sagt: Das Ergebnis ist leer (None).")


# ------------------------------------------------------------------ A-06 bis A-09
@pruefung("A-09", "Unten nach oben ist ein Aufstieg, oben nach unten ein Abstieg, je 5 Punkte.", ALGO)
def test_a09_richtung():
    gleich(ausgewertet([("EG", t("10:00:00")), ("OG9", t("10:01:40")), ("EG", t("10:02:50"))]), (1, 1, 0, 10),
           "Drei Scans EG, OG9, EG mit genug Zeit sind ein Aufstieg und ein Abstieg. Reihenfolge der Werte: Aufstiege, Abstiege, verworfen, Punkte.")
    gleich(ausgewertet([("OG9", t("10:00:00")), ("EG", t("10:01:00"))]), (0, 1, 0, 5),
           "Wer oben beginnt und unten ankommt, hat einen Abstieg, keinen Aufstieg. Entscheidet die Station des späteren Scans die Richtung?")


@pruefung("A-06", "Die Scans werden vor der Auswertung nach der Zeit geordnet.", ALGO + "; sorted mit key")
def test_a06_ordnung():
    gleich(ausgewertet([("EG", t("10:02:50")), ("EG", t("10:00:00")), ("OG9", t("10:01:40"))]), (1, 1, 0, 10),
           "Dieselben drei Scans in anderer Reihenfolge ergeben ein anderes Ergebnis. Die Liste wird nicht nach der Zeit geordnet.")


@pruefung("A-06", "Eine Strecke braucht zwei Scans; ein einzelner Scan ergibt nichts.", ALGO)
def test_a06_einzeln():
    gleich(ausgewertet([("EG", t("10:00:00"))]), (0, 0, 0, 0), "Ein einzelner Scan hat schon etwas gezählt. Erst zwei aufeinanderfolgende Scans bilden eine Strecke.")
    gleich(ausgewertet([]), (0, 0, 0, 0), "Eine leere Liste von Scans muss ohne Fehler 0 ergeben.")


@pruefung("A-07", "Zwei Scans an derselben Station: Die Strecke wird verworfen.", ALGO)
def test_a07_gleich():
    gleich(ausgewertet([("EG", t("10:00:00")), ("EG", t("10:00:08")), ("OG9", t("10:01:40"))]), (1, 0, 1, 5),
           "EG, EG, OG9: Die erste Strecke hat zweimal dieselbe Station und wird verworfen, die zweite ist ein Aufstieg.")


@pruefung("A-07", "Nach einer verworfenen Strecke gilt der spätere Scan weiter.", ALGO)
def test_a07_weiter():
    gleich(ausgewertet([("EG", t("10:00:00")), ("EG", t("10:01:00")), ("OG9", t("10:01:20"))]), (0, 0, 2, 0),
           "EG 10:00:00, EG 10:01:00, OG9 10:01:20: Die zweite Strecke beginnt beim späteren EG-Scan und dauert nur 20 Sekunden, "
           "also ebenfalls verworfen. Wer hier einen Aufstieg zählt, rechnet vom ersten Scan aus.")


@pruefung("A-08", "Eine Strecke unter 30 Sekunden wird verworfen.", ALGO)
def test_a08_schnell():
    gleich(ausgewertet([("EG", t("10:00:00")), ("OG9", t("10:00:29")), ("EG", t("10:00:59"))]), (0, 1, 1, 5),
           "EG, OG9 nach 29 Sekunden, EG nach weiteren 30 Sekunden: Der Aufstieg ist zu schnell und wird verworfen, der Abstieg zählt.")


@pruefung("A-08", "Genau 30 Sekunden zählen.", ALGO + " (Vergleichszeichen)")
def test_a08_grenze():
    gleich(ausgewertet([("EG", t("10:00:00")), ("OG9", t("10:00:30"))]), (1, 0, 0, 5),
           "Eine Strecke von genau 30 Sekunden wurde verworfen. Der Katalog sagt: Genau 30 Sekunden zählen. Prüft das Vergleichszeichen.")


# ------------------------------------------------------------------ A-10
def sponsor_mit(punkte: int, betrag: float, deckel: float):
    m = modul("modell")
    person = neuer_laeufer()
    for _ in range(punkte // 5):
        person.buche_aufstieg()
    return m.Sponsor("Probe GmbH", betrag, deckel, person), person


@pruefung("A-10", "Ein Sponsor kennt seinen Namen und genau einen Läufer.", KLASSE + " (gerichtete Assoziation)")
def test_a10_assoziation():
    sponsor, person = sponsor_mit(0, 4.5, 40.0)
    gleich(sponsor.get_name(), "Probe GmbH", "get_name() liefert nicht den Namen aus dem Konstruktor.")
    erwarte(sponsor.get_laeufer() is person, "get_laeufer() liefert nicht dasselbe Läufer-Objekt, das der Konstruktor bekommen hat. "
                                             "Die Assoziation ist ein Attribut vom Typ Laeufer, keine Kopie und keine Startnummer.")


@pruefung("A-10", "Gezahlt wird je volle 10 Punkte.", "modell.py, Sponsor.spende; DIV unter /modellieren/pseudocode, in Python //")
def test_a10_volle_zehner():
    sponsor, _ = sponsor_mit(35, 4.5, 40.0)
    gleich(sponsor.spende(), 13.5, "35 Punkte sind 3 volle Zehner, nicht 3,5. Bei 4,50 € je 10 Punkte sind das 13,50 €. Wird ganzzahlig geteilt?")
    sponsor, _ = sponsor_mit(5, 4.5, 40.0)
    gleich(sponsor.spende(), 0.0, "5 Punkte sind noch kein voller Zehner, die Spende ist 0.")


@pruefung("A-10", "Die Spende ist höchstens der Höchstbetrag.", "modell.py, Sponsor.spende")
def test_a10_deckel():
    sponsor, _ = sponsor_mit(35, 5.0, 10.0)
    gleich(sponsor.spende(), 10.0, "3 volle Zehner zu 5,00 € wären 15,00 €, der Höchstbetrag ist aber 10,00 €.")
    sponsor, _ = sponsor_mit(20, 5.0, 10.0)
    gleich(sponsor.spende(), 10.0, "2 volle Zehner zu 5,00 € sind genau der Höchstbetrag von 10,00 €.")


@pruefung("A-10", "Die Spende folgt den Punkten des Läufers und ist auf Cent gerundet.", "modell.py, Sponsor.spende; round")
def test_a10_aktuell():
    sponsor, person = sponsor_mit(10, 3.333, 100.0)
    gleich(sponsor.spende(), 3.33, "1 voller Zehner zu 3,333 € muss auf Cent gerundet 3,33 € ergeben.")
    person.buche_aufstieg(); person.buche_abstieg()
    gleich(sponsor.spende(), 6.67, "Nach zwei weiteren Strecken hat der Läufer 20 Punkte, die Spende muss mitwachsen (2 · 3,333 € = 6,67 €). "
                                   "Wird die Spende im Konstruktor einmal gerechnet statt bei jedem Aufruf?")


if __name__ == "__main__":
    sys.exit(1 if berichte("Phase 2: Fachklassen") else 0)
