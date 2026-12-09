"""Treppenlauf 2027 – drei Dateien einlesen (Phase 3 „Daten“).

Jede Funktion liefert zwei Dinge zurück: die gültigen Datensätze und die Zahl der abgelehnten.
Die Datensätze sind einfache Dictionaries mit festen Schlüsseln (siehe Docstring).
Nur Standardbibliothek (R-02).
"""
import csv
import json
import xml.etree.ElementTree as ET
from datetime import datetime

from modell import STATIONEN, startnummer_aus_code


def lies_teilnehmer(pfad: str) -> tuple[list[dict], int]:
    """Liest teilnehmer.csv.

    Rückgabe: Liste aus {"startnummer": int, "vorname": str, "klasse": str, "betrieb": str}
              und die Zahl der übersprungenen Zeilen.

    Die Datei mit open(pfad, encoding="utf-8", newline="") öffnen, sonst stimmen unter Windows die Umlaute nicht.

    Eure Aufgabe: A-11 | Hilfe: /datenmanagement/datenformate (CSV, csv.DictReader), /datenmanagement/datentypen
    """
    pass


def lies_scans(pfad: str, startnummern: set[int]) -> tuple[list[dict], int]:
    """Liest scans.json. startnummern sind die angemeldeten Startnummern.

    Rückgabe: Liste aus {"startnummer": int, "station": str, "zeit": datetime}
              und die Zahl der abgelehnten Scans.

    Die Datei mit open(pfad, encoding="utf-8") öffnen.

    Eure Aufgabe: A-12 | Hilfe: /datenmanagement/datenformate (JSON, json.load), /datenmanagement/datentypen (Datum und Zeit)
    """
    pass


def euro(text: str) -> float:
    """Wandelt „2,50“ in die Zahl 2.5 um.

    Eure Aufgabe: A-13 | Hilfe: /datenmanagement/datentypen (Dezimalkomma)
    """
    pass


def lies_zusagen(pfad: str, startnummern: set[int]) -> tuple[list[dict], int]:
    """Liest sponsoren.xml.

    Rückgabe: Liste aus {"name": str, "startnummer": int, "betrag_je_10_punkte": float, "hoechstbetrag": float}
              und die Zahl der abgelehnten Zusagen.

    Eure Aufgabe: A-13 | Hilfe: /datenmanagement/datenformate (XML: Element, Attribut, ElementTree)
    """
    pass
