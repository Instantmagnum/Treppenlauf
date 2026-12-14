"""Treppenlauf 2027 – Fachklassen (Phase 2).

Drei Klassen, keine Vererbung:
    Ein Spendenlauf hat beliebig viele Laeufer: Aggregation (A-04).
    Ein Sponsor kennt genau einen Laeufer: gerichtete Assoziation (A-10).
"""
from datetime import datetime
from datetime import timedelta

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
    return (startnummer * 37 + 2027) % 100
    pass


def startnummer_aus_code(code: str) -> int | None:
    teile = code.split("-")
    if len(teile) != 3 or teile[0] != "TL" or len(teile[1]) != 3 or len(teile[2]) != 2:
        return None
    if not (teile[1].isdigit() and teile[2].isdigit()):
        return None
    nr = int(teile[1])
    return nr if int(teile[2]) == pruefteil(nr) else None


class Laeufer:
    def __init__(self, startnummer: int, vorname: str, klasse: str, betrieb: str) -> None:
        self.__startnummer = startnummer
        self.__vorname = vorname
        self.__klasse = klasse
        self.__betrieb = betrieb
        self.__aufstiege = 0      # A-03
        self.__abstiege = 0
        self.__verworfen = 0

    # Eure Aufgabe: A-01 | lesende Methoden, je Attribut eine
    def get_startnummer(self) -> int:
        return self.__startnummer

    def get_vorname(self) -> str:
        return self.__vorname

    def get_klasse(self) -> str:
        return self.__klasse

    def get_betrieb(self) -> str:
        return self.__betrieb

    def get_aufstiege(self) -> int:
        return self.__aufstiege

    def get_abstiege(self) -> int:
        return self.__abstiege

    def get_verworfen(self) -> int:
        return self.__verworfen

    def set_startnummer(self, startnummer: int) -> None:
        self.__startnummer = startnummer

    def code(self) -> str:
        """Liefert den persönlichen Code, z. B. „TL-017-56“.

        Eure Aufgabe: A-02 | Hilfe: /datenmanagement/datentypen | Hinweis Python: f"{zahl:03d}" füllt auf drei Stellen mit Nullen auf
        """
        return f"TL-{self.__startnummer:03d}-{pruefteil(self.__startnummer):02d}"

    def buche_aufstieg(self) -> None:
        """Zählt einen gültigen Aufstieg. Eure Aufgabe: A-03, A-09"""
        self.__aufstiege += 1

    def buche_abstieg(self) -> None:
        """Zählt einen gültigen Abstieg. Eure Aufgabe: A-03, A-09"""
        self.__abstiege += 1

    def buche_verworfen(self) -> None:
        """Zählt eine verworfene Strecke. Eure Aufgabe: A-03, A-07, A-08"""
        self.__verworfen += 1

    def punkte(self) -> int:
        return (self.__aufstiege + self.__abstiege) * PUNKTE_JE_STRECKE


class Sponsor:
    """Eine Zusage: Ein Sponsor fördert genau einen Läufer. (A-10)"""

    def __init__(self, name: str, betrag_je_10_punkte: float, hoechstbetrag: float, laeufer: Laeufer) -> None:
        # Eure Aufgabe: A-10 | Hilfe: /modellieren/klasse (gerichtete Assoziation: Attribut vom Typ der anderen Klasse)
        self.__name = name
        self.__betrag_je_10_punkte = betrag_je_10_punkte
        self.__hoechstbetrag = hoechstbetrag
        self.__laeufer = laeufer

    def get_name(self) -> str:
        return self.__name

    def get_laeufer(self) -> Laeufer:
        return self.__laeufer

    def spende(self) -> float:
        """Liefert die Spende in Euro, auf Cent gerundet.

        Gezahlt wird je VOLLE 10 Punkte, höchstens der Höchstbetrag.

        Eure Aufgabe: A-10 | Hilfe: /modellieren/pseudocode (DIV), Hinweis Python: // teilt ganzzahlig, % liefert den Rest
        """
        punkte = self.__laeufer.punkte()
        anzahl_10_punkte = punkte // 10
        return round(min(anzahl_10_punkte * self.__betrag_je_10_punkte, self.__hoechstbetrag), 2)


class Spendenlauf:
    """Der Lauf als Ganzes. Er hat Läufer (Aggregation, A-04) und wertet Scans aus (A-06 bis A-09)."""

    def __init__(self, titel: str) -> None:
        self.__titel = titel
        self.__laeufer = []  # Liste von Laeufer-Objekten
        # Eure Aufgabe: A-04 | Hilfe: /modellieren/klasse (Aggregation: Liste von Objekten der Teil-Klasse)

    def get_titel(self) -> str:
        return self.__titel

    def get_laeufer(self) -> list[Laeufer]:
        return self.__laeufer

    def registriere(self, laeufer: Laeufer) -> None:
        """Nimmt einen Läufer auf. Eine doppelte Startnummer löst einen ValueError aus.

        Eure Aufgabe: A-04 | Hilfe: /modellieren/klasse (Aggregation)
        """
        for vorhanden in self.__laeufer:
            if vorhanden.get_startnummer() == laeufer.get_startnummer():
                raise ValueError(f"Startnummer {laeufer.get_startnummer()} schon vergeben")
        self.__laeufer.append(laeufer)

    def finde(self, startnummer: int) -> Laeufer | None:
        """Liefert den Läufer mit dieser Startnummer oder None.

        Eure Aufgabe: A-05 | Hilfe: /modellieren/pseudocode (Suche in einer Liste)
        """
        for laeufer in self.__laeufer:
            if laeufer.get_startnummer() == startnummer:
                return laeufer
        return None

    def werte_scans_aus(self, laeufer: Laeufer, scans: list[tuple[str, datetime]]) -> None:
        """Prüfalgorithmus: wertet alle Scans EINES Läufers aus.

        scans ist eine Liste aus Paaren (station, zeit), die Reihenfolge ist beliebig.
        Das Ergebnis steht danach in den Zählern des Läufers.

        Eure Aufgabe: A-06 bis A-09
        Dieser Algorithmus ist in Phase 1 als Aktivitätsdiagramm UND als Pseudocode modelliert
        (eure Blätter aus Phase 1).
        Hilfe: /modellieren/aktivitaet, /modellieren/pseudocode
        """
        scans.sort(key=lambda scan: scan[1])  # sortiere nach Zeitstempel
        letzte_station = None  # Startpunkt der aktuellen Strecke
        letzte_zeit = None
        for station, zeit in scans:
            if station not in STATIONEN:
                laeufer.buche_verworfen()
            elif letzte_station is None:
                # erster gültiger Scan: nur Startpunkt, noch keine Strecke
                letzte_station, letzte_zeit = station, zeit
            elif station == letzte_station:
                # gleiche Station zweimal hintereinander: keine Strecke.
                # Der spätere Scan gilt für die nächste Strecke weiter (A-07).
                laeufer.buche_verworfen()
                letzte_station, letzte_zeit = station, zeit
            elif zeit - letzte_zeit < timedelta(seconds=MINDESTZEIT_S):
                # zu schnell (nur mit Aufzug möglich)
                laeufer.buche_verworfen()
                letzte_station, letzte_zeit = station, zeit
            else:
                if station == STATION_UNTEN:  # oben -> unten: Abstieg
                    laeufer.buche_abstieg()
                else:                         # unten -> oben: Aufstieg
                    laeufer.buche_aufstieg()
                letzte_station, letzte_zeit = station, zeit

    def punkte_gesamt(self) -> int:
        """Liefert die Summe der Punkte aller Läufer. Eure Aufgabe: A-16"""
        return sum(laeufer.punkte() for laeufer in self.__laeufer)
