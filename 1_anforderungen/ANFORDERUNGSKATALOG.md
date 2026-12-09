# Anforderungskatalog Treppenlauf 2027

Jede Anforderung ist im Programmgerüst mit ihrer Nummer markiert.

**Stufen:** *Muss* gehört zum Meilenstein jedes Teams. *Soll* wird erwartet, wenn die Zeit reicht. Die Phase 5 gehört zum Pflichtteil.

## Regelwerk in Kürze

Das Hochhaus hat das Erdgeschoss und 9 Stockwerke. Unten (Station `EG`) und oben (Station `OG9`) wird der persönliche Code gescannt. Eine Strecke hoch oder runter zählt 5 Punkte. Sponsoren zahlen je volle 10 Punkte.

## Phase 1: Verstehen und modellieren

Vier Modelle (M-01 bis M-04), dazu M-05 als Zusatz. Jedes Modell wird mit der Lehrkraft abgestimmt, bevor ihr programmiert. Reihenfolge: erst das Klassendiagramm, dann das Anwendungsfalldiagramm, dann der Prüfalgorithmus.

| Nr. | Stufe | Modell | Hilfsmittel |
|---|---|---|---|
| M-01 | Muss | Anwendungsfalldiagramm zu A-11 bis A-13 und A-16 bis A-20: Der Akteur ist das Organisationsteam. Was kann es mit dem Programm tun? Mindestens eine Einbindung. | `/modellieren/anwendungsfall` |
| M-02 | Muss | Klassendiagramm mit den drei Klassen `Laeufer`, `Sponsor` und `Spendenlauf`: Attribute, Methoden, Beziehungen mit Multiplizität. Keine Vererbung. Die Methodennamen dürft ihr aus `modell.py` übernehmen. | `/modellieren/klasse` |
| M-03 | Muss | Aktivitätsdiagramm des Prüfalgorithmus zu A-06 bis A-09 (Partner A). | `/modellieren/aktivitaet` |
| M-04 | Muss | Pseudocode des Prüfalgorithmus zu A-06 bis A-09 (Partner B). Danach vergleicht ihr beide Fassungen. | `/modellieren/pseudocode` |
| M-05 | Soll | Das vorgegebene ER-Modell der Datenbank lesen und mit `schema.sql` vergleichen: Welche Tabelle gehört zu welcher Klasse, welche zu keiner? | `/modellieren/erm` |

## Phase 2: Fachklassen

| Nr. | Stufe | Anforderung | Ort im Programm |
|---|---|---|---|
| A-01 | Muss | Ein Läufer hat Startnummer (Ganzzahl), Vorname, Klasse und Betrieb. Die Werte sind von außen nur lesbar. | `modell.py` · `Laeufer` |
| A-02 | Muss | Der Code eines Läufers lautet `TL-<Startnummer dreistellig>-<Prüfteil zweistellig>`. Prüfteil = (Startnummer · 37 + 2027) MOD 100. Ein Code mit falschem Prüfteil ist ungültig. | `pruefteil`, `startnummer_aus_code`, `Laeufer.code` |
| A-03 | Muss | Ein Läufer zählt Aufstiege, Abstiege und verworfene Strecken, jeweils ab 0. Punkte = (Aufstiege + Abstiege) · 5. | `Laeufer.buche_…`, `Laeufer.punkte` |
| A-04 | Muss | Der Spendenlauf hat beliebig viele Läufer. Eine Startnummer darf nur einmal vorkommen, sonst wird die Aufnahme mit einem Fehler abgelehnt. | `Spendenlauf.registriere` |
| A-05 | Muss | Der Spendenlauf findet einen Läufer über die Startnummer. Gibt es ihn nicht, ist das Ergebnis leer. | `Spendenlauf.finde` |
| A-06 | Muss | Die Scans eines Läufers werden nach der Zeit geordnet. Je zwei aufeinanderfolgende Scans bilden eine Strecke. | `Spendenlauf.werte_scans_aus` |
| A-07 | Muss | Haben beide Scans dieselbe Station, wird die Strecke verworfen. Der spätere Scan gilt für die nächste Strecke weiter. | `werte_scans_aus` |
| A-08 | Muss | Dauert eine Strecke weniger als 30 Sekunden, wird sie verworfen. Genau 30 Sekunden zählen. Auch hier gilt der spätere Scan für die nächste Strecke weiter. | `werte_scans_aus` |
| A-09 | Muss | Eine gültige Strecke von `EG` nach `OG9` ist ein Aufstieg, von `OG9` nach `EG` ein Abstieg. Jede zählt 5 Punkte. | `werte_scans_aus` |
| A-10 | Muss | Ein Sponsor fördert genau einen Läufer. Spende = (Punkte DIV 10) · Betrag, höchstens der Höchstbetrag, auf Cent gerundet. | `Sponsor.spende` |

## Phase 3: Daten einlesen und speichern

| Nr. | Stufe | Anforderung | Ort im Programm |
|---|---|---|---|
| A-11 | Muss | `teilnehmer.csv` einlesen: Trennzeichen Semikolon, erste Zeile ist die Kopfzeile, Leerzeichen um Werte entfernen. Eine Zeile ohne Startnummer oder mit einer Startnummer, die keine Zahl ist, wird übersprungen und gezählt. | `einlesen.lies_teilnehmer` |
| A-12 | Muss | `scans.json` einlesen: Jeder Scan hat `code`, `station` und `zeit` (ISO 8601). Abgelehnt und gezählt wird ein Scan mit ungültigem Code, mit einer nicht angemeldeten Startnummer oder mit einer anderen Station als `EG` und `OG9`. | `einlesen.lies_scans` |
| A-13 | Muss | `sponsoren.xml` einlesen: Die Startnummer steht als Attribut, Sponsor und Beträge als Unterelemente. Beträge haben ein Dezimalkomma. Eine Zusage für eine nicht angemeldete Startnummer wird abgelehnt und gezählt. | `einlesen.lies_zusagen`, `einlesen.euro` |
| A-14 | Muss | Läufer, gültige Scans und gültige Zusagen stehen danach in der Datenbank `treppenlauf.db`. Werte werden nur über Platzhalter übergeben. | `datenbank.speichere_…` |

## Phase 4: Auswerten und vorführen

| Nr. | Stufe | Anforderung | Ort im Programm |
|---|---|---|---|
| A-15 | Muss | Aus den Zeilen der Datenbank werden Objekte gebildet. Je Läufer steht danach eine Zeile in der Tabelle `ergebnis`. | `datenbank.lade_…`, `speichere_ergebnis`, `main.py` Schritt 4 bis 6 |
| A-16 | Muss | Die Rangliste zeigt Platz, Startnummer, Vorname, Klasse, Punkte und Spende, beste Punktzahl zuerst, bei Gleichstand die kleinere Startnummer. Dazu die Summe der Punkte und der Spenden. | `datenbank.rangliste`, `main.py` Schritt 7 |
| A-17 | Muss | Korrektur: Startnummer 12 gehört in die Klasse ITM1. | `datenbank.aendere_klasse` |
| A-18 | Muss | Korrektur: Die Zusage der Elektrobau Dreyerhoff GmbH für Startnummer 14 ist zurückgezogen und wird gelöscht. | `datenbank.loesche_zusage` |
| A-19 | Muss | Das Ergebnis wird als `ergebnis.json` geschrieben: Lauf, Zahl der Angemeldeten, abgelehnte Datensätze, Summen und Rangliste. | `main.py` Schritt 8 |
| A-20 | Soll | Für jeden Läufer entsteht eine Startkarte. Die Daten kommen aus der Datenbank und werden in der Struktur übergeben, die der Kartengenerator verlangt. | `karten_speisen.py` |

## Phase 5: Oberfläche anbinden

| Nr. | Stufe | Anforderung | Ort im Programm |
|---|---|---|---|
| A-21 | Muss | Der ausgewertete Lauf ist im Browser sichtbar. Die vorgegebene Oberfläche bekommt den Spendenlauf und die Liste der Sponsoren und wird gestartet. Die Startprüfung der Oberfläche meldet keine fehlende Methode. | `app.py` Schritt 3 |
| A-22 | Soll | Der Knopf „Neu auswerten“ liest alle Dateien neu ein. Ein neuer Scan in `scans.json` ist danach in der Rangliste sichtbar. | `app.py` · `neu_auswerten` |

## Randbedingungen

| Nr. | Randbedingung |
|---|---|
| R-01 | Das Programm läuft lokal. Ihr schreibt kein JavaScript; auch die vorgegebene Oberfläche kommt ohne aus. |
| R-02 | Python mit Standardbibliothek. Zusätzlich nur die zwei Bibliotheken des Kartengenerators. |
| R-03 | Gespeichert werden Vorname, Klasse und Betrieb, keine Nachnamen. |
| R-04 | Das Programm liefert bei jedem Lauf mit denselben Dateien dasselbe Ergebnis. |
