<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Die Message

Zu einem Klick kennt der Webserver: Nutzer 48113, Seite /jobs/1234, Smartphone, 2026-12-14 10:15:02

Daraus baut er die Message:

| Feld | Bedeutung | hier |
|---|---|---|
| Key | eine Angabe, die der Producer als eigenes Feld mitgibt, danach wird entschieden, wo im Cluster die Message liegt | 48113 |
| Value | der Inhalt | Nutzer 48113, Seite /jobs/1234, Smartphone |
| Timestamp | der Zeitpunkt | 2026-12-14 10:15:02 |
| Header (optional) | Zusatzangaben, jeweils Name und Wert | quelle=webserver-07 |

Die Doku sagt Event, Record oder Message. Gemeint ist immer dasselbe.

<nav class="nav"><a href="06-server-und-clients.md">&lt; Zurück</a><a href="08-producer-und-consumer.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 6 "Die Message": Vortrag, Reserve und Quellen dort. -->
