<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Monitoring</p>

# Zusammenfassung

- einen Brokerausfall, einen stehenden Leser, eine volllaufende Platte melden die Programme nicht, solange noch Zeit zum Eingreifen ist
- drei Fragen: Läuft der Cluster? Kommen die Daten an? Kommen die Leser hinterher?
- Kafka meldet seine Messwerte über JMX; in der Kursumgebung holt sie Prometheus über den JMX Exporter alle 10 Sekunden ab
- wichtige Werte: ActiveBrokerCount, ActiveControllerCount, UnderReplicatedPartitions, UnderMinIsrPartitionCount, OfflinePartitionsCount, Messages je Sekunde, Platz
- den LAG kennt der Broker nicht als Messwert: kafka-consumer-groups.sh oder Kafka UI; ein Problem ist er, wenn er immer weiter wächst
- Alarm sofort, wenn Daten nicht fließen; nach einigen Minuten, wenn die Reserve fehlt; nach längerer Zeit, wenn etwas langsam schlimmer wird

Weiter mit Kapitel 7: das Ökosystem von Kafka

<nav class="nav"><a href="08-sofort-oder-erst-nach.md">&lt; Zurück</a></nav>

</div>
<!-- Notes: Skript skript/kapitel06-skript.md, Folie 8 "Zusammenfassung": Vortrag, Reserve und Quellen dort. -->
