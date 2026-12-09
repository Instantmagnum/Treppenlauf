# Kontrollwerte

Mit diesen Werten vergleicht ihr euer Ergebnis. Die Tests in diesem Ordner prüfen dieselben Werte.

## Phase 2: Handproben an Objekten

| Nr. | Probe | Erwartet | Anforderung |
|---|---|---|---|
| H-1 | Code der Startnummer 17 | `TL-017-56` | A-02 |
| H-2 | Code `TL-017-55` | ungültig | A-02 |
| H-3 | EG 10:00:00, OG9 10:01:40, EG 10:02:50 | 1 Aufstieg, 1 Abstieg, 10 Punkte | A-09 |
| H-4 | dieselben drei Scans in anderer Reihenfolge | dasselbe Ergebnis | A-06 |
| H-5 | EG 10:00:00, EG 10:00:08, OG9 10:01:40 | 5 Punkte, 1 verworfen | A-07 |
| H-6 | EG 10:00:00, OG9 10:00:29, EG 10:00:59 | 0 Aufstiege, 1 Abstieg, 1 verworfen | A-08 |
| H-7 | 35 Punkte, Sponsor 4,50 € je 10 Punkte, Höchstbetrag 40 € | 13,50 € | A-10 |
| H-8 | 35 Punkte, Sponsor 5,00 € je 10 Punkte, Höchstbetrag 10 € | 10,00 € | A-10 |
| H-9 | Startnummer 17 ein zweites Mal aufnehmen | Fehler | A-04 |

## Phase 3: Daten einlesen und speichern

| Wert | Erwartet |
|---|---|
| Zeilen in `laeufer` | 24 |
| übersprungene Zeilen der CSV | 2 |
| abgelehnte Scans | 4 |
| abgelehnte Zusagen | 1 |

## Phase 4: Auswerten und vorführen

| Wert | Erwartet |
|---|---|
| Punkte gesamt | 2050 |
| Spenden gesamt | 721,00 € |
| Platz 1 | Nr. 13, Malik, 200 Punkte (20 Aufstiege, 20 Abstiege), 30,00 € (Höchstbetrag greift) |
| Platz 2 | Nr. 22, Vera, 185 Punkte, 60,00 € |
| Platz 3 | Nr. 8, Hanna, 170 Punkte, 0,00 € |
| nicht gestartet (0 Punkte) | Nr. 14 und Nr. 23 |
| verworfene Strecken | je eine bei Nr. 5, 9, 18 und 20, sonst keine |
| Klasse von Nr. 12 nach der Korrektur | ITM1 |

Die vollständige Rangliste hat die Lehrkraft.
