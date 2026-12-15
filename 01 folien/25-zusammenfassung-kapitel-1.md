<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Zusammenfassung Kapitel 1

- Producer schreiben, Consumer lesen, dazwischen ein Cluster aus Brokern
- Messages liegen in Topics, als Log: neue hinten angehängt, Lesen löscht nichts
- jeder Consumer liest ab seinem Offset
- Messages bleiben eine eingestellte Zeit lang, gelesen oder nicht (Retention)
- ein Topic kann in Partitionen geteilt sein, jede ein eigenes Log, gleicher Key landet in derselben Partition
- Consumer Groups teilen sich die Partitionen, jede Gruppe mit eigenen Offsets
- jede Partition liegt so oft vor wie der Replication Factor, üblich 3: ein Leader, die übrigen Follower
- die Kursumgebung: drei Broker, Shell im Container cli, Kafka UI

Weiter mit Kapitel 2: Producer und Consumer in Python

<nav class="nav"><a href="24-durchlauf-grundbegriffe-am-cluster.md">&lt; Zurück</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 24 "Zusammenfassung Kapitel 1": Vortrag, Reserve und Quellen dort. -->
