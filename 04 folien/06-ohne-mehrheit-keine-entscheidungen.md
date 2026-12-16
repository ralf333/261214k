<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Hochverfügbarkeit</p>

# Ohne Mehrheit keine Entscheidungen

| Fällt aus | Controller | Leader und Isr | Schreiben mit acks=all | Lesen |
|---|---|---|---|---|
| 1 von 3 Brokern | 2 von 3, Mehrheit | werden angepasst | geht, nach kurzer Pause | geht |
| 2 von 3 Brokern | 1 von 3, keine Mehrheit | bleiben stehen, wie sie waren | geht nicht | geht, beim verbliebenen Leader |

In der Kursumgebung ist jeder Broker zugleich Controller.

<nav class="nav"><a href="05-durchlauf-ein-topic-mit.md">&lt; Zurück</a><a href="07-durchlauf-zwei-broker-fallen.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel04-skript.md, Folie 5 "Ohne Mehrheit keine Entscheidungen": Vortrag, Reserve und Quellen dort. -->
