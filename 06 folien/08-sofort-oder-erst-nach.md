<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Monitoring</p>

# Sofort oder erst nach einer Weile

| Wann | Bedingung | Warum |
|---|---|---|
| sofort | Partitionen ohne Leader, OfflinePartitionsCount über 0 | diese Partitionen kann niemand lesen oder schreiben |
| sofort | Partitionen unter min.insync.replicas, UnderMinIsrPartitionCount über 0 | Producer mit acks=all können nicht schreiben |
| sofort | Prometheus erreicht einen Broker nicht | der Broker ist vielleicht ausgefallen |
| nach einigen Minuten | aktive Controller, Summe nicht 1 | ohne Controller keine neuen Leader |
| nach einigen Minuten | Partitionen ohne alle Exemplare, UnderReplicatedPartitions über 0 | die Reserve ist verbraucht |
| nach längerer Zeit | der LAG einer Gruppe wächst immer weiter | der Leser holt nicht auf |
| nach längerer Zeit | der freie Platz reicht bei gleicher Rate nur noch kurz | die Platte läuft voll |

<nav class="nav"><a href="07-durchlauf-ein-leser-faellt.md">&lt; Zurück</a><a href="09-zusammenfassung.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel06-skript.md, Folie 7 "Sofort oder erst nach einer Weile": Vortrag, Reserve und Quellen dort. -->
