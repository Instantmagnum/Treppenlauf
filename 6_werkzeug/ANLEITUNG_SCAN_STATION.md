# Scan-Station im Browser

Eine einzige Datei, `scan_station.html`. Sie braucht kein Python, keine Installation und kein Internet. Ihr erzeugt damit eure eigene `scans.json` oder ergänzen eine vorhandene.

## So geht es

1. Startkarten und Stationskarten drucken (die Lehrkraft hat sie, oder ihr erzeugt sie in Phase 4) und **auseinanderschneiden**. Auf einem A4-Blatt stehen vier Karten in A6; im Kamerabild darf nur ein QR-Code zu sehen sein.
2. `scan_station.html` mit Doppelklick im Browser öffnen (Chrome, Edge oder Firefox am PC oder Mac).
3. „Kamera starten“ wählen und den Zugriff erlauben.
4. Station wählen: „EG (unten)“ oder „OG9 (oben)“. Die Stationskarten schalten die Station ebenfalls um.
5. Karte vor die Kamera halten. Ein Ton und ein grüner Rahmen bestätigen den Scan. Derselbe Code wird erst nach 5 Sekunden wieder angenommen.
6. „scans.json speichern“ legt die Datei im Ordner „Downloads“ ab. Sie hat dasselbe Format wie `3_daten/scans.json`.

## Vorhandene Daten erweitern

„Vorhandene Datei ergänzen“ lädt eine `scans.json`. Ihre Einträge stehen dann vorn in der Liste, neue Scans kommen dahinter. Einzelne Einträge lassen sich löschen.

Achtung beim Mischen mit der Beispieldatei: Deren Zeiten liegen am 12.03.2027, neue Scans tragen das heutige Datum und die heutige Uhrzeit. Das Programm ordnet alle Scans eines Läufers nach der Zeit und bildet aus je zwei aufeinanderfolgenden eine Strecke. Hat ein Läufer schon Scans in der Beispieldatei, entsteht deshalb zwischen den alten und den neuen Scans eine zusätzliche Strecke, und er bekommt 10 statt 5 Punkte dazu. Für den Probelauf nehmt ihr die Karte Nr. 23 oder Nr. 14; beide haben in der Beispieldatei keinen Scan.

Vor dem Probelauf die Liste in der Scan-Station leeren, sonst kommen alte Probescans aus dem Speicher des Browsers mit.

## Ohne Kamera

- Code von der Karte abtippen und „Eintragen“ wählen.
- USB-Handscanner anstecken und in das Eingabefeld klicken; der Scanner tippt den Code und bestätigt selbst.
- „Foto einer Karte einlesen“ nimmt ein Bild mit einem einzelnen QR-Code.

## Wenn die Kamera nicht startet

Manche Browser geben die Kamera für eine doppelt geklickte Datei nicht frei (vor allem Safari). Dann im Ordner dieser Datei `python -m http.server 8000` starten und `http://localhost:8000/scan_station.html` öffnen.

## Datenschutz und Technik

Die Seite sendet nichts. Das Kamerabild und die Liste bleiben auf dem Rechner; die Liste liegt im Speicher des Browsers, bis man sie leert. Die QR-Erkennung leistet die eingebettete Bibliothek jsQR 1.4.0 (Apache-Lizenz 2.0, Lizenztext liegt bei). Die Seite ist in JavaScript geschrieben, das ist für die Lernenden aber nur Werkzeug und kein Lerngegenstand.

Geprüft wird beim Scannen nichts: Ob ein Code gültig ist, entscheidet euer Programm (A-12).
