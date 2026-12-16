<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Idempotenz, Exactly Once und At least once</p>

# Exactly once gilt von Kafka bis Kafka

```mermaid
flowchart LR
    W[Webshop<br/>legt Dateien ab] --> N[NiFi]
    N --> K1[bestellungen]
    subgraph EOS[exactly once von Kafka]
    K1 --> F[Programm mit Transaktion]
    F --> K2[anderes Topic]
    end
    K2 --> B[Buchhaltung]
    B --> D[(Datenbank)]
```

| Stelle | Was doppelt kommen kann | Wer davor schützt |
|---|---|---|
| hinein nach Kafka | eine Datei, die zweimal eingelesen wird; eine Bestellung, die nach einem Neustart noch einmal geschickt wird | der Absender, oder ein Erkennungsmerkmal in der Message |
| innerhalb, von Kafka nach Kafka | nichts, für Leser mit read_committed | Transaktionen, Abschnitt 5 |
| hinaus aus Kafka | eine Buchung, eine Datei, eine E-Mail | der Empfänger, wie die Buchhaltung in Abschnitt 4 |

<nav class="nav"><a href="11-durchlauf-der-filter-mit.md">&lt; Zurück</a><a href="13-was-jede-einstellung-kostet.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel05-skript.md, Folie 11 "Exactly once gilt von Kafka bis Kafka": Vortrag, Reserve und Quellen dort. -->
