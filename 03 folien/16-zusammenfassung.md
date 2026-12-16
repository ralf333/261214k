<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Anwendungsfälle</p>

# Zusammenfassung

- hinter den Einsätzen stehen wenige Muster: Ereignisse melden, Daten einsammeln und verteilen, in Stufen verarbeiten, Änderungen festhalten
- vor dem Bau stehen Fragen: welche Ereignisse, was in einer Message, welche Topics, welcher Key, wie viele Partitionen, wie lange aufheben, welche Gruppen
- der Key bestimmt die Partition: alles zu einer Bestellung in einer Partition, in der Reihenfolge des Schreibens
- NiFi baut Datenflüsse im Browser aus Prozessoren und Verbindungen, die Daten laufen als FlowFiles mit Inhalt und Attributen
- PublishKafka schreibt, ConsumeKafka liest als Consumer Group, beide über einen gemeinsamen Controller Service
- jede Gruppe liest für sich, unabhängig von den anderen: Lager mit NiFi, Buchhaltung mit Python

Weiter mit Kapitel 4: Hochverfügbarkeit

<nav class="nav"><a href="15-durchlauf-bestellungen-ueber-kafka.md">&lt; Zurück</a></nav>

</div>
<!-- Notes: Skript skript/kapitel03-skript.md, Folie 15 "Zusammenfassung": Vortrag, Reserve und Quellen dort. -->
