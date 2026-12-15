<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Topic und Log

```mermaid
flowchart LR
    P[Producer] --> L["Topic klicks: 0 | 1 | 2 | 3 | 4 | 5 | 6 | ..."]
    L --> A[Spamschutz liest als Nächstes 6]
    L --> B[Analysen liest als Nächstes 2]
```

- ein Topic sammelt üblicherweise die Messages einer Art, zum Beispiel alle Klicks
- Kafka legt jedes Topic als Log ab: neue Messages hinten angehängt
- jede Message hat ihre feste Nummer und wird nicht mehr geändert
- Lesen löscht nichts

<nav class="nav"><a href="08-producer-und-consumer.md">&lt; Zurück</a><a href="10-offset-wo-jeder-consumer.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 8 "Topic und Log": Vortrag, Reserve und Quellen dort. -->
