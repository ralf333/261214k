<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Anwendungsfälle</p>

# Zwei Flüsse rund um bestellungen

```mermaid
flowchart LR
    E[(data/bestellungen-eingang)] --> G[GetFile] --> S[SplitText] --> J[EvaluateJsonPath] --> P[PublishKafka]
    P --> T[(Topic bestellungen)]
    T --> C[ConsumeKafka, Gruppe lager] --> F[PutFile] --> L[(data/lager)]
```

| Prozessor | Aufgabe |
|---|---|
| SplitText | teilt die Datei in Zeilen, jede Zeile wird ein eigenes FlowFile |
| EvaluateJsonPath | liest die Bestellnummer aus der Zeile und legt sie als Attribut ab |
| PublishKafka | schreibt jedes FlowFile als Message nach bestellungen, die Bestellnummer als Key |
| ConsumeKafka | liest bestellungen als Consumer Group lager |

<nav class="nav"><a href="12-durchlauf-von-ordner-zu.md">&lt; Zurück</a><a href="14-controller-service-der-anschluss.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel03-skript.md, Folie 12 "Zwei Flüsse rund um bestellungen": Vortrag, Reserve und Quellen dort. -->
