# Installation für den Kartengenerator

Das Hauptprogramm `main.py` braucht nur Python. Der Kartengenerator braucht zwei Bibliotheken.

1. Im Projektordner eine virtuelle Umgebung anlegen: `python -m venv .venv`
2. Umgebung einschalten.
   Windows: `.venv\Scripts\activate`
   macOS und Linux: `source .venv/bin/activate`
3. Bibliotheken installieren: `pip install -r 6_werkzeug/requirements.txt`
4. Prüfen: `python -c "import segno, fpdf; print('bereit')"`

Danach im Ordner `4_programm`:

1. `python main.py` füllt die Datenbank und schreibt `ergebnis.json`.
2. `python karten_speisen.py` schreibt `startkarten.pdf`.

`segno` erzeugt den QR-Code, `fpdf2` die PDF-Datei. Beide sind frei nutzbar.

`karten_speisen.py` schreibt zusätzlich `stationskarten.pdf` mit den Karten für unten (EG) und oben (OG9).

# Scan-Station: echte Codes einlesen

`scan_station.py` braucht für den normalen Betrieb nur Python.

1. Startkarten und Stationskarten in Originalgröße drucken und auseinanderschneiden. Auf einem A4-Blatt stehen vier Karten in A6.
2. Station starten: `python scan_station.py EG` oder `python scan_station.py OG9`. Ohne weitere Angabe schreibt das Programm in `scans_neu.json`; mit `--datei name.json` in eine andere Datei.
3. Einlesen:
   - **USB-Handscanner:** anstecken, Karte scannen. Der Scanner tippt den Code und drückt Enter, eine Einrichtung ist nicht nötig.
   - **Tastatur:** Code von der Karte abtippen, Enter.
   - **Webcam:** `pip install opencv-python`, dann `python scan_station.py EG --kamera`. Derselbe Code wird 5 Sekunden lang nicht erneut gezählt.
4. Mit einem Gerät für beide Stationen: Stationskarte scannen (`STATION-EG`, `STATION-OG9`), danach gelten alle Scans für diese Station.
5. Zwei Geräte: `python scan_station.py --zusammenfuehren unten.json oben.json scans_neu.json`
6. Auswerten: Die Datei hat dasselbe Format wie `3_daten/scans.json` und kann an deren Stelle eingelesen werden.

Beenden mit einer leeren Zeile oder dem Wort „ende“, im Kamerafenster mit der Taste q. Gespeichert wird nach jedem Scan.

Ohne Python geht es auch: `6_werkzeug/scan_station.html` liest die Karten im Browser mit der Webcam ein.
