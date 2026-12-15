<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Server und Clients

```mermaid
flowchart LR
    P[Producer<br/>z. B. Webserver] -- Messages --> K
    subgraph K[Cluster]
    B1[Broker 1]
    B2[Broker 2]
    B3[Broker 3]
    end
    K -- Messages --> C1[Consumer<br/>z. B. Spamschutz]
    K -- Messages --> C2[Consumer<br/>z. B. Analysen]
```

| Teil | Rolle |
|---|---|
| Broker | das Kafka-Programm, eine Pinnwand: nimmt Messages an, speichert sie, gibt sie heraus |
| Cluster | ein oder mehrere Broker, die sich die Arbeit teilen, im Betrieb mehrere, jeder auf einem eigenen Rechner |
| Producer | Programm, das Messages schreibt |
| Consumer | Programm, das Messages liest |
| Message | ein Datenpunkt, den ein Producer an die Broker schickt und Consumer dort abholen |

Begriffe auf Englisch, wie in Doku, Befehlen und Oberflächen

<nav class="nav"><a href="05-warum-alte-werkzeuge-nicht.md">&lt; Zurück</a><a href="07-die-message.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 5 "Server und Clients": Vortrag, Reserve und Quellen dort. -->
