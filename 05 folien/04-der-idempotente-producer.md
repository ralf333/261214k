<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Idempotenz, Exactly Once und At least once</p>

# Der idempotente Producer

```mermaid
sequenceDiagram
    participant P as Producer, ID 7
    participant B as Broker, Partition 0
    P->>B: Message, Nummer 0
    B-->>P: Bestätigung
    P->>B: Message, Nummer 1
    B--xP: Bestätigung geht verloren
    P->>B: Message, Nummer 1, noch einmal
    Note over B: Nummer 1 von ID 7 schon da:<br/>nicht noch einmal speichern
    B-->>P: Bestätigung
```

| Wer | Was er sich merkt |
|---|---|
| Producer | seine Producer-ID, für jede Partition die nächste Nummer |
| Broker | für jede Partition und jede Producer-ID die Nummern der letzten 5 Pakete |

Eingeschaltet im Programm: `enable.idempotence=true`

<nav class="nav"><a href="03-wo-etwas-fehlt-oder.md">&lt; Zurück</a><a href="05-durchlauf-ohne-und-mit.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel05-skript.md, Folie 3 "Der idempotente Producer": Vortrag, Reserve und Quellen dort. -->
