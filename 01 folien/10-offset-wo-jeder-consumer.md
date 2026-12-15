<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Offset: wo jeder Consumer steht

| Consumer | liest | was passiert |
|---|---|---|
| Spamschutz | laufend, ab Offset 1.204.311 | in Sekunden am neuesten Stand |
| Analysen | einmal am Tag, ab Offset 980.000 | holt alles seit gestern |
| neuer Consumer | je nach Einstellung von vorne oder ab jetzt | alles, was noch da ist, oder nur Neues |
| Consumer nach einem Fehler in der Verarbeitung | ab einem früheren Offset | liest noch einmal |

Offset: die laufende Nummer im Log, ab 0. "Gib mir alles ab Offset 20", ähnlich wie tail -n +20

<nav class="nav"><a href="09-topic-und-log.md">&lt; Zurück</a><a href="11-retention-wie-lange-messages.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 9 "Offset: wo jeder Consumer steht": Vortrag, Reserve und Quellen dort. -->
