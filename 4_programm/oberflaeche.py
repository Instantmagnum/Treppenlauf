"""Treppenlauf 2027 – Oberfläche im Browser.   (fertig, nicht ändern)

Diese Datei wird nicht geändert. Sie zeigt euren Spendenlauf als Seite im Browser:
Übersicht, Rangliste, eine Seite je Läufer und (als Ausbau) die Wertung je Klasse.

Anbinden in drei Zeilen (Phase 5, siehe ANLEITUNG_OBERFLAECHE.md):

    from oberflaeche import Oberflaeche
    oberflaeche = Oberflaeche(lauf, sponsoren, neu_laden=neu_auswerten)
                                                    # euer Spendenlauf, eure Liste der Sponsoren und die
                                                    # Funktion, die der Knopf „Neu auswerten“ aufruft
    oberflaeche.starte()                            # öffnet den Browser, Strg+C beendet

Die Oberfläche rechnet nichts selbst. Sie ruft nur Methoden auf, die der Anforderungskatalog
von euren Klassen verlangt (A-01 bis A-10). Fehlt eine, nennt die Startprüfung die Anforderung.

Technik: nur die Standardbibliothek (http.server). Die Seiten sind HTML und CSS, ohne Skript.
Der Server ist nur auf diesem Rechner erreichbar (127.0.0.1).
"""
import html
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote

# Was die Oberfläche von euren Klassen braucht: (Methode, Anforderung, wofür)
_BRAUCHT_LAUF = [
    ("get_titel", "A-04", "Titel des Spendenlaufs"),
    ("get_laeufer", "A-04", "Liste aller Läufer"),
    ("finde", "A-05", "Läufer über die Startnummer finden"),
    ("punkte_gesamt", "A-16", "Summe aller Punkte"),
]
_BRAUCHT_LAEUFER = [
    ("get_startnummer", "A-01", "Startnummer"), ("get_vorname", "A-01", "Vorname"),
    ("get_klasse", "A-01", "Klasse"), ("get_betrieb", "A-01", "Betrieb"),
    ("code", "A-02", "Code der Startkarte"),
    ("get_aufstiege", "A-03", "Zahl der Aufstiege"), ("get_abstiege", "A-03", "Zahl der Abstiege"),
    ("get_verworfen", "A-03", "Zahl der verworfenen Strecken"), ("punkte", "A-03", "Punkte"),
]
_BRAUCHT_SPONSOR = [
    ("get_name", "A-10", "Name des Sponsors"), ("get_laeufer", "A-10", "der geförderte Läufer"),
    ("spende", "A-10", "Spende in Euro"),
]

_STIL = """
:root{--grund:#12161b;--flaeche:#1b2128;--rand:#333c47;--text:#eef1f4;--leise:#a4afbb;--gold:#f2c14e;--gruen:#6fcf97;--rot:#ff8a7a;--blau:#7db7ff}
*{box-sizing:border-box}
body{margin:0;background:var(--grund);color:var(--text);font:17px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:inherit}
a:focus-visible,button:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:6px}
header{display:flex;flex-wrap:wrap;gap:8px 28px;align-items:baseline;padding:22px 32px 0}
header h1{margin:0;font-size:1.6rem;letter-spacing:.01em}
nav{display:flex;flex-wrap:wrap;gap:6px}
nav a{text-decoration:none;padding:8px 14px;border-radius:999px;color:var(--leise)}
nav a:hover{color:var(--text);background:var(--flaeche)}
nav a[aria-current=page]{background:var(--gold);color:#1b1400;font-weight:650}
main{padding:22px 32px 40px;max-width:1180px}
h2{font-size:1.15rem;margin:30px 0 12px}
.kacheln{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}
.kachel{background:var(--flaeche);border:1px solid var(--rand);border-radius:14px;padding:18px 20px}
.kachel .wert{font-size:2.3rem;font-weight:750;line-height:1.1;font-variant-numeric:tabular-nums}
.kachel .name{color:var(--leise);font-size:.95rem}
.kachel.gold .wert{color:var(--gold)}
.treppe{display:flex;align-items:flex-end;gap:14px;margin-top:8px}
.stufe{flex:1;background:var(--flaeche);border:1px solid var(--rand);border-radius:14px 14px 0 0;padding:16px;text-align:center;text-decoration:none}
.stufe:hover{border-color:var(--leise)}
.stufe .platz{color:var(--leise);font-size:.9rem}
.stufe .wer{font-size:1.25rem;font-weight:700}
.stufe .pkt{font-variant-numeric:tabular-nums}
.stufe.p1{min-height:190px;border-color:var(--gold)} .stufe.p1 .wer{color:var(--gold)}
.stufe.p2{min-height:150px} .stufe.p3{min-height:120px}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td{padding:10px 12px;text-align:left;border-bottom:1px solid var(--rand)}
th{color:var(--leise);font-weight:600;font-size:.9rem}
td.zahl,th.zahl{text-align:right}
tr:hover td{background:#1f262e}
td a{text-decoration:none;font-weight:600}
td a:hover{text-decoration:underline}
.balken{height:10px;border-radius:5px;background:var(--rand);min-width:120px;overflow:hidden}
.balken span{display:block;height:100%;background:var(--gold);border-radius:5px}
.spalten{display:grid;grid-template-columns:minmax(260px,1fr) minmax(320px,2fr);gap:20px;align-items:start}
@media (max-width:820px){.spalten{grid-template-columns:1fr}header,main{padding-left:18px;padding-right:18px}}
.karte{background:var(--flaeche);border:1px solid var(--rand);border-radius:14px;padding:22px}
.karte .nr{font-size:4rem;font-weight:800;line-height:1;color:var(--gold)}
.karte .wer{font-size:1.5rem;font-weight:700;margin-top:6px}
.karte .code{display:inline-block;margin-top:12px;padding:4px 10px;border:1px solid var(--rand);border-radius:8px;font-family:ui-monospace,Menlo,Consolas,monospace}
.leise{color:var(--leise)}
.hinweis{background:var(--flaeche);border:1px solid var(--rand);border-left:5px solid var(--blau);border-radius:10px;padding:14px 18px;margin-top:18px}
.fehler{border-left-color:var(--rot)}
.knopf{font:inherit;color:var(--text);background:#28303a;border:1px solid var(--rand);border-radius:10px;padding:9px 16px;cursor:pointer;min-height:44px}
.knopf:hover{border-color:var(--leise)}
form{margin:0 0 0 auto}
footer{padding:0 32px 28px;color:var(--leise);font-size:.88rem}
code{font-family:ui-monospace,Menlo,Consolas,monospace;background:#12161b;padding:1px 6px;border-radius:5px}
"""


def _t(wert) -> str:
    """Text sicher in HTML einsetzen."""
    return html.escape(str(wert))


def _euro(betrag: float) -> str:
    return f"{betrag:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"


class Oberflaeche:
    """Zeigt einen Spendenlauf im Browser.

    lauf        euer Spendenlauf-Objekt (nach der Auswertung der Scans)
    sponsoren   eure Liste der Sponsor-Objekte
    neu_laden   (freiwillig) eine Funktion ohne Parameter, die neu einliest und auswertet und
                ein Paar (lauf, sponsoren) zurückgibt. Dann zeigt die Seite den Knopf „Neu auswerten“.
    """

    def __init__(self, lauf, sponsoren, neu_laden=None, port: int = 8027) -> None:
        self._lauf = lauf
        self._sponsoren = list(sponsoren)
        self._neu_laden = neu_laden
        self._port = port

    # ------------------------------------------------------------------ Startprüfung
    def pruefe_anbindung(self) -> list[str]:
        """Nennt je fehlender Methode die Anforderung. Eine leere Liste heißt: alles da."""
        meldungen = []

        def pruefe(objekt, klasse: str, liste) -> None:
            for methode, anforderung, wofuer in liste:
                if not callable(getattr(objekt, methode, None)):
                    meldungen.append(f"{anforderung}: {klasse}.{methode}() fehlt. Die Oberfläche braucht sie für: {wofuer}.")

        pruefe(self._lauf, "Spendenlauf", _BRAUCHT_LAUF)
        if meldungen:
            return meldungen
        laeufer = self._lauf.get_laeufer()
        if not laeufer:
            meldungen.append("A-04: Der Spendenlauf enthält keinen Läufer. Wurde registriere() aufgerufen?")
            return meldungen
        pruefe(laeufer[0], "Laeufer", _BRAUCHT_LAEUFER)
        if self._sponsoren:
            pruefe(self._sponsoren[0], "Sponsor", _BRAUCHT_SPONSOR)
        return meldungen

    # ------------------------------------------------------------------ Daten aus euren Objekten
    def _spende_von(self, laeufer) -> float:
        return round(sum(s.spende() for s in self._sponsoren if s.get_laeufer() is laeufer), 2)

    def _rangliste(self) -> list:
        return sorted(self._lauf.get_laeufer(), key=lambda l: (-l.punkte(), l.get_startnummer()))

    # ------------------------------------------------------------------ Seiten
    def _rahmen(self, aktiv: str, inhalt: str) -> str:
        punkte = [("/", "Übersicht"), ("/rangliste", "Rangliste")]
        if callable(getattr(self._lauf, "klassenwertung", None)):
            punkte.append(("/klassen", "Klassen"))
        nav = "".join(
            f'<a href="{pfad}"{" aria-current=\"page\"" if pfad == aktiv else ""}>{name}</a>' for pfad, name in punkte)
        knopf = ('<form method="post" action="/neu"><button class="knopf" type="submit">Neu auswerten</button></form>'
                 if self._neu_laden else "")
        return (f'<!doctype html><html lang="de"><head><meta charset="utf-8">'
                f'<meta name="viewport" content="width=device-width, initial-scale=1">'
                f'<title>{_t(self._lauf.get_titel())}</title><style>{_STIL}</style></head><body>'
                f'<header><h1>{_t(self._lauf.get_titel())}</h1><nav aria-label="Ansichten">{nav}</nav>{knopf}</header>'
                f'<main>{inhalt}</main>'
                f'<footer>Die ibbtown lab GmbH ist ein erfundenes Modellunternehmen. Alle Personen und Betriebe sind erfunden. '
                f'Die Oberfläche läuft nur auf diesem Rechner.</footer></body></html>')

    def _seite_uebersicht(self) -> str:
        laeufer = self._lauf.get_laeufer()
        gestartet = [l for l in laeufer if l.get_aufstiege() + l.get_abstiege() + l.get_verworfen() > 0]
        strecken = sum(l.get_aufstiege() + l.get_abstiege() for l in laeufer)
        spenden = round(sum(s.spende() for s in self._sponsoren), 2)
        kacheln = [
            ("Punkte", str(self._lauf.punkte_gesamt()), " gold"), ("Spenden", _euro(spenden), " gold"),
            ("Angemeldet", str(len(laeufer)), ""), ("Gestartet", str(len(gestartet)), ""),
            ("Gültige Strecken", str(strecken), ""), ("Stockwerke", str(strecken * 9), ""),
        ]
        teil = '<div class="kacheln">' + "".join(
            f'<div class="kachel{art}"><div class="wert">{_t(wert)}</div><div class="name">{name}</div></div>'
            for name, wert, art in kacheln) + "</div>"
        beste = self._rangliste()[:3]
        if beste:
            folge = [(2, "p2"), (1, "p1"), (3, "p3")]
            stufen = ""
            for platz, art in folge:
                if platz <= len(beste):
                    l = beste[platz - 1]
                    stufen += (f'<a class="stufe {art}" href="/laeufer/{l.get_startnummer()}">'
                               f'<div class="platz">Platz {platz}</div><div class="wer">{_t(l.get_vorname())}</div>'
                               f'<div class="leise">Nr. {l.get_startnummer()}, {_t(l.get_klasse())}</div>'
                               f'<div class="pkt">{l.punkte()} Punkte</div></a>')
            teil += f'<h2>Die ersten drei</h2><div class="treppe">{stufen}</div>'
        return self._rahmen("/", teil)

    def _seite_rangliste(self) -> str:
        rang = self._rangliste()
        hoechst = max((l.punkte() for l in rang), default=0) or 1
        zeilen = ""
        for platz, l in enumerate(rang, start=1):
            anteil = round(100 * l.punkte() / hoechst)
            zeilen += (f'<tr><td class="zahl">{platz}</td><td class="zahl">{l.get_startnummer()}</td>'
                       f'<td><a href="/laeufer/{l.get_startnummer()}">{_t(l.get_vorname())}</a></td><td>{_t(l.get_klasse())}</td>'
                       f'<td class="zahl">{l.punkte()}</td><td><div class="balken" role="img" aria-label="{anteil} Prozent des besten Werts">'
                       f'<span style="width:{anteil}%"></span></div></td><td class="zahl">{_euro(self._spende_von(l))}</td></tr>')
        tabelle = ('<h2>Rangliste</h2><table><thead><tr><th class="zahl">Platz</th><th class="zahl">Nr.</th><th>Vorname</th>'
                   '<th>Klasse</th><th class="zahl">Punkte</th><th></th><th class="zahl">Spende</th></tr></thead>'
                   f'<tbody>{zeilen}</tbody></table>')
        return self._rahmen("/rangliste", tabelle)

    def _seite_laeufer(self, startnummer: int) -> str:
        l = self._lauf.finde(startnummer)
        if l is None:
            return self._rahmen("", f'<div class="hinweis fehler">Die Startnummer {startnummer} ist nicht angemeldet.</div>')
        platz = self._rangliste().index(l) + 1
        karte = (f'<div class="karte"><div class="nr">{l.get_startnummer()}</div><div class="wer">{_t(l.get_vorname())}</div>'
                 f'<div class="leise">{_t(l.get_klasse())}, {_t(l.get_betrieb())}</div><div class="code">{_t(l.code())}</div></div>')
        werte = [("Platz", str(platz), ""), ("Punkte", str(l.punkte()), " gold"), ("Aufstiege", str(l.get_aufstiege()), ""),
                 ("Abstiege", str(l.get_abstiege()), ""), ("Verworfen", str(l.get_verworfen()), ""),
                 ("Spende", _euro(self._spende_von(l)), " gold")]
        kacheln = '<div class="kacheln">' + "".join(
            f'<div class="kachel{art}"><div class="wert">{_t(w)}</div><div class="name">{n}</div></div>' for n, w, art in werte) + "</div>"
        eigene = [s for s in self._sponsoren if s.get_laeufer() is l]
        if eigene:
            zeilen = "".join(f'<tr><td>{_t(s.get_name())}</td><td class="zahl">{_euro(s.spende())}</td></tr>' for s in eigene)
            zusagen = f'<h2>Zusagen</h2><table><thead><tr><th>Sponsor</th><th class="zahl">Spende</th></tr></thead><tbody>{zeilen}</tbody></table>'
        else:
            zusagen = '<h2>Zusagen</h2><p class="leise">Für diese Startnummer liegt keine Zusage vor.</p>'
        return self._rahmen("", f'<div class="spalten">{karte}<div>{kacheln}{zusagen}</div></div>')

    def _seite_klassen(self) -> str:
        # Ausbau: Diese Seite erscheint, sobald euer Spendenlauf die Methode klassenwertung() hat.
        # Erwartet wird eine Liste von Tupeln (klasse, aktive_starter, punkte_im_schnitt, spende_summe).
        zeilen = "".join(
            f'<tr><td>{_t(k)}</td><td class="zahl">{aktiv}</td><td class="zahl">{schnitt:.1f}</td><td class="zahl">{_euro(summe)}</td></tr>'
            for k, aktiv, schnitt, summe in self._lauf.klassenwertung())
        return self._rahmen("/klassen", '<h2>Wertung je Klasse</h2><table><thead><tr><th>Klasse</th><th class="zahl">Aktive Starter</th>'
                            f'<th class="zahl">Punkte im Schnitt</th><th class="zahl">Spenden</th></tr></thead><tbody>{zeilen}</tbody></table>')

    def seite(self, pfad: str) -> str:
        """Liefert die HTML-Seite zu einem Pfad. Geht auch ohne Server, zum Beispiel für einen Test."""
        fehlend = self.pruefe_anbindung()
        if fehlend:
            punkte = "".join(f"<li>{_t(m)}</li>" for m in fehlend)
            return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Anbindung unvollständig</title>'
                    f'<style>{_STIL}</style></head><body><main><h2>Die Oberfläche kann noch nicht starten</h2>'
                    f'<div class="hinweis fehler"><ul>{punkte}</ul></div></main></body></html>')
        pfad = unquote(pfad.split("?")[0])
        if pfad == "/":
            return self._seite_uebersicht()
        if pfad == "/rangliste":
            return self._seite_rangliste()
        if pfad == "/klassen" and callable(getattr(self._lauf, "klassenwertung", None)):
            return self._seite_klassen()
        if pfad.startswith("/laeufer/") and pfad[9:].isdigit():
            return self._seite_laeufer(int(pfad[9:]))
        return self._rahmen("", '<div class="hinweis fehler">Diese Seite gibt es nicht.</div>')

    # ------------------------------------------------------------------ Server
    def starte(self, browser_oeffnen: bool = True) -> None:
        """Startet den Server auf diesem Rechner und öffnet den Browser. Strg+C beendet."""
        for meldung in self.pruefe_anbindung():
            print("Anbindung:", meldung)
        oberflaeche = self

        class Anfrage(BaseHTTPRequestHandler):
            def _sende(self, text: str) -> None:
                daten = text.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(daten)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(daten)

            def do_GET(self) -> None:
                self._sende(oberflaeche.seite(self.path))

            def do_POST(self) -> None:
                if self.path == "/neu" and oberflaeche._neu_laden:
                    oberflaeche._lauf, sponsoren = oberflaeche._neu_laden()
                    oberflaeche._sponsoren = list(sponsoren)
                self.send_response(303)
                self.send_header("Location", "/")
                self.end_headers()

            def log_message(self, *_) -> None:      # keine Zeile je Seitenaufruf
                pass

        server = None
        for port in range(self._port, self._port + 20):
            try:
                server = ThreadingHTTPServer(("127.0.0.1", port), Anfrage)
                break
            except OSError:
                continue
        if server is None:
            raise RuntimeError("Kein freier Port zwischen 8027 und 8046.")
        adresse = f"http://127.0.0.1:{server.server_address[1]}/"
        print("Oberfläche läuft:", adresse, "(Strg+C beendet)")
        if browser_oeffnen:
            webbrowser.open(adresse)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nOberfläche beendet.")
        finally:
            server.server_close()
