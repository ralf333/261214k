<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Gesamtbild der Kursumgebung

```mermaid
flowchart LR
    A[Ihr Arbeitsplatz<br/>VS Code, Browser] -- SSH --> I
    subgraph I[Ihre Instanz, Linux mit Docker]
        C[Container cli<br/>Werkzeuge von Kafka] --> K[kafka1, kafka2, kafka3<br/>der Cluster]
        U[Kafka UI] --> K
    end
    A -- Browser --> U
```

- drei Broker bilden den Cluster, jeder in einem eigenen Container
- ein Befehl startet die ganze Umgebung
- Sie arbeiten im Container cli mit den Werkzeugen, die Kafka mitliefert

<nav class="nav"><a href="19-typische-einsaetze.md">&lt; Zurück</a><a href="21-was-in-der-kursumgebung.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 19 "Gesamtbild der Kursumgebung": Vortrag, Reserve und Quellen dort. -->
