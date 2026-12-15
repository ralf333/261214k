<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Die Gruppe merkt sich, wo sie steht

- der Consumer meldet regelmäßig, bis wohin seine Gruppe gelesen hat: die Position
- in der Grundeinstellung automatisch, alle 5 Sekunden und beim close
- Kafka speichert die Position im Topic __consumer_offsets, je Gruppe und Partition
- nach einem Neustart liest die Gruppe dort weiter
- hat die Gruppe noch keine Position, entscheidet auto.offset.reset: latest (hinten, Grundeinstellung) oder earliest (vorne)

<nav class="nav"><a href="11-durchlauf-klicks-als-json.md">&lt; Zurück</a><a href="13-durchlauf-weiter-und-von.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 11 "Die Gruppe merkt sich, wo sie steht": Vortrag, Reserve und Quellen dort. -->
