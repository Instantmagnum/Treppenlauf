# M-04 Pseudocode – Prüfalgorithmus (A-06 bis A-09)

ALGORITHMUS werteScansAus(scans)
      aufstiege = 0
      abstiege = 0
      verworfen = 0
      scans = sortiereNachZeit(scans)
      FÜR i VON 1 BIS LÄNGE(scans) - 1
          start = scans[i - 1]
          ziel = scans[i]
          dauer = sekundenZwischen(start.zeit, ziel.zeit)
          WENN start.station == ziel.station DANN
              verworfen = verworfen + 1
          SONST WENN dauer < 30 DANN
              verworfen = verworfen + 1
          SONST WENN start.station == "EG" DANN
              aufstiege = aufstiege + 1
          SONST
              abstiege = abstiege + 1
          ENDEWENN
      ENDEFÜR
      punkte = (aufstiege + abstiege) * 5
  ENDEALGORITHMUS  (liefert aufstiege, abstiege, verworfen, punkte)


