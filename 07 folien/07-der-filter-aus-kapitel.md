<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Das Ökosystem von Kafka</p>

# Der Filter aus Kapitel 2 als Streams-Programm

```java
Properties props = new Properties();
props.put(StreamsConfig.APPLICATION_ID_CONFIG, "mobil-filter");
props.put(StreamsConfig.BOOTSTRAP_SERVERS_CONFIG, "localhost:19092");
props.put(StreamsConfig.DEFAULT_KEY_SERDE_CLASS_CONFIG, Serdes.String().getClass());
props.put(StreamsConfig.DEFAULT_VALUE_SERDE_CLASS_CONFIG, Serdes.String().getClass());
props.put(StreamsConfig.PROCESSING_GUARANTEE_CONFIG, StreamsConfig.EXACTLY_ONCE_V2);

StreamsBuilder builder = new StreamsBuilder();
builder.<String, String>stream("klicks-json")
       .filter((key, value) -> geraet(value).equals("mobil"))
       .to("klicks-mobil");

KafkaStreams streams = new KafkaStreams(builder.build(), props);
streams.start();
```

| mobil_filter.py aus Kapitel 2 | Streams-Programm |
|---|---|
| eigene Schleife mit poll | übernimmt die Bibliothek |
| Consumer und Producer selbst angelegt | übernimmt die Bibliothek |
| `if device != "mobil": continue` | `.filter(...)` |
| `producer.produce("klicks-mobil", ...)` | `.to("klicks-mobil")` |
| exactly once nur mit Transaktion von Hand, wie in Kapitel 5 | eine Zeile: processing.guarantee |

<nav class="nav"><a href="06-durchlauf-ein-schema-und.md">&lt; Zurück</a><a href="08-stream-und-tabelle.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel07-skript.md, Folie 6 "Der Filter aus Kapitel 2 als Streams-Programm": Vortrag, Reserve und Quellen dort. -->
