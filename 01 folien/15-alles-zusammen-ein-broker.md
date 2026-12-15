<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Alles zusammen: ein Broker fällt aus

```mermaid
flowchart LR
    P1[Producer] --> Cluster
    P2[Producer] --> Cluster
    subgraph Cluster
    direction TB
    subgraph B1[Broker 1]
    L0[Partition 0 Leader]
    F1a[Partition 1 Follower]
    end
    subgraph B2[Broker 2]
    L1[Partition 1 Leader]
    F0a[Partition 0 Follower]
    end
    subgraph B3[Broker 3]
    F0b[Partition 0 Follower]
    F1b[Partition 1 Follower]
    end
    L0 -.-> F0a
    L0 -.-> F0b
    L1 -.-> F1a
    L1 -.-> F1b
    end
    Cluster --> G1[Consumer Group A]
    Cluster --> G2[Consumer Group B]
```

Ein Topic mit 2 Partitionen, Replication Factor 3, zwei Consumer Groups. Gestrichelt: Die Follower holen vom Leader. Die Broker sind zugleich Controller.

<nav class="nav"><a href="14-replikation-und-controller.md">&lt; Zurück</a><a href="16-wofuer-kafka-gebaut-ist.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 14 "Alles zusammen: ein Broker fällt aus": Vortrag, Reserve und Quellen dort. -->
