<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Idempotenz, Exactly Once und At least once</p>

# Wo etwas fehlt oder doppelt kommt

```mermaid
flowchart LR
    P[Producer] -- "1 Senden<br/>Bestätigung" --> B[Broker]
    B -- "2 Lesen<br/>Position melden" --> C[Consumer]
```

| Stelle | Was geschieht | Folge |
|---|---|---|
| 1 Senden | Die Bestätigung geht verloren, der Producer schickt die Message noch einmal | doppelt in Kafka |
| 1 Senden | Der Producer gibt auf, ohne dass die Message angekommen ist | fehlt in Kafka |
| 2 Lesen | Erst die Position gemeldet, dann vor der Verarbeitung abgestürzt | fehlt beim Empfänger |
| 2 Lesen | Erst verarbeitet, dann vor der Meldung abgestürzt | doppelt beim Empfänger |

<nav class="nav"><a href="02-drei-zusagen.md">&lt; Zurück</a><a href="04-der-idempotente-producer.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel05-skript.md, Folie 2 "Wo etwas fehlt oder doppelt kommt": Vortrag, Reserve und Quellen dort. -->
