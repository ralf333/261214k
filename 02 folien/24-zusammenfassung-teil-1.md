<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Zusammenfassung, Teil 1

- unsere Python-Programme sprechen mit Kafka über die Bibliothek confluent-kafka, auf der Instanz mit dem Startpunkt localhost:19092
- produce übergibt eine Message nur der Bibliothek, sie schickt im Hintergrund gebündelt ab; vor dem Ende wartet das Programm mit flush, sonst können Messages unbemerkt verloren gehen
- gibt das Programm bei produce eine Funktion an, bekommt es je Message einen Zustellbericht: Partition und Offset oder ein Fehler
- ein Consumer gehört zu einer Gruppe, fragt mit poll nach Messages und verlässt die Gruppe mit close
- Kafka prüft das Format des Value nicht; Producer und Consumer müssen sich einigen, im Kurs auf JSON
- der Consumer meldet die Position seiner Gruppe, in der Grundeinstellung automatisch; Kafka speichert sie, nach einem Neustart liest die Gruppe dort weiter
- ohne Position entscheidet auto.offset.reset: latest (hinten, Grundeinstellung) oder earliest (vorne)

<nav class="nav"><a href="23-durchlauf-der-filter.md">&lt; Zurück</a><a href="25-zusammenfassung-teil-2.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 23 "Zusammenfassung, Teil 1": Vortrag, Reserve und Quellen dort. -->
