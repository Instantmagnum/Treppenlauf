"""Treppenlauf 2027 – Hauptprogramm (Phasen 3 und 4).

Aufruf im Ordner 4_programm:
    python main.py                       nutzt ../3_daten und schreibt nach ../ausgabe
    python main.py <datenordner> <ausgabeordner>

Der Ablauf in acht Schritten (Kommentare „Schritt n“) liegt im Startpaket,
         ebenso der Kopf von lade_und_werte_aus().
Eure Aufgabe: Die Aufrufe unter jedem Schritt.
"""
import json
import sys
from datetime import datetime
from pathlib import Path

import datenbank
import einlesen
from modell import Laeufer, Spendenlauf, Sponsor

# Die zwei Korrekturen aus dem Auftrag (A-17, A-18)
KORREKTUR_KLASSE = (12, "ITM1")                                  # Startnummer 12 gehört in die ITM1
KORREKTUR_ZUSAGE = (14, "Elektrobau Dreyerhoff GmbH")            # Zusage zurückgezogen: Nr. 14 ist nicht gestartet


def lade_und_werte_aus(verbindung) -> tuple[Spendenlauf, list[Sponsor]]:
    """Schritte 4 bis 6: aus der Datenbank laden, Scans prüfen, Spenden rechnen und speichern.

    Gibt den ausgewerteten Spendenlauf und die Liste der Sponsoren zurück.
    """
    # Schritt 4: Objekte aus der Datenbank laden (Zeile wird Objekt) ---------- A-15

    # Schritt 5: Prüfalgorithmus je Läufer ------------------------------------ A-06 bis A-09

    # Schritt 6: Spenden rechnen und Ergebnis speichern ----------------------- A-10, A-15
    pass


def fuehre_aus(datenordner: Path, ausgabeordner: Path) -> tuple[Spendenlauf, list[Sponsor], dict]:
    """Der ganze Ablauf in acht Schritten. Gibt Spendenlauf, Sponsoren und das Ergebnis zurück.

    Das Ergebnis ist ein Dictionary mit genau diesen Schlüsseln (A-19):
        "lauf"           Titel des Spendenlaufs
        "angemeldet"     Zahl der Läufer
        "abgelehnt"      {"zeilen": …, "scans": …, "zusagen": …}
        "korrekturen"    {"klasse_geaendert": …, "zusage_geloescht": …}
        "punkte_gesamt"  Summe aller Punkte
        "spende_gesamt"  Summe aller Spenden, auf Cent gerundet
        "rangliste"      Liste aus {"platz", "startnummer", "vorname", "klasse", "punkte", "spende"}
    Dasselbe Dictionary steht danach in ausgabe/ergebnis.json.
    """
    # Schritt 1: Dateien einlesen ------------------------------------------- A-11, A-12, A-13

    # Schritt 2: Objekte bilden und in die Datenbank schreiben --------------- A-01, A-04, A-14

    # Schritt 3: zwei Korrekturen in der Datenbank ---------------------------- A-17, A-18

    # Schritte 4 bis 6 stehen in lade_und_werte_aus() ------------------------- A-15, A-06 bis A-10

    # Schritt 7: Rangliste und Summen ----------------------------------------- A-16

    # Schritt 8: Ergebnisdatei schreiben -------------------------------------- A-19
    pass


def main(datenordner: Path, ausgabeordner: Path) -> dict:
    """Wie fuehre_aus(), gibt aber nur das Ergebnis zurück."""
    return fuehre_aus(datenordner, ausgabeordner)[2]


if __name__ == "__main__":
    hier = Path(__file__).resolve().parent
    daten = Path(sys.argv[1]) if len(sys.argv) > 1 else hier.parent / "3_daten"
    ausgabe = Path(sys.argv[2]) if len(sys.argv) > 2 else hier.parent / "ausgabe"
    main(daten, ausgabe)
