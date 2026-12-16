<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Monitoring</p>

# Vom Broker zu Prometheus

```mermaid
flowchart LR
    B[Broker<br/>zählt mit, meldet über JMX] --> E[JMX Exporter<br/>im Broker, Port 7071<br/>Seite /metrics]
    E -->|alle 10 Sekunden abgefragt| P[Prometheus<br/>speichert mit Uhrzeit]
    P --> G[Grafiken und Alarme]
```

| Teil | Eingestellt in | In der Kursumgebung |
|---|---|---|
| JMX Exporter laden | KAFKA_OPTS beim Start des Brokers | compose.yaml, Block x-kafka-env |
| welche Messwerte er weitergibt | Datei mit Regeln | monitoring/jmx-kafka.yml |
| wen Prometheus abfragt, wie oft | prometheus.yml | monitoring/prometheus.yml |

<nav class="nav"><a href="02-fehler-die-niemand-meldet.md">&lt; Zurück</a><a href="04-durchlauf-die-messwerte-eines.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel06-skript.md, Folie 2 "Vom Broker zu Prometheus": Vortrag, Reserve und Quellen dort. -->
