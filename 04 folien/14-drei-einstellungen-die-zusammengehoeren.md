<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Hochverfügbarkeit</p>

# Drei Einstellungen, die zusammengehören

| Replication Factor | min.insync.replicas | acks | Schreiben nach einem Ausfall | bestätigte Message liegt in mindestens |
|---|---|---|---|---|
| 3 | 2 | all | geht | 2 Exemplaren |
| 3 | 1 | all | geht; nach zwei Ausfällen nur, wenn die Controller noch eine Mehrheit haben | 1 Exemplar |
| 2 | 2 | all | geht nicht für betroffene Partitionen | 2 Exemplaren |
| 2 | 1 | all | geht | 1 Exemplar |
| egal | egal | 1 | geht | 1 Exemplar, dem Leader |

Kursumgebung und übliche Wahl: erste Zeile.

<nav class="nav"><a href="13-durchlauf-alle-drei-broker.md">&lt; Zurück</a><a href="15-wenn-das-letzte-exemplar.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel04-skript.md, Folie 13 "Drei Einstellungen, die zusammengehören": Vortrag, Reserve und Quellen dort. -->
