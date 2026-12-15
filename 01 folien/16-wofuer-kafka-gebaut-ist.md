<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Wofür Kafka gebaut ist

| Kafka passt, wenn ... | weil ... |
|---|---|
| viele Anwendungen dieselben Daten brauchen | Lesen löscht nichts. Jede Anwendung bekommt dieselben Messages, unabhängig von den anderen |
| große Mengen laufend anfallen | ein Topic lässt sich in Partitionen auf mehrere Broker verteilen. Mehrere Server teilen sich das Schreiben und Ausliefern |
| Daten später noch einmal verarbeitet werden sollen | Messages bleiben bis zum Ende der Retention im Log, auch wenn sie längst gelesen sind |
| die Reihenfolge je Kunde, Gerät oder Vorgang zählt | Messages mit gleichem Key landen in derselben Partition, und dort bleibt die Reihenfolge erhalten |
| der Ausfall eines Rechners keine Daten kosten soll | jede Partition liegt in mehreren Exemplaren auf mehreren Brokern, die auf verschiedenen Rechnern laufen. Fällt einer aus, sind die Daten auf den anderen noch da |
| viele Systeme Daten miteinander austauschen | jedes System wird einmal an Kafka angeschlossen und tauscht darüber Daten mit allen anderen aus |

<nav class="nav"><a href="15-alles-zusammen-ein-broker.md">&lt; Zurück</a><a href="17-wann-etwas-anderes-besser.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 15 "Wofür Kafka gebaut ist": Vortrag, Reserve und Quellen dort. -->
