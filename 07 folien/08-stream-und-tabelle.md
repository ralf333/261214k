<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Das Ökosystem von Kafka</p>

# Stream und Tabelle

```java
builder.<String, String>stream("klicks-json")
       .groupByKey()
       .count()
       .toStream()
       .to("klicks-je-nutzer", Produced.with(Serdes.String(), Serdes.Long()));
```

| | Stream | Tabelle |
|---|---|---|
| enthält | jedes Ereignis | den neuesten Stand je Key |
| Beispiel | jeder einzelne Klick | Zahl der Klicks je Nutzer |
| bei Streams | KStream | KTable |

Was man im Cluster sieht, wenn eine Streams-Anwendung läuft:

| Was | Name |
|---|---|
| Consumer Group | die application.id, etwa mobil-filter |
| Topics für den Zustand | application.id, dann ein Name, dann -changelog |
| Topics zum Umverteilen nach Key | application.id, dann ein Name, dann -repartition |

<nav class="nav"><a href="07-der-filter-aus-kapitel.md">&lt; Zurück</a><a href="09-was-sich-beim-bauen.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel07-skript.md, Folie 7 "Stream und Tabelle": Vortrag, Reserve und Quellen dort. -->
