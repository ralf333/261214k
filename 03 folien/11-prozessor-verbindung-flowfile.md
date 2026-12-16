<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Anwendungsfälle</p>

# Prozessor, Verbindung, FlowFile

```mermaid
flowchart LR
    G[Prozessor GetFile] -- success --> Q[(Warteschlange)]
    Q --> P[Prozessor PutFile]
```

| Begriff | was es ist |
|---|---|
| Prozessor | ein Baustein, der eine Aufgabe erledigt: Dateien holen, teilen, ablegen, nach Kafka schreiben |
| FlowFile | ein Stück Daten auf dem Weg: Inhalt und Attribute, etwa der Dateiname |
| Verbindung | führt von einem Prozessor zum nächsten, mit einer Warteschlange darin |
| Beziehung | der Ausgang eines Prozessors, etwa success oder failure |

<nav class="nav"><a href="10-apache-nifi-datenfluesse-im.md">&lt; Zurück</a><a href="12-durchlauf-von-ordner-zu.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel03-skript.md, Folie 10 "Prozessor, Verbindung, FlowFile": Vortrag, Reserve und Quellen dort. -->
