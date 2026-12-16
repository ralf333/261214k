<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Idempotenz, Exactly Once und At least once</p>

# Erst verarbeiten, dann melden, Doppeltes erkennen

```mermaid
sequenceDiagram
    participant C as Buchhaltung
    participant D as Buchungen
    participant K as Kafka
    K-->>C: Message B-1003, Offset 2
    C->>D: B-1003 schon gebucht? Nein: buchen
    Note over C: Absturz, bevor die Position<br/>gemeldet ist
    Note over C,K: Nach dem Neustart: wieder ab Offset 2
    K-->>C: Message B-1003, Offset 2, noch einmal
    C->>D: B-1003 schon gebucht? Ja: überspringen
    C->>K: Position melden: weiter ab 3
```

| Was | Wie |
|---|---|
| nichts fehlt | Position erst nach der Verarbeitung melden, enable.auto.commit=false |
| Doppeltes schadet nicht | vor dem Buchen nachsehen, ob die Bestellnummer schon gebucht ist |

<nav class="nav"><a href="07-durchlauf-die-klick-anzeige.md">&lt; Zurück</a><a href="09-durchlauf-die-buchhaltung-bucht.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel05-skript.md, Folie 7 "Erst verarbeiten, dann melden, Doppeltes erkennen": Vortrag, Reserve und Quellen dort. -->
