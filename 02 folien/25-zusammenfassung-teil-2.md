<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Zusammenfassung, Teil 2

- die Position zurücksetzen mit kafka-consumer-groups.sh, nur wenn kein Consumer der Gruppe läuft: erst --dry-run, dann --execute
- mehrere Exemplare in einer Gruppe teilen sich die Partitionen, jede Partition genau einem; kommt eines dazu oder geht eines, verteilt Kafka neu: Rebalance
- die Kafka-Doku nennt fünf APIs: Producer, Consumer, Admin, Streams, Connect, dazu Share Consumer als Vorschau; confluent-kafka bietet Producer, Consumer und Admin
- die Werkzeuge von Kafka benutzen dieselben APIs mit der Java-Bibliothek; die wichtigen Einstellungen heißen gleich, Voreinstellungen weichen teils ab, etwa die Regel, nach der der Key die Partition bestimmt
- mit der Admin API legt ein Programm Topics an und ändert ihre Einstellungen, wie kafka-topics.sh und kafka-configs.sh
- ein Programm mit Consumer und Producer liest, verarbeitet und schreibt in ein anderes Topic, wie der Filter für die Handy-Klicks

Weiter mit Kapitel 3: Anwendungsfälle

<nav class="nav"><a href="24-zusammenfassung-teil-1.md">&lt; Zurück</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 24 "Zusammenfassung, Teil 2": Vortrag, Reserve und Quellen dort. -->
