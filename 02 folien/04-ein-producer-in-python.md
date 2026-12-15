<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Ein Producer in Python

| Was das Programm tut | im Code |
|---|---|
| einen Producer mit dem Startpunkt anlegen | `Producer(config)` |
| je Message Topic, Key und Value übergeben | `producer.produce("klicks", key=..., value=...)` |
| vor dem Ende warten, bis alles abgeschickt und vom Cluster bestätigt ist | `producer.flush()` |

<nav class="nav"><a href="03-durchlauf-python-verbinden.md">&lt; Zurück</a><a href="05-durchlauf-der-erste-producer.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 3 "Ein Producer in Python": Vortrag, Reserve und Quellen dort. -->
