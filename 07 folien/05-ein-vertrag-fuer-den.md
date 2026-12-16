<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Das Ökosystem von Kafka</p>

# Ein Vertrag für den Aufbau der Messages

```mermaid
flowchart LR
    P[Producer] -->|1. Schema anmelden, bekommt Nummer| R[Schema Registry<br/>speichert im Topic _schemas]
    P -->|2. Message: Nummer + Daten| T[Topic klicks-json]
    T --> C[Consumer]
    C -->|3. Schema zur Nummer holen| R
```

| Regel der Registry | Eine neue Fassung ist erlaubt, wenn | Wer zuerst umstellt |
|---|---|---|
| BACKWARD, die Grundeinstellung | Consumer mit der neuen Fassung die alten Messages lesen können | die Consumer |
| FORWARD | Consumer mit der alten Fassung die neuen Messages lesen können | die Producer |
| FULL | beides gilt | egal |
| NONE | immer, ohne Prüfung | offen, die Registry prüft nichts |

<nav class="nav"><a href="04-durchlauf-datei-rein-datei.md">&lt; Zurück</a><a href="06-durchlauf-ein-schema-und.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel07-skript.md, Folie 4 "Ein Vertrag für den Aufbau der Messages": Vortrag, Reserve und Quellen dort. -->
