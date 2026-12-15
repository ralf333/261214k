<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Welche API steckt in welchem Werkzeug

| Was wir benutzt haben | API |
|---|---|
| producer.py, senden_ohne_flush.py, senden_mit_bestaetigung.py, json_producer.py | Producer API |
| consumer.py, consumer_von_anfang.py, json_consumer.py | Consumer API |
| kafka-console-producer.sh | Producer API |
| kafka-console-consumer.sh | Consumer API |
| kafka-topics.sh, kafka-configs.sh, kafka-consumer-groups.sh, kafka-get-offsets.sh | Admin API |

- die Werkzeuge von Kafka sind Java-Programme mit der Java-Bibliothek von Kafka, unsere Programme machen dasselbe mit confluent-kafka
- die wichtigen Begriffe und Einstellungen heißen in Java und Python gleich, einige gibt es nur in einer der beiden Bibliotheken

<nav class="nav"><a href="16-die-apis-von-kafka.md">&lt; Zurück</a><a href="18-ein-programm-mehrmals-gestartet.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 16 "Welche API steckt in welchem Werkzeug": Vortrag, Reserve und Quellen dort. -->
