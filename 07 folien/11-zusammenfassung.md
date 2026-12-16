<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Das Ökosystem von Kafka</p>

# Zusammenfassung

- Kafka Connect bringt Daten ohne eigenes Programm nach Kafka und heraus: Source Connector hinein, Sink Connector heraus, eingerichtet über die REST-Schnittstelle
- die Schema Registry hält fest, wie die Messages eines Topics aufgebaut sind, und lehnt neue Fassungen ab, die nicht passen; sie ist von Confluent, nicht Teil von Apache Kafka
- Kafka Streams ist eine Bibliothek für Java: Lesen, Schreiben, Gruppe und Position übernimmt sie, exactly once ist eine Einstellung; im Cluster erkennt man sie an der application.id
- beim Bauen: Topics bewusst anlegen, Key nach dem wählen, was zusammenbleiben muss, Partitionen planen, acks und Idempotenz ausdrücklich setzen, mit Doppeltem rechnen
- im Betrieb: Broker nacheinander warten und aktualisieren, Platz und LAG überwachen, Replikation ist keine Sicherung

<nav class="nav"><a href="10-was-sich-im-betrieb.md">&lt; Zurück</a></nav>

</div>
<!-- Notes: Skript skript/kapitel07-skript.md, Folie 10 "Zusammenfassung": Vortrag, Reserve und Quellen dort. -->
