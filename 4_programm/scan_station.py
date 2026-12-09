"""Treppenlauf 2027 – Scan-Station.   (fertig, nicht ändern)

Mit diesem Werkzeug entsteht eine echte scans.json. Es ersetzt die Beispieldatei aus 3_daten.

Aufruf:
    python scan_station.py EG                       Tastatur oder Handscanner, Station EG
    python scan_station.py OG9 --datei oben.json    eigene Zieldatei
    python scan_station.py EG --kamera              Kamera des Rechners liest die QR-Codes
    python scan_station.py --zusammenfuehren unten.json oben.json scans.json

Tastaturmodus
    Ein USB-Handscanner verhält sich wie eine Tastatur: Er tippt den Code und drückt Enter.
    Ohne Scanner tippt man den Code von der Startkarte ab.
    Die Stationskarten „STATION-EG“ und „STATION-OG9“ schalten die Station um. So lässt sich
    ein ganzer Lauf an EINEM Rechner durchspielen.
    Eine leere Zeile oder „ende“ beendet die Station.

Kameramodus
    Braucht zusätzlich:  pip install opencv-python
    Die Karte vor die Kamera halten. Derselbe Code wird erst nach 5 Sekunden wieder angenommen.
    Die Taste q im Kamerafenster beendet die Station.

Jeder Scan wird sofort gespeichert, als Eintrag {"code": ..., "station": ..., "zeit": ...}.
Geprüft wird hier nichts: Ob ein Code gültig ist, entscheidet erst euer Programm (A-12).
"""
import json
import sys
from datetime import datetime
from pathlib import Path

STATIONEN = ("EG", "OG9")
SPERRZEIT_S = 5


def lade(datei: Path) -> list[dict]:
    if datei.exists():
        return json.loads(datei.read_text(encoding="utf-8"))
    return []


def speichere(datei: Path, scans: list[dict]) -> None:
    datei.write_text(json.dumps(scans, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def buche(datei: Path, code: str, station: str) -> dict:
    """Hängt einen Scan mit der aktuellen Zeit (auf Sekunden genau) an die Datei an."""
    scans = lade(datei)
    scan = {"code": code, "station": station, "zeit": datetime.now().replace(microsecond=0).isoformat()}
    scans.append(scan)
    speichere(datei, scans)
    return scan


def tastatur(datei: Path, station: str) -> None:
    print(f"Station {station} bereit. Zieldatei: {datei}. Leere Zeile oder 'ende' beendet.")
    for zeile in sys.stdin:
        code = zeile.strip()
        if code == "" or code.lower() == "ende":
            break
        if code.startswith("STATION-") and code[8:] in STATIONEN:
            station = code[8:]
            print(f"--- Station ist jetzt {station}")
            continue
        scan = buche(datei, code, station)
        print(f"{scan['zeit'][11:]}  {station:<3}  {code}")
    print(len(lade(datei)), "Scans in", datei)


def kamera(datei: Path, station: str) -> None:
    try:
        import cv2
    except ImportError:
        sys.exit("Für den Kameramodus fehlt eine Bibliothek:  pip install opencv-python")
    bild_quelle = cv2.VideoCapture(0)
    if not bild_quelle.isOpened():
        sys.exit("Keine Kamera gefunden.")
    leser = cv2.QRCodeDetector()
    zuletzt: dict[str, datetime] = {}
    print(f"Station {station} bereit. Taste q im Kamerafenster beendet.")
    while True:
        ok, bild = bild_quelle.read()
        if not ok:
            break
        code, _, _ = leser.detectAndDecode(bild)
        jetzt = datetime.now()
        if code and (code not in zuletzt or (jetzt - zuletzt[code]).total_seconds() >= SPERRZEIT_S):
            zuletzt[code] = jetzt
            if code.startswith("STATION-") and code[8:] in STATIONEN:
                station = code[8:]
                print(f"--- Station ist jetzt {station}")
            else:
                scan = buche(datei, code, station)
                print(f"{scan['zeit'][11:]}  {station:<3}  {code}")
        cv2.imshow(f"Scan-Station ({station}) - q beendet", bild)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    bild_quelle.release()
    cv2.destroyAllWindows()
    print(len(lade(datei)), "Scans in", datei)


def zusammenfuehren(quellen: list[Path], ziel: Path) -> None:
    alle: list[dict] = []
    for quelle in quellen:
        alle += lade(quelle)
    speichere(ziel, alle)
    print(len(alle), "Scans aus", len(quellen), "Dateien in", ziel)


if __name__ == "__main__":
    argumente = sys.argv[1:]
    if argumente[:1] == ["--zusammenfuehren"] and len(argumente) >= 4:
        zusammenfuehren([Path(p) for p in argumente[1:-1]], Path(argumente[-1]))
    elif argumente and argumente[0] in STATIONEN:
        ziel = Path(argumente[argumente.index("--datei") + 1]) if "--datei" in argumente else Path("scans_neu.json")
        if "--kamera" in argumente:
            kamera(ziel, argumente[0])
        else:
            tastatur(ziel, argumente[0])
    else:
        sys.exit(__doc__)
