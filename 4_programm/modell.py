"""Treppenlauf 2027 – Fachklassen (Phase 2).

Drei Klassen, keine Vererbung:
    Ein Spendenlauf hat beliebig viele Laeufer: Aggregation (A-04).
    Ein Sponsor kennt genau einen Laeufer: gerichtete Assoziation (A-10).
"""
from datetime import datetime

# Konstanten des Regelwerks. Wer eine Regel ändert, ändert sie hier.
PUNKTE_JE_STRECKE = 5        # A-09: eine Strecke hoch ODER runter
MINDESTZEIT_S = 30           # A-08: schneller geht es nur mit dem Aufzug
STATION_UNTEN = "EG"
STATION_OBEN = "OG9"
STATIONEN = (STATION_UNTEN, STATION_OBEN)


def pruefteil(startnummer: int) -> int:
    """Liefert den Prüfteil des Codes als Zahl von 0 bis 99.

    Eure Aufgabe: A-02 | Hilfe: /modellieren/pseudocode (MOD)
    """
    pass


def startnummer_aus_code(code: str) -> int | None:
    """Liefert die Startnummer, wenn der Code gültig ist, sonst None.

    Gültig ist „TL-<dreistellige Startnummer>-<zweistelliger Prüfteil>“,
    und der Prüfteil muss zur Startnummer passen.

    Eure Aufgabe: A-02, A-12 | Hilfe: /datenmanagement/datenformate (Text zerlegen), /datenmanagement/datentypen
    """
    pass


class Laeufer:
    """Eine Person, die am Treppenlauf teilnimmt. (A-01, A-03)"""

    def __init__(self, startnummer: int, vorname: str, klasse: str, betrieb: str) -> None:
        # Eure Aufgabe: A-01 | Hilfe: /modellieren/klasse (Attribute, Sichtbarkeit, Konstruktor)
        # Eure Aufgabe: A-03: Zähler beginnen bei 0
        pass

    # Eure Aufgabe: A-01 | lesende Methoden, je Attribut eine
    def get_startnummer(self) -> int:
        return self.startnummer

    def get_vorname(self) -> str:
        return self.vorname

    def get_klasse(self) -> str:
        return self.klasse

    def get_betrieb(self) -> str:
        return self.betrieb

    def get_aufstiege(self) -> int:
        return self.aufstiege

    def get_abstiege(self) -> int:
        return self.abstiege

    def get_verworfen(self) -> int:
        return self.verworfen

    def code(self) -> str:
        """Liefert den persönlichen Code, z. B. „TL-017-56“.

        Eure Aufgabe: A-02 | Hilfe: /datenmanagement/datentypen | Hinweis Python: f"{zahl:03d}" füllt auf drei Stellen mit Nullen auf
        """
        return f"TL-{self.startnummer:03d}-{pruefteil(self.startnummer):02d}"

    def buche_aufstieg(self) -> None:
        """Zählt einen gültigen Aufstieg. Eure Aufgabe: A-03, A-09"""
        self.aufstiege += 1
        return True

    def buche_abstieg(self) -> None:
        """Zählt einen gültigen Abstieg. Eure Aufgabe: A-03, A-09"""
        self.abstiege += 1
        return True

    def buche_verworfen(self) -> None:
        """Zählt eine verworfene Strecke. Eure Aufgabe: A-03, A-07, A-08"""
        self.verworfen += 1
        return True

    def punkte(self) -> int:
        abstiege = self.get_abstiege()
        aufstiege = self.get_aufstiege()
        self.punkte = (abstiege + aufstiege) * 5
        return self.punkte


class Sponsor:
    """Eine Zusage: Ein Sponsor fördert genau einen Läufer. (A-10)"""

    def __init__(self, name: str, betrag_je_10_punkte: float, hoechstbetrag: float, laeufer: Laeufer) -> None:
        # Eure Aufgabe: A-10 | Hilfe: /modellieren/klasse (gerichtete Assoziation: Attribut vom Typ der anderen Klasse)
        pass

    def get_name(self) -> str:
        pass

    def get_laeufer(self) -> Laeufer:
        pass

    def spende(self) -> float:
        """Liefert die Spende in Euro, auf Cent gerundet.

        Gezahlt wird je VOLLE 10 Punkte, höchstens der Höchstbetrag.

        Eure Aufgabe: A-10 | Hilfe: /modellieren/pseudocode (DIV), Hinweis Python: // teilt ganzzahlig, % liefert den Rest
        """
        pass


class Spendenlauf:
    """Der Lauf als Ganzes. Er hat Läufer (Aggregation, A-04) und wertet Scans aus (A-06 bis A-09)."""

    def __init__(self, titel: str) -> None:
        # Eure Aufgabe: A-04 | Hilfe: /modellieren/klasse (Aggregation: Liste von Objekten der Teil-Klasse)
        pass

    def get_titel(self) -> str:
        pass

    def get_laeufer(self) -> list[Laeufer]:
        pass

    def registriere(self, laeufer: Laeufer) -> None:
        """Nimmt einen Läufer auf. Eine doppelte Startnummer löst einen ValueError aus.

        Eure Aufgabe: A-04 | Hilfe: /modellieren/klasse (Aggregation)
        """
        pass

    def finde(self, startnummer: int) -> Laeufer | None:
        """Liefert den Läufer mit dieser Startnummer oder None.

        Eure Aufgabe: A-05 | Hilfe: /modellieren/pseudocode (Suche in einer Liste)
        """
        pass

    def werte_scans_aus(self, laeufer: Laeufer, scans: list[tuple[str, datetime]]) -> None:
        """Prüfalgorithmus: wertet alle Scans EINES Läufers aus.

        scans ist eine Liste aus Paaren (station, zeit), die Reihenfolge ist beliebig.
        Das Ergebnis steht danach in den Zählern des Läufers.

        Eure Aufgabe: A-06 bis A-09
        Dieser Algorithmus ist in Phase 1 als Aktivitätsdiagramm UND als Pseudocode modelliert
        (eure Blätter aus Phase 1).
        Hilfe: /modellieren/aktivitaet, /modellieren/pseudocode
        """
        pass

    def punkte_gesamt(self) -> int:
        """Liefert die Summe der Punkte aller Läufer. Eure Aufgabe: A-16"""
        pass
