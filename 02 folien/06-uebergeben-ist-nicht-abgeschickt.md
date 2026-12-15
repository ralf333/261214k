<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Übergeben ist nicht abgeschickt

```mermaid
flowchart LR
    A[Programm] -- produce --> Q[Warteschlange<br/>der Bibliothek]
    Q -- im Hintergrund, gebündelt --> K[Cluster]
    K -- Bestätigung --> Q
    Q -- Zustellbericht --> A
```

- produce übergibt die Message nur der Bibliothek und kehrt sofort zurück
- die Bibliothek schickt im Hintergrund ab, mehrere Messages gebündelt
- für jede Message kann das Programm später einen Zustellbericht bekommen: angekommen, wo, oder ein Fehler
- flush wartet, bis alles abgeschickt und bestätigt ist

<nav class="nav"><a href="05-durchlauf-der-erste-producer.md">&lt; Zurück</a><a href="07-durchlauf-ohne-und-mit.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 5 "Übergeben ist nicht abgeschickt": Vortrag, Reserve und Quellen dort. -->
