# Treppenlauf 2027 – euer Projektordner

Die Schülervertretung des Margot-Friedländer-Berufskollegs plant einen Treppenlauf für einen guten Zweck. Ihr baut als Azubiprojekt der ibbtown lab GmbH die Auswertung: Scans einlesen, Strecken prüfen, Punkte und Spenden berechnen, Rangliste ausgeben.

## Was liegt wo?

| Ordner | Inhalt | Wer ändert hier etwas? |
|---|---|---|
| `1_anforderungen` | Der Anforderungskatalog. Er sagt, was das Programm können muss. | niemand |
| `2_modelle` | Vorlagen für eure vier Modelle, dazu das vorgegebene Modell der Datenbank. | ihr, auf Papier oder am Bildschirm |
| `3_daten` | Anmeldungen (CSV), Scans (JSON), Zusagen der Sponsoren (XML) und die leere Datenbank mit ihrem Bauplan `schema.sql`. | nur euer Programm |
| `4_programm` | Das Programmgerüst. Hier schreibt ihr euren Code. | ihr |
| `5_tests` | Tests je Phase und die Kontrollwerte. | niemand |
| `6_werkzeug` | Installation, Scan-Station, Anleitung zur Oberfläche. | niemand |

## Das Programmgerüst in `4_programm`

| Datei | Aufgabe | Phase |
|---|---|---|
| `modell.py` | Die drei Klassen `Laeufer`, `Sponsor`, `Spendenlauf` und der Prüfalgorithmus. | 2 |
| `einlesen.py` | Liest die drei Dateien und lehnt fehlerhafte Einträge ab. | 3 |
| `datenbank.py` | Schreibt in die Datenbank und liest aus ihr. | 3 und 4 |
| `main.py` | Der ganze Ablauf in acht Schritten. | 4 |
| `karten_speisen.py` | Gibt die Daten an den Kartengenerator. | 4 |
| `app.py` | Bindet die Oberfläche an. | 5 |
| `karten_generator.py`, `oberflaeche.py`, `scan_station.py` | Fertig. Ihr nutzt sie, ihr ändert sie nicht. | |

Jede Funktion und jede Methode ist angelegt und beschrieben. Wo `pass` steht, fehlt euer Code. Die Beschreibung nennt die Anforderung (zum Beispiel A-07) und eine Seite, auf der ihr nachlesen könnt.

## So geht ihr vor

1. **Phase 1, verstehen und modellieren:** Katalog lesen, die vier Modelle M-01 bis M-04 zeichnen. Jedes Modell stimmt ihr mit der Lehrkraft ab, bevor ihr programmiert.
2. **Phase 2, Fachklassen:** `modell.py` ausfüllen.
3. **Phase 3, Daten einlesen und speichern:** `einlesen.py` und den ersten Teil von `datenbank.py` ausfüllen.
4. **Phase 4, auswerten und vorführen:** den Rest von `datenbank.py`, `main.py` und `karten_speisen.py` ausfüllen.
5. **Phase 5, Oberfläche anbinden:** `app.py` ausfüllen. Die Anleitung liegt in `6_werkzeug`.

Jede Phase endet mit einem Meilenstein. Sind die Muss-Tests grün, holt ihr bei der Lehrkraft das Vergleichsdokument, vergleicht selbst und arbeitet weiter. Im Katalog steht bei jeder Anforderung eine Stufe: *Muss* gehört zum Meilenstein, *Soll* kommt dazu, wenn die Zeit reicht.

## So testet ihr

Im Ordner `5_tests` gibt es zu den Phasen 2 bis 5 je eine Testdatei. Aufruf im Terminal:

```
cd 5_tests
python pruefe_phase2.py
```

Jede Zeile des Berichts gehört zu einer Anforderung. Ist ein Test offen, steht darunter, was an der Anforderung noch nicht stimmt und wo ihr nachsehen könnt. `python pruefe_alles.py` ruft alle Tests nacheinander auf. Die Tests ändern eure Dateien nicht; sie arbeiten mit einer Kopie der Daten.

Das Programm selbst startet ihr ab Phase 4 im Ordner `4_programm` mit `python main.py`, die Oberfläche in Phase 5 mit `python app.py`.

## Was ihr braucht

Python ab Version 3.10. Bis Phase 3 braucht ihr sonst nichts. Für die Startkarten in Phase 4 kommen zwei Bibliotheken dazu; `6_werkzeug/INSTALLATION.md` erklärt die Installation.

Die ibbtown lab GmbH ist ein erfundenes Modellunternehmen. Alle Namen, Betriebe und Zahlen im Datensatz sind erfunden. Das Material wurde mit KI-Unterstützung erstellt.
