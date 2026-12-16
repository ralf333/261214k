<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Hochverfügbarkeit</p>

# Wenn ein Consumer abstürzt

| | Consumer beendet sich sauber | Consumer stürzt ab |
|---|---|---|
| meldet sich ab | ja, mit close() | nein |
| Kafka merkt es | sofort | nach 45 Sekunden ohne Lebenszeichen |
| seine Partitionen | nach wenigen Sekunden an die anderen | 45 Sekunden lang liest sie niemand |
| der Nachfolger beginnt | bei der zuletzt gemeldeten Position | bei der zuletzt gemeldeten Position |
| doppelt gelesen | nichts | was seit der letzten Meldung gelesen war, bis zu 5 Sekunden |

<nav class="nav"><a href="07-durchlauf-zwei-broker-fallen.md">&lt; Zurück</a><a href="09-durchlauf-ein-consumer-stuerzt.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel04-skript.md, Folie 7 "Wenn ein Consumer abstürzt": Vortrag, Reserve und Quellen dort. -->
