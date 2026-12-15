<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Replikation und Controller

| Begriff | Bedeutung |
|---|---|
| Replikation | jede Partition wird mehrfach abgelegt, auf verschiedenen Brokern |
| Replication Factor | die Zahl der Exemplare, üblich ist 3 |
| Leader | das Exemplar einer Partition, über das geschrieben und gelesen wird |
| Follower | die übrigen Exemplare, sie holen sich laufend alles vom Leader |
| Controller | verwaltet den Cluster: welche Broker laufen, welche Partition wo liegt, wer Leader ist |

<nav class="nav"><a href="13-consumer-group-arbeit-teilen.md">&lt; Zurück</a><a href="15-alles-zusammen-ein-broker.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 13 "Replikation und Controller": Vortrag, Reserve und Quellen dort. -->
