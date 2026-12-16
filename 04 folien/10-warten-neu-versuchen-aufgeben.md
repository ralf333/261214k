<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Hochverfügbarkeit</p>

# Warten, neu versuchen, aufgeben

| Einstellung im Producer | Grundeinstellung | Bedeutung |
|---|---|---|
| bootstrap.servers | keine, muss angegeben werden | eine oder mehrere Adressen, unter denen das Programm beim Start nach dem Cluster fragt |
| acks | all | auf welche Exemplare der Leader vor der Bestätigung wartet |
| delivery.timeout.ms | 300000, 5 Minuten | so lange versucht es die Bibliothek, dann meldet sie einen Fehler |

Was eine Anwendung im Zustellbericht bei einem Fehler tun kann:
- den Fehler vermerken und weitermachen
- in eine Datei schreiben und später nachschicken
- anhalten und einen Menschen rufen

<nav class="nav"><a href="09-durchlauf-ein-consumer-stuerzt.md">&lt; Zurück</a><a href="11-durchlauf-das-programm-gibt.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel04-skript.md, Folie 9 "Warten, neu versuchen, aufgeben": Vortrag, Reserve und Quellen dort. -->
