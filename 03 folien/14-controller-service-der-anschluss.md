<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Anwendungsfälle</p>

# Controller Service: der Anschluss an Kafka

- ein Controller Service ist eine Einstellung, die mehrere Prozessoren gemeinsam nutzen
- Kafka3ConnectionService hält die Verbindung zum Cluster: Bootstrap Servers kafka1:9092
- PublishKafka und ConsumeKafka verweisen beide darauf
- ein Controller Service muss eingeschaltet sein, bevor die Prozessoren starten

| | Prozessor | Controller Service |
|---|---|---|
| tut | eine Aufgabe mit jedem FlowFile | stellt etwas bereit, hier die Verbindung |
| auf der Fläche | als Kasten | nicht, nur in der Liste "Controller Services" |
| Zustand | gestartet oder angehalten | eingeschaltet oder ausgeschaltet |

<nav class="nav"><a href="13-zwei-fluesse-rund-um.md">&lt; Zurück</a><a href="15-durchlauf-bestellungen-ueber-kafka.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel03-skript.md, Folie 13 "Controller Service: der Anschluss an Kafka": Vortrag, Reserve und Quellen dort. -->
