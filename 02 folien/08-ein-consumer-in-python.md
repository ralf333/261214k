<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Ein Consumer in Python

| Was das Programm tut | im Code |
|---|---|
| einen Consumer mit Startpunkt und Gruppe anlegen | `Consumer(config)` mit `group.id` |
| sagen, welche Topics er lesen soll | `consumer.subscribe(["klicks"])` |
| immer wieder nach der nächsten Message fragen | `consumer.poll(1.0)` in einer Schleife |
| beim Beenden die Gruppe ordentlich verlassen | `consumer.close()` |

<nav class="nav"><a href="07-durchlauf-ohne-und-mit.md">&lt; Zurück</a><a href="09-durchlauf-der-erste-consumer.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 7 "Ein Consumer in Python": Vortrag, Reserve und Quellen dort. -->
