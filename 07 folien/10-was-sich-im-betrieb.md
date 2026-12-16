<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Das Ökosystem von Kafka</p>

# Was sich im Betrieb bewährt hat

| Aufgabe | Wie | Im Kurs gesehen |
|---|---|---|
| Broker warten | einen nach dem anderen, sauber anhalten, warten, bis keiner Partition mehr ein Exemplar fehlt | Kapitel 4, Abschnitt 6 |
| Kafka aktualisieren | Broker nacheinander mit der neuen Version starten, danach die Version der Metadaten anheben | |
| Einstellungen | server.properties je Broker gleich bis auf Nummer und Adressen; laufende Änderungen zentral mit kafka-configs.sh | Kapitel 1, Einschub 3 und 4 |
| Platz | Retention je Topic bewusst setzen, freien Platz überwachen | Kapitel 1, Teil J; Kapitel 6 |
| Überwachen | die Messwerte und Alarme aus Kapitel 6 | Kapitel 6 |
| Sicherung | Replikation ist keine Sicherung; eine Kopie in einem zweiten Cluster mit MirrorMaker 2 | Kapitel 4; Abschnitt 1 |
| Überblick | für jedes Topic festhalten: Zweck, Key, Schema, Retention, wer schreibt, wer liest | Abschnitt 5 |

<nav class="nav"><a href="09-was-sich-beim-bauen.md">&lt; Zurück</a><a href="11-zusammenfassung.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel07-skript.md, Folie 9 "Was sich im Betrieb bewährt hat": Vortrag, Reserve und Quellen dort. -->
