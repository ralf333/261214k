<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Retention: wie lange Messages bleiben

- Kafka hebt Messages eine eingestellte Zeit lang auf, gelesen oder nicht
- eingestellt je Topic, Default 7 Tage, möglich bis unbegrenzt
- gelöscht wird vorne, die Nummern bleiben: Offset 501 bleibt Offset 501
- was ein Consumer länger braucht, kann er selbst ablegen, in seiner eigenen Form

```mermaid
flowchart LR
    Q[Producer] --> K[Kafka]
    K --> S[Suche: Suchindex]
    K --> A[Analysen: Tabellen über Jahre]
    K --> U[Überwachung: Messreihen]
```

<nav class="nav"><a href="10-offset-wo-jeder-consumer.md">&lt; Zurück</a><a href="12-partition-topic-auf-mehrere.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 10 "Retention: wie lange Messages bleiben": Vortrag, Reserve und Quellen dort. -->
