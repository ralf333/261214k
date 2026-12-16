<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Das Ökosystem von Kafka</p>

# Worker, Connector, Task

```mermaid
flowchart LR
    D1[Datei rein.txt] --> S[Source Connector<br/>FileStreamSource]
    S --> T[Topic zeilen]
    T --> K[Sink Connector<br/>FileStreamSink]
    K --> D2[Datei raus.txt]
    subgraph W[Connect-Dienst, ein Worker]
    S
    K
    end
```

| Begriff | Was es ist |
|---|---|
| Worker | ein laufender Connect-Dienst, ein Java-Programm wie ein Broker |
| Connector | fertige Software für ein System, etwa Dateien oder eine Datenbank, und ihre Einstellungen |
| Task | der Teil, der die Arbeit tut; ein Connector kann sie auf mehrere Tasks aufteilen |
| Converter | wandelt zwischen den Daten des Systems und den Bytes der Message |
| REST-Schnittstelle | über sie legt man Connectors an, sieht ihren Zustand und löscht sie |

<nav class="nav"><a href="02-was-rund-um-kafka.md">&lt; Zurück</a><a href="04-durchlauf-datei-rein-datei.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel07-skript.md, Folie 2 "Worker, Connector, Task": Vortrag, Reserve und Quellen dort. -->
