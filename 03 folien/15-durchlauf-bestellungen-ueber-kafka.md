<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Anwendungsfälle</p>

# Durchlauf: Bestellungen über Kafka

| Teil | Was wir erreichen wollen |
|---|---|
| A | einen Ordner für die Bestelldateien anlegen |
| B | ConsumeKafka liest bestellungen als Gruppe lager, mit dem Controller Service |
| C | PutFile legt jede Message in data/lager ab, der Lager-Fluss läuft |
| D | der Fluss zu Kafka: GetFile, SplitText, EvaluateJsonPath, PublishKafka |
| E | eine Datei mit fünf Bestellereignissen durchschicken |
| F | in Kafka nachsehen, was angekommen ist |
| G | die Buchhaltung liest dieselben Bestellungen mit Python |

<nav class="nav"><a href="14-controller-service-der-anschluss.md">&lt; Zurück</a><a href="16-zusammenfassung.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel03-skript.md, Folie 14 "Durchlauf: Bestellungen über Kafka": Vortrag, Reserve und Quellen dort. -->
