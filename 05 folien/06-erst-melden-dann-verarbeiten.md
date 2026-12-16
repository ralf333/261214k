<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Idempotenz, Exactly Once und At least once</p>

# Erst melden, dann verarbeiten

```mermaid
sequenceDiagram
    participant C as Consumer
    participant K as Kafka
    C->>K: poll: gib mir die nächste Message
    K-->>C: Message, Offset 2
    C->>K: Position melden: weiter ab 3
    K-->>C: gespeichert
    Note over C: Absturz, bevor die Message<br/>angezeigt ist
    Note over C,K: Nach dem Neustart: weiter ab 3.<br/>Offset 2 wird nie angezeigt.
```

| Einstellung im Programm | Wert | Wozu |
|---|---|---|
| enable.auto.commit | false | die Bibliothek meldet nichts mehr im Hintergrund |
| commit, im Code | direkt nach poll, vor der Verarbeitung | die Position steht schon fest, bevor etwas passiert |

<nav class="nav"><a href="05-durchlauf-ohne-und-mit.md">&lt; Zurück</a><a href="07-durchlauf-die-klick-anzeige.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel05-skript.md, Folie 5 "Erst melden, dann verarbeiten": Vortrag, Reserve und Quellen dort. -->
