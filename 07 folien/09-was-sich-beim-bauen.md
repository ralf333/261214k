<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Das Ökosystem von Kafka</p>

# Was sich beim Bauen bewährt hat

| Regel | Warum | Im Kurs gesehen |
|---|---|---|
| Topics bewusst anlegen, mit festen Regeln für Namen | ein Tippfehler im Programm legt sonst still ein neues Topic an | Kapitel 1: ein laufender Consumer legt ein gelöschtes Topic wieder an |
| den Key nach dem wählen, was zusammenbleiben muss | nur innerhalb einer Partition gilt die Reihenfolge | Kapitel 3: Bestellnummer als Key, Eingang und Storno in derselben Partition |
| Partitionen für die Zukunft planen | sie begrenzen, wie viele Consumer einer Gruppe arbeiten | Kapitel 2: überzählige Consumer bekommen nichts |
| acks=all und Idempotenz beim Producer ausdrücklich setzen | Grundeinstellungen unterscheiden sich je Bibliothek | Kapitel 5: in Python ist Idempotenz aus, in Java an |
| ein Schema je Topic, bei der Registry angemeldet | Änderungen fallen beim Anmelden auf, nicht im Betrieb | Abschnitt 3 |
| festlegen, was mit unbrauchbaren Messages passiert | sonst bleibt ein Consumer hängen oder verliert sie still | Kapitel 2: mobil_filter.py überspringt sie mit einer Zeile im Terminal |
| mit Doppeltem rechnen | at least once heißt: manches kommt zweimal | Kapitel 5: die Buchhaltung erkennt Doppeltes an der Bestellnummer |

<nav class="nav"><a href="08-stream-und-tabelle.md">&lt; Zurück</a><a href="10-was-sich-im-betrieb.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel07-skript.md, Folie 8 "Was sich beim Bauen bewährt hat": Vortrag, Reserve und Quellen dort. -->
