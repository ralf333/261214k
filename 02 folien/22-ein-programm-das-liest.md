<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Ein Programm, das liest und schreibt

```mermaid
flowchart LR
    A[Topic klicks-json] -- Consumer --> F[mobil_filter.py<br/>nur Klicks vom Handy]
    F -- Producer --> B[Topic klicks-mobil]
```

- ein Programm mit einem Consumer und einem Producer
- es liest jede Message, prüft sie und schreibt die passenden in ein anderes Topic
- Key und Value bleiben gleich, Timestamp und Offset bekommt die Message in klicks-mobil neu
- Anwendungen, die nur Handy-Klicks brauchen, lesen klicks-mobil statt klicks-json

<nav class="nav"><a href="21-durchlauf-topic-per-programm.md">&lt; Zurück</a><a href="23-durchlauf-der-filter.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 21 "Ein Programm, das liest und schreibt": Vortrag, Reserve und Quellen dort. -->
