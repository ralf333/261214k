<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Hochverfügbarkeit</p>

# Wenn das letzte Exemplar ausfällt

| Einstellung | Grundeinstellung | Wenn kein Exemplar auf aktuellem Stand mehr da ist |
|---|---|---|
| unclean.leader.election.enable | false | die Partition bleibt ohne Leader, bis ein Exemplar zurückkommt, das auf aktuellem Stand war |
| unclean.leader.election.enable | true | ein Exemplar, das nicht auf aktuellem Stand ist, wird Leader: Die Partition geht wieder, aber Messages können fehlen |

Elr: Exemplare, die auf aktuellem Stand waren, als Kafka das Schreiben angehalten hat. Sie dürfen bei ihrer Rückkehr Leader werden.

<nav class="nav"><a href="14-drei-einstellungen-die-zusammengehoeren.md">&lt; Zurück</a><a href="16-durchlauf-aus-zwei-exemplaren.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel04-skript.md, Folie 14 "Wenn das letzte Exemplar ausfällt": Vortrag, Reserve und Quellen dort. -->
