<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka: Komponenten und Werkzeuge</p>

# Wann etwas anderes besser passt

| Lage | besser geeignet |
|---|---|
| überschaubare Mengen, wenige Abnehmer, Abfragen nach Inhalt | Datenbank |
| Aufgaben verteilen mit Prioritäten, Ablaufzeiten, Weiterleitung nach Regeln | klassische Warteschlange, zum Beispiel RabbitMQ |
| eine Anwendung wartet auf eine Antwort | direkter Aufruf, zum Beispiel über eine Schnittstelle |
| kein Personal für den Betrieb eines Clusters | Datenbank oder Kafka als Mietdienst |

Kafka heißt Betrieb: mehrere Server, Überwachung, Wissen im Team

<nav class="nav"><a href="16-wofuer-kafka-gebaut-ist.md">&lt; Zurück</a><a href="18-heute-verschwimmen-die-grenzen.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel01-skript.md, Folie 16 "Wann etwas anderes besser passt": Vortrag, Reserve und Quellen dort. -->
