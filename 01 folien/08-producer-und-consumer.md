<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Producer und Consumer

- Producer und Consumer kennen sich nicht, sie sprechen nur mit den Brokern
- der Producer wartet auf die Bestätigung des Brokers, auf keinen Consumer
- jeder Consumer holt ab, wann er will, in seinem eigenen Tempo
- Lesen löscht nichts: jede lesende Anwendung bekommt alle Messages
- ein Programm kann Producer und Consumer zugleich sein

<nav class="nav"><a href="07-die-message.md">&lt; Zurück</a><a href="09-topic-und-log.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 7 "Producer und Consumer": Vortrag, Reserve und Quellen dort. -->
