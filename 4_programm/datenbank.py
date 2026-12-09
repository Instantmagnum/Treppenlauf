"""Treppenlauf 2027 – Zugriff auf treppenlauf.db (Phase 3 und 4).

Die Datenbank und ihr Schema sind vorgegeben (3_daten/schema.sql).
Jede Anweisung steht als SQL-Text mit Platzhaltern (?) da: Werte werden nie in den Text geklebt (A-14).

Hilfe für die ganze Datei:
    /datenmanagement/aufsetzen     SQLite in Python verbinden
    /sql (Bereich Abfragen)        SELECT
    /sql (Bereich Ändern)          INSERT, UPDATE, DELETE
    Hinweis Python: verbindung.execute(anweisung, (wert1, wert2)) setzt die Werte an die Stellen der ?.
    Nach dem Schreiben verbindung.commit(). Eine Abfrage liefert Zeilen als Tupel; aus jeder Zeile bildet ihr ein Objekt.
"""
import sqlite3

from modell import Laeufer, Sponsor


def verbinde(pfad: str) -> sqlite3.Connection:
    """Öffnet die Datenbank. Fremdschlüssel werden geprüft."""
    verbindung = sqlite3.connect(pfad)
    verbindung.execute("PRAGMA foreign_keys = ON")
    return verbindung


def leere_tabellen(verbindung: sqlite3.Connection) -> None:
    """Leert alle Tabellen, damit ein zweiter Programmlauf dasselbe Ergebnis liefert."""
    for tabelle in ("ergebnis", "sponsor", "scan", "laeufer"):
        verbindung.execute(f"DELETE FROM {tabelle}")
    verbindung.execute("DELETE FROM sqlite_sequence")
    verbindung.commit()


# ------------------------------------------------------------------ Phase 3: schreiben

def speichere_laeufer(verbindung: sqlite3.Connection, laeufer: list[Laeufer]) -> None:
    """Schreibt alle Läufer in die Tabelle laeufer. Eure Aufgabe: A-14"""
    pass


def speichere_scans(verbindung: sqlite3.Connection, scans: list[dict]) -> None:
    """Schreibt alle gültigen Scans in die Tabelle scan. Eure Aufgabe: A-14"""
    pass


def speichere_zusagen(verbindung: sqlite3.Connection, zusagen: list[dict]) -> None:
    """Schreibt alle gültigen Zusagen in die Tabelle sponsor. Eure Aufgabe: A-14"""
    pass


# ------------------------------------------------------------------ Phase 4: korrigieren

def aendere_klasse(verbindung: sqlite3.Connection, startnummer: int, klasse: str) -> int:
    """Korrigiert die Klasse eines Läufers. Liefert die Zahl der geänderten Zeilen.

    Eure Aufgabe: A-17 | Hilfe: /sql (Ändern: UPDATE mit WHERE)
    """
    pass


def loesche_zusage(verbindung: sqlite3.Connection, startnummer: int, name: str) -> int:
    """Löscht eine zurückgezogene Zusage. Liefert die Zahl der gelöschten Zeilen.

    Eure Aufgabe: A-18 | Hilfe: /sql (Ändern: DELETE mit WHERE)
    """
    pass


# ------------------------------------------------------------------ Phase 4: lesen, Zeile wird Objekt

def lade_laeufer(verbindung: sqlite3.Connection) -> list[Laeufer]:
    """Liest alle Läufer und bildet je Zeile ein Objekt. Eure Aufgabe: A-15"""
    pass


def lade_scans(verbindung: sqlite3.Connection, startnummer: int) -> list[tuple[str, str]]:
    """Liest die Scans eines Läufers als Paare (station, zeit als Text). Eure Aufgabe: A-15"""
    pass


def lade_zusagen(verbindung: sqlite3.Connection) -> list[tuple[str, int, float, float]]:
    """Liest alle Zusagen. Eure Aufgabe: A-15"""
    pass


def speichere_ergebnis(verbindung: sqlite3.Connection, laeufer: Laeufer, spende: float) -> None:
    """Schreibt das Ergebnis eines Läufers in die Tabelle ergebnis. Eure Aufgabe: A-15"""
    pass


def rangliste(verbindung: sqlite3.Connection) -> list[tuple[int, str, str, int, float]]:
    """Liefert (startnummer, vorname, klasse, punkte, spende), beste Punktzahl zuerst.

    Bei gleicher Punktzahl entscheidet die kleinere Startnummer.

    Eure Aufgabe: A-16 | Hilfe: /sql (Abfragen: SELECT über zwei Tabellen, ORDER BY)
    """
    pass


def karten_daten(verbindung: sqlite3.Connection) -> list[tuple[int, str, str, str]]:
    """Liefert (startnummer, vorname, klasse, code) für die Startkarten. Eure Aufgabe: A-20"""
    pass
