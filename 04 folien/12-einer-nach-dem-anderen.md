<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Hochverfügbarkeit</p>

# Einer nach dem anderen

1. einen Broker sauber anhalten: Kafka verlegt seine Leader vorher
2. Arbeit am Broker erledigen, etwa Update oder neue Einstellung
3. Broker starten
4. warten, bis keine Partition mehr ein Exemplar vermisst: `--under-replicated-partitions` zeigt nichts mehr
5. erst dann der nächste Broker

Danach: Leader wieder verteilen, automatisch nach spätestens 5 Minuten oder von Hand mit kafka-leader-election.sh.

<nav class="nav"><a href="11-durchlauf-das-programm-gibt.md">&lt; Zurück</a><a href="13-durchlauf-alle-drei-broker.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel04-skript.md, Folie 11 "Einer nach dem anderen": Vortrag, Reserve und Quellen dort. -->
