<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Hochverfügbarkeit</p>

# Wie viele Exemplare mindestens

| Einstellung | Wo | in der Kursumgebung | Bedeutung |
|---|---|---|---|
| Replication Factor | je Topic | 3 | so viele Exemplare jeder Partition |
| min.insync.replicas | Cluster oder je Topic | 2 | so viele Exemplare müssen auf aktuellem Stand sein, damit Kafka schreibt |
| acks | beim Producer | all | der Producer wartet auf alle Exemplare in der Liste Isr |

Replication Factor 2, ein Broker fällt aus: Partitionen mit einem Exemplar auf diesem Broker haben 1 Exemplar in der Isr, gefordert sind 2. Dort nimmt Kafka keine Messages mit acks=all mehr an.

<nav class="nav"><a href="03-durchlauf-ein-broker-faellt.md">&lt; Zurück</a><a href="05-durchlauf-ein-topic-mit.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel04-skript.md, Folie 3 "Wie viele Exemplare mindestens": Vortrag, Reserve und Quellen dort. -->
