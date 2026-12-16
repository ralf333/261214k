<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Monitoring</p>

# Fehler, die niemand meldet

| Was passiert | Was die Programme merken | Was ohne Monitoring folgt |
|---|---|---|
| ein Broker stürzt ab | eine kurze Pause, dann läuft alles weiter | der nächste Ausfall stoppt das Schreiben |
| ein Consumer steht | nichts, der Producer schreibt weiter | nach Ablauf der Retention sind ungelesene Messages gelöscht |
| die Platte eines Brokers läuft voll | bis zuletzt nichts | der Broker stellt die Arbeit ein |

Drei Fragen für den Betrieb:

1. Läuft der Cluster?
2. Kommen die Daten an?
3. Kommen die Leser hinterher?

<nav class="nav"><a href="01-title.md">&lt; Zurück</a><a href="03-vom-broker-zu-prometheus.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel06-skript.md, Folie 1 "Fehler, die niemand meldet": Vortrag, Reserve und Quellen dort. -->
