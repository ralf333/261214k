<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Monitoring</p>

# Welcher Wert welche Frage beantwortet

| Frage | Messwert | Normal | Abweichung heißt |
|---|---|---|---|
| Läuft der Cluster? | ActiveBrokerCount | 3 | ein Broker fehlt |
| | ActiveControllerCount | Summe über alle Broker 1 | kein Controller entscheidet, oder zwei halten sich dafür |
| | UnderReplicatedPartitions | 0 | Partitionen haben nicht alle Exemplare, die Reserve ist verbraucht |
| | UnderMinIsrPartitionCount | 0 | Partitionen nehmen keine Messages mit acks=all mehr an |
| | OfflinePartitionsCount | 0 | Partitionen ohne Leader, niemand kann sie lesen oder schreiben |
| | Size je Partition und freier Platz | wächst nur langsam | die Platte läuft voll |
| Kommen die Daten an? | MessagesInPerSec, BytesInPerSec | wie sonst zu dieser Zeit | Producer schreiben nicht, oder viel mehr als sonst |
| | NetworkProcessorAvgIdlePercent | über 0,3 | der Broker ist ausgelastet |
| Kommen die Leser hinterher? | LAG je Gruppe, aus kafka-consumer-groups.sh | bleibt klein oder schwankt | wächst er immer weiter, fällt der Leser zurück |

<nav class="nav"><a href="04-durchlauf-die-messwerte-eines.md">&lt; Zurück</a><a href="06-durchlauf-ein-broker-faellt.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel06-skript.md, Folie 4 "Welcher Wert welche Frage beantwortet": Vortrag, Reserve und Quellen dort. -->
