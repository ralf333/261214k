<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Hochverfügbarkeit</p>

# Zusammenfassung

- fällt ein Broker aus, bestimmen die Controller neue Leader aus der Liste Isr; Producer und Consumer machen nach einer kurzen Pause weiter
- min.insync.replicas legt fest, wie viele Exemplare auf aktuellem Stand sein müssen, damit Kafka schreibt; bei zwei Exemplaren hält schon ein Ausfall das Schreiben an
- ohne Mehrheit der Controller bleibt alles stehen, wie es war; Lesen geht, Schreiben nicht
- stürzt ein Consumer ab, liegen seine Partitionen 45 Sekunden, dann liest ein anderer, einen Teil doppelt
- die Bibliothek versucht es in der Grundeinstellung bis zu 5 Minuten, dann muss das Programm entscheiden; mehrere Startpunkte angeben
- Wartung: einen Broker nach dem anderen, sauber anhalten, warten bis alles aufgeholt hat, dann Leader verteilen
- übliche Wahl: Replication Factor 3, min.insync.replicas 2, acks all

Weiter mit Kapitel 5: Exactly once und at least once

<nav class="nav"><a href="16-durchlauf-aus-zwei-exemplaren.md">&lt; Zurück</a></nav>

</div>
<!-- Notes: Skript skript/kapitel04-skript.md, Folie 16 "Zusammenfassung": Vortrag, Reserve und Quellen dort. -->
