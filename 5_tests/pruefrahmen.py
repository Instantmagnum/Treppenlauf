"""Treppenlauf 2027 – Prüfrahmen für die Tests je Phase.          (fertig, nicht ändern)

Jeder Test gehört zu einer Anforderung und sagt bei einer Abweichung,
was an der Anforderung noch nicht erfüllt ist und wo ihr nachsehen könnt.
Derselbe Rahmen läuft im Prüfstand auf der Projektseite.
"""
import contextlib
import importlib
import io
import shutil
import sys
import tempfile
import traceback
from pathlib import Path

HIER = Path(__file__).resolve().parent
PROGRAMM = HIER.parent / "4_programm"
DATEN = HIER.parent / "3_daten"
if str(PROGRAMM) not in sys.path:
    sys.path.insert(0, str(PROGRAMM))

_TESTS = []


class Abweichung(Exception):
    """Das Programm läuft, erfüllt die Anforderung aber noch nicht."""


def pruefung(anforderung: str, was: str, wo: str):
    """Meldet eine Testfunktion an. was: was geprüft wird. wo: wo man nachsieht."""
    def anmelden(funktion):
        _TESTS.append((anforderung, was, wo, funktion))
        return funktion
    return anmelden


def erwarte(bedingung: bool, diagnose: str) -> None:
    if not bedingung:
        raise Abweichung(diagnose)


def gleich(ist, soll, diagnose: str) -> None:
    """Vergleicht und nennt bei Abweichung Diagnose, erwarteten und erhaltenen Wert."""
    if ist is None and soll is not None:
        raise Abweichung(f"{diagnose} Erhalten: nichts (None). Steht im Rumpf noch pass, oder fehlt ein return?")
    if ist != soll:
        raise Abweichung(f"{diagnose} Erwartet: {soll!r}. Erhalten: {ist!r}.")


def modul(name: str):
    """Lädt eine eurer Dateien aus 4_programm."""
    return importlib.import_module(name)


def datenkopie() -> Path:
    """Kopiert 3_daten in einen Wegwerfordner, damit ein Test eure Dateien nicht verändert."""
    ziel = Path(tempfile.mkdtemp(prefix="treppenlauf_")) / "daten"
    shutil.copytree(DATEN, ziel)
    return ziel


_ERKLAERUNG = [
    ("NoneType", "Eine Funktion oder Methode hat nichts zurückgegeben (None), und damit wurde weitergerechnet. "
                 "Steht in einem Rumpf noch pass, oder fehlt ein return?"),
    ("ellipsis", "Im Lückentext steht noch ein ... . Ersetzt es durch den passenden Ausdruck. "
                 "Solange es dort steht, brechen auch alle Tests ab, die diese Methode brauchen (bei punkte() zum Beispiel A-09 und A-10)."),
    ("Ellipsis", "Im Lückentext steht noch ein ... . Ersetzt es durch den passenden Ausdruck. "
                 "Solange es dort steht, brechen auch alle Tests ab, die diese Methode brauchen (bei punkte() zum Beispiel A-09 und A-10)."),
    ("has no attribute", "Auf einem Objekt wird ein Attribut oder eine Methode verwendet, die es nicht gibt. "
                         "Vergleicht den Namen Buchstabe für Buchstabe mit dem Gerüst."),
    ("NameError", "Ein Name wird verwendet, den es an dieser Stelle nicht gibt. Tippfehler, oder fehlt self. davor?"),
    ("KeyError", "In einem Dictionary fehlt der verlangte Schlüssel. Vergleicht die Schlüssel mit der Beschreibung der Funktion."),
    ("OperationalError", "Die Datenbank versteht die SQL-Anweisung nicht. Prüft Tabellen- und Spaltennamen gegen schema.sql."),
    ("IntegrityError", "Die Datenbank lehnt die Zeile ab (doppelter Schlüssel, fehlender Wert oder unbekannte Startnummer)."),
    ("ProgrammingError", "Zahl der Platzhalter (?) und Zahl der übergebenen Werte passen nicht zusammen."),
    ("ValueError", "Ein Wert hat die falsche Form, zum Beispiel Text, der keine Zahl ist."),
    ("TypeError", "Zwei Werte passen vom Typ nicht zusammen, oder ein Aufruf hat zu viele oder zu wenige Argumente."),
    ("IndexError", "Es wird auf eine Stelle zugegriffen, die es in der Liste nicht gibt."),
    ("ModuleNotFoundError", "Eine Datei oder Bibliothek wurde nicht gefunden. Liegt sie in 4_programm, und ist sie installiert?"),
    ("SyntaxError", "Python kann die Datei nicht lesen: Schreibfehler in der Sprache selbst (Klammer, Doppelpunkt, Einrückung)."),
]


def _fehlerstelle(fehler: BaseException) -> str:
    """Sucht die letzte Zeile des Fehlers, die in einer Datei aus 4_programm liegt."""
    stelle = ""
    for eintrag in traceback.extract_tb(fehler.__traceback__):
        if Path(eintrag.filename).parent.name == PROGRAMM.name or Path(eintrag.filename).parent == PROGRAMM:
            stelle = f"{Path(eintrag.filename).name}, Zeile {eintrag.lineno}: {eintrag.line}"
    if isinstance(fehler, SyntaxError) and fehler.filename:
        stelle = f"{Path(fehler.filename).name}, Zeile {fehler.lineno}"
    return stelle


def _erklaere(fehler: BaseException) -> str:
    text = f"{type(fehler).__name__}: {fehler}"
    for merkmal, satz in _ERKLAERUNG:
        if merkmal in text:
            return satz
    return "Lest die Meldung von hinten: Der letzte Satz nennt die Ursache."


def laufe() -> list[dict]:
    """Führt alle angemeldeten Tests aus und liefert je Test ein Ergebnis."""
    ergebnisse = []
    for anforderung, was, wo, funktion in _TESTS:
        eintrag = {"anforderung": anforderung, "was": was, "wo": wo, "stand": "bestanden", "meldung": ""}
        try:
            with contextlib.redirect_stdout(io.StringIO()):      # Ausgaben eures Programms stören den Bericht nicht
                funktion()
        except Abweichung as abweichung:
            eintrag["stand"] = "offen"
            eintrag["meldung"] = f"{anforderung} ist noch nicht sauber umgesetzt: {abweichung}"
        except NotImplementedError as fehler:
            eintrag["stand"] = "offen"
            eintrag["meldung"] = f"{anforderung}: {fehler}"
        except BaseException as fehler:                      # auch SystemExit aus eurem Code
            eintrag["stand"] = "fehler"
            stelle = _fehlerstelle(fehler)
            eintrag["meldung"] = (f"{anforderung} lässt sich noch nicht prüfen, weil das Programm abbricht. "
                                  f"Meldung: {type(fehler).__name__}: {fehler}. "
                                  + (f"Stelle: {stelle}. " if stelle else "") + f"Das heißt: {_erklaere(fehler)}")
        ergebnisse.append(eintrag)
    return ergebnisse


def berichte(titel: str) -> int:
    """Druckt den Bericht. Rückgabe: Zahl der Tests, die nicht bestanden sind."""
    ergebnisse = laufe()
    zeichen = {"bestanden": "[ bestanden ]", "offen": "[   offen   ]", "fehler": "[ Abbruch   ]"}
    print(titel)
    print("=" * len(titel))
    for e in ergebnisse:
        print(f"{zeichen[e['stand']]} {e['anforderung']}  {e['was']}")
        if e["stand"] != "bestanden":
            print(f"                {e['meldung']}")
            print(f"                Nachsehen: {e['wo']}")
    offen = [e for e in ergebnisse if e["stand"] != "bestanden"]
    print()
    if offen:
        nummern = sorted({e["anforderung"] for e in offen})
        print(f"{len(ergebnisse) - len(offen)} von {len(ergebnisse)} Tests bestanden. Noch offen: {', '.join(nummern)}.")
    else:
        print(f"Alle {len(ergebnisse)} Tests bestanden. Holt jetzt das Vergleichsdokument bei der Lehrkraft.")
    return len(offen)
