<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Idempotenz, Exactly Once und At least once</p>

# Was jede Einstellung kostet

| Einstellung | Was sie kostet | Woher das kommt |
|---|---|---|
| acks=all statt acks=1 | Wartezeit je Message | der Leader antwortet erst, wenn die Follower in der Isr die Message haben |
| enable.idempotence=true | fast nichts | eine Anfrage beim Start für die Producer-ID; in Python zudem höchstens 5 Anfragen gleichzeitig unterwegs, in Java ist das ohnehin die Grundeinstellung |
| Transaktionen | Anfragen je Transaktion, nicht je Message | Anmelden der Partitionen beim Transaction Coordinator, Abschluss, Markierung in jeder Partition |
| read_committed beim Leser | Messages kommen erst nach dem Abschluss | der Leser darf nicht über eine offene Transaktion hinaus lesen |
| commit nach jeder Message | eine Anfrage je Message | jede Meldung geht an den Group Coordinator |

<nav class="nav"><a href="12-exactly-once-gilt-von.md">&lt; Zurück</a><a href="14-durchlauf-messen.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel05-skript.md, Folie 12 "Was jede Einstellung kostet": Vortrag, Reserve und Quellen dort. -->
