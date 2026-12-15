<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Warum alte Werkzeuge nicht passten

| Werkzeug um 2010 | gebaut für | an der Grenze, weil |
|---|---|---|
| gemeinsame Datenbank | den aktuellen Stand speichern, Abfragen beantworten | jeder Abnehmer sucht per Abfrage, was neu ist. Viele Abnehmer, hohe Frequenz: Last auf der Datenbank, die zugleich die Anwendung bedient |
| klassische Nachrichtensysteme (IBM MQ, ActiveMQ, RabbitMQ) | einzelne Messages sicher zustellen | damals nicht für so viele Messages pro Sekunde gebaut. Ein Rückstand bremste das System |
| Log-Sammler (Scribe, Flume) | große Mengen für die spätere Auswertung einsammeln | schrieben in Abständen Dateien an ein festes Ziel. Weitere Abnehmer, die selbst abholen, nicht vorgesehen |

Das Neue an Kafka: ein Nachrichtensystem für die Mengen eines Log-Sammlers, für viele Abnehmer, in Sekunden und im großen Block

<nav class="nav"><a href="04-wer-die-daten-braucht.md">&lt; Zurück</a><a href="06-server-und-clients.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 4 "Warum alte Werkzeuge nicht passten": Vortrag, Reserve und Quellen dort. -->
