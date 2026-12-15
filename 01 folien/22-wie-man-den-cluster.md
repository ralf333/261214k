<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Wie man den Cluster erreicht

- eine Adresse genügt: der Broker nennt die anderen
- die Angabe heißt "bootstrap server", Startpunkt

| Wer fragt | Adresse von kafka1 |
|---|---|
| ein Werkzeug im Container cli | kafka1:9092 |
| eine Anwendung direkt auf der Instanz, zum Beispiel ein Python-Programm | localhost:19092 |

kafka2: localhost:29092, kafka3: localhost:39092

<nav class="nav"><a href="21-was-in-der-kursumgebung.md">&lt; Zurück</a><a href="23-durchlauf-die-umgebung-starten.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 21 "Wie man den Cluster erreicht": Vortrag, Reserve und Quellen dort. -->
