# Phase 5: Oberfläche anbinden

**Anforderungen A-21 (Muss) und A-22 (Soll).** Voraussetzung: Die Muss-Tests der Phasen 2 bis 4 sind grün.

Die Datei `oberflaeche.py` ist fertig und wird nicht geändert. Sie enthält die Klasse `Oberflaeche`. Ihr schreibt keine Zeile für das Aussehen. Eure Aufgabe ist, der Oberfläche eure Objekte zu geben.

## Die Idee in einem Bild

```text
eure Klassen                       vorgegeben
Spendenlauf  ─┐
Laeufer       ├─►  Oberflaeche(lauf, sponsoren, neu_laden=neu_auswerten)  ─►  Seite im Browser
Sponsor      ─┘
```

Die Oberfläche fragt eure Objekte: `lauf.get_laeufer()`, `laeufer.punkte()`, `sponsor.spende()`. Sie rechnet nichts selbst. Stimmt eine Zahl auf der Seite nicht, liegt der Fehler in eurer Klasse, nicht in der Oberfläche.

## So geht ihr vor

1. **Rückgabe prüfen.** `fuehre_aus()` in `main.py` gibt drei Dinge zurück: den Spendenlauf, die Liste der Sponsoren und das Ergebnis.
2. **`app.py` öffnen.** Dort stehen drei Schritte als Kommentar.
   - Schritt 1: `fuehre_aus(DATEN, AUSGABE)` aufrufen und die drei Rückgabewerte in drei Namen ablegen.
   - Schritt 2: Spendenlauf und Sponsoren zurückgeben.
   - Schritt 3: ein Objekt der Klasse `Oberflaeche` bilden und `starte()` aufrufen. Die Oberfläche bekommt drei Angaben: `Oberflaeche(lauf, sponsoren, neu_laden=neu_auswerten)`. `neu_laden` ist die Funktion, die der Knopf „Neu auswerten“ aufruft. Übergeben wird der Name der Funktion ohne Klammern; ohne diese Angabe weiß die Oberfläche nicht, wie sie neu einliest.
3. **Starten:** `python app.py`. Der Browser öffnet sich. Strg+C im Terminal beendet die Oberfläche.

Ein Objekt bilden und eine Methode aufrufen kennt ihr aus Phase 2; die Erklärung mit Code steht unter `/modellieren/klasse`.

## Selbst prüfen

| Auf der Seite | Erwartet |
|---|---|
| Übersicht: Punkte | 2050 |
| Übersicht: Spenden | 721,00 € |
| Übersicht: Angemeldet | 24 |
| Platz 1 | Malik, Nr. 13, 200 Punkte |
| Seite von Nr. 13: Spende | 30,00 € |

**A-22 prüfen (Soll):** Nehmt die Karte Nr. 23 oder Nr. 14; beide haben in der Beispieldatei noch keinen Scan. In der Scan-Station zuerst die Liste leeren, dann die vorhandene `scans.json` laden und zwei Scans für die Karte erzeugen (unten, oben, mindestens 30 Sekunden Abstand). Die Datei als `scans.json` in den Datenordner legen und im Browser „Neu auswerten“ wählen. Der Läufer hat jetzt 5 Punkte. Bei jeder anderen Karte kommen 10 Punkte dazu, weil zwischen den alten Scans und den neuen von heute eine weitere Strecke entsteht.

## Wenn die Seite eine Meldung statt der Übersicht zeigt

Die Oberfläche prüft beim Start, ob eure Klassen alles haben. Eine Meldung sieht so aus:

> A-10: Sponsor.spende() fehlt. Die Oberfläche braucht sie für: Spende in Euro.

Vorn steht die Anforderung, dahinter die Methode. Schlagt die Anforderung im Katalog nach und vergleicht den Namen der Methode Buchstabe für Buchstabe.

## Ausbau

Schreibt in `Spendenlauf` die Methode `klassenwertung()`. Sie gibt je Klasse ein Tupel zurück: Klasse, Zahl der aktiven Starter, Punkte im Schnitt der aktiven Starter, Summe der Spenden. Aktiv ist, wer mehr als 0 Punkte hat. Der Schnitt wird auf eine Nachkommastelle gerundet. Sobald es die Methode gibt, zeigt die Oberfläche den Menüpunkt „Klassen“.
