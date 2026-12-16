<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Das Ökosystem von Kafka</p>

# Was rund um Kafka dazukommt

| Werkzeug | Aufgabe | Kennen wir schon als | Teil von Apache Kafka? | In der Kursumgebung |
|---|---|---|---|---|
| Kafka Connect | bringt Daten ohne eigenes Programm nach Kafka und heraus | NiFi in Kapitel 3 | ja | Container connect |
| Schema Registry | hält fest, wie die Messages eines Topics aufgebaut sind | das JSON aus Kapitel 2, bisher ohne feste Absprache | nein, von der Firma Confluent | Container schema-registry |
| Kafka Streams | verarbeitet Messages von Topic zu Topic | der Filter aus Kapitel 2 | ja, eine Bibliothek für Java | kein Container, wir lesen Code |

<nav class="nav"><a href="01-title.md">&lt; Zurück</a><a href="03-worker-connector-task.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel07-skript.md, Folie 1 "Was rund um Kafka dazukommt": Vortrag, Reserve und Quellen dort. -->
