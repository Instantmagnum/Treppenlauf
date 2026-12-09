"""Treppenlauf 2027 – Startkarten erzeugen (Phase 4, A-20).

Der Generator ist vorgegeben (karten_generator.py). Die Leistung hier:
die Daten aus der Datenbank holen und in genau die Struktur bringen, die der Generator verlangt.

Aufruf im Ordner 4_programm, NACH main.py:
    python karten_speisen.py

Hilfe: Docstring in karten_generator.py (Schnittstelle), INSTALLATION.md (pip),
           /modellieren/klasse (fremden Code über seine Schnittstelle nutzen)
"""
import sys
from pathlib import Path

import datenbank
from karten_generator import erzeuge_karten, erzeuge_stationskarten
from modell import startnummer_aus_code


def baue_karten(zeilen: list[tuple[int, str, str, str]]) -> list[dict]:
    """Macht aus den Zeilen der Datenbank die Liste für den Generator.

    Eure Aufgabe: A-20: Jede Zeile wird ein Dictionary mit den vier verlangten Schlüsseln.
    Vorher wird geprüft, ob der Code wirklich zur Startnummer gehört (A-02).
    """
    pass


if __name__ == "__main__":
    hier = Path(__file__).resolve().parent
    daten = Path(sys.argv[1]) if len(sys.argv) > 1 else hier.parent / "3_daten"
    ausgabe = Path(sys.argv[2]) if len(sys.argv) > 2 else hier.parent / "ausgabe"
    verbindung = datenbank.verbinde(str(daten / "treppenlauf.db"))
    karten = baue_karten(datenbank.karten_daten(verbindung))                 # A-20
    verbindung.close()
    logo = hier / "logo.png"
    anzahl = erzeuge_karten(karten, str(ausgabe / "startkarten.pdf"), logo=str(logo) if logo.exists() else None)
    erzeuge_stationskarten(str(ausgabe / "stationskarten.pdf"))          #   (fertig, nicht ändern) für die Scan-Station
    print(anzahl, "Startkarten und 2 Stationskarten geschrieben")
