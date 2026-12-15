<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Ein Programm, mehrmals gestartet

- dasselbe Programm mehrmals starten, alle mit derselben group.id: eine Consumer Group
- Kafka teilt die Partitionen auf die laufenden Consumer auf, jede Partition genau einem
- kommt ein Consumer dazu oder geht einer, verteilt Kafka neu: Rebalance
- mehr Consumer als Partitionen: die überzähligen bekommen nichts und warten

<nav class="nav"><a href="17-welche-api-steckt-in.md">&lt; Zurück</a><a href="19-durchlauf-drei-consumer-eine.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 17 "Ein Programm, mehrmals gestartet": Vortrag, Reserve und Quellen dort. -->
