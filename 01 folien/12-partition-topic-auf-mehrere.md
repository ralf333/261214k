<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Partition: Topic auf mehrere Broker

```mermaid
flowchart LR
    subgraph B1[Broker 1]
    P0[Partition 0<br/>0, 1, 2, 3 ...]
    end
    subgraph B2[Broker 2]
    P1[Partition 1<br/>0, 1, 2 ...]
    end
    subgraph B3[Broker 3]
    P2[Partition 2<br/>0, 1, 2, 3, 4 ...]
    end
    B1 ~~~ B2 ~~~ B3
```

Topic klicks mit drei Partitionen

- jede Partition ist ein eigenes Log, mit eigener Nummerierung
- Kafka verteilt die Partitionen eines Topics auf die Broker
- gleicher Key, gleiche Partition
- Reihenfolge gilt innerhalb einer Partition

<nav class="nav"><a href="11-retention-wie-lange-messages.md">&lt; Zurück</a><a href="13-consumer-group-arbeit-teilen.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 11 "Partition: Topic auf mehrere Broker": Vortrag, Reserve und Quellen dort. -->
