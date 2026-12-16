<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Hochverfügbarkeit</p>

# Was bei einem Ausfall passiert

```mermaid
flowchart LR
    subgraph vorher[Vorher]
    direction TB
    A1[Partition 2<br/>Leader: Broker 3<br/>Isr: 3, 1, 2]
    end
    subgraph nachher[Broker 3 fällt aus]
    direction TB
    A2[Partition 2<br/>Leader: Broker 1<br/>Isr: 1, 2]
    end
    vorher --> nachher
```

| Was | Wer | Wie lange in der Kursumgebung |
|---|---|---|
| merkt, dass ein Broker fehlt | die Controller | rund 9 Sekunden ohne Lebenszeichen |
| bestimmt neue Leader | die Controller | gleich danach |
| streicht den Broker aus der Liste Isr | die Controller | gleich danach |
| schreibt und liest weiter | Producer und Consumer, mit dem neuen Leader | nach einer kurzen Pause |

<nav class="nav"><a href="01-title.md">&lt; Zurück</a><a href="03-durchlauf-ein-broker-faellt.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel04-skript.md, Folie 1 "Was bei einem Ausfall passiert": Vortrag, Reserve und Quellen dort. -->
