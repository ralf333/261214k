<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Idempotenz, Exactly Once und At least once</p>

# Eine Transaktion für Message und Position

```mermaid
flowchart LR
    A[klicks-tx] -->|lesen| F[Filter]
    F -->|Handy-Klick schreiben| B[klicks-mobil-tx]
    F -->|Position melden| O[__consumer_offsets]
    subgraph T[eine Transaktion: beides gilt, oder keines]
    B
    O
    end
```

| Wo | Einstellung | Wozu |
|---|---|---|
| Producer im Programm | transactional.id | dieselbe Kennung nach jedem Neustart |
| Consumer im Programm | enable.auto.commit=false | die Position geht in die Transaktion |
| Consumer, der das Ergebnis liest | isolation.level=read_committed | sieht nur, was zu einer abgeschlossenen Transaktion gehört |
| Broker, server.properties | transaction.state.log.replication.factor, transaction.state.log.min.isr | wie sicher Kafka den Stand der Transaktionen speichert |

<nav class="nav"><a href="09-durchlauf-die-buchhaltung-bucht.md">&lt; Zurück</a><a href="11-durchlauf-der-filter-mit.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel05-skript.md, Folie 9 "Eine Transaktion für Message und Position": Vortrag, Reserve und Quellen dort. -->
