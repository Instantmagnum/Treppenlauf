"""Treppenlauf 2027 – Oberfläche anbinden (Phase 5).

Aufruf im Ordner 4_programm:
    python app.py

Die drei Schritte als Kommentare.
Eure Aufgabe: Die Zeilen unter jedem Schritt.
Anforderung: A-21. Hilfe: ANLEITUNG_OBERFLAECHE.md
"""
from pathlib import Path

from main import fuehre_aus
from oberflaeche import Oberflaeche

HIER = Path(__file__).resolve().parent
DATEN = HIER.parent / "3_daten"
AUSGABE = HIER.parent / "ausgabe"


def neu_auswerten():
    """Liest alle Dateien neu ein, wertet aus und liefert das Paar für die Oberfläche."""
    # Schritt 1: den ganzen Ablauf laufen lassen; er gibt Spendenlauf, Sponsoren und Ergebnis zurück

    # Schritt 2: der Oberfläche reichen Spendenlauf und Sponsoren
    pass


if __name__ == "__main__":
    # Schritt 3: Oberfläche mit den eigenen Objekten bilden und starten.
    # Die Oberfläche bekommt drei Angaben: den Spendenlauf, die Sponsoren und neu_laden=neu_auswerten.
    pass
