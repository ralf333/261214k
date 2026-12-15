<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Consumer Group: Arbeit teilen

```mermaid
flowchart LR
    T[Topic klicks<br/>Partition 0, 1, 2] --> G1[Consumer Group spamschutz<br/>3 Consumer, je 1 Partition]
    T --> G2[Consumer Group analysen<br/>1 Consumer, alle 3 Partitionen]
```

- ein oder mehrere Consumer bilden eine Gruppe, über denselben Gruppennamen
- jede Partition liest genau ein Consumer der Gruppe
- jede Gruppe liest alles, unabhängig von den anderen Gruppen
- jede Gruppe hat ihre eigenen Offsets, je Partition

<nav class="nav"><a href="12-partition-topic-auf-mehrere.md">&lt; Zurück</a><a href="14-replikation-und-controller.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 12 "Consumer Group: Arbeit teilen": Vortrag, Reserve und Quellen dort. -->
