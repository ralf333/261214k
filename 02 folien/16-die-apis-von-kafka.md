<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Die APIs von Kafka

| API | wofür | in Python mit confluent-kafka | im Kurs |
|---|---|---|---|
| Producer API | Messages in Topics schreiben | ja, `Producer` | Abschnitt 2 und 3 |
| Consumer API | Messages aus Topics lesen, in Consumer Groups | ja, `Consumer` | Abschnitt 4 bis 7 und 9 |
| Admin API | Topics, Broker, Gruppen und Einstellungen verwalten und ansehen | ja, `AdminClient` | mit Werkzeugen seit Kapitel 1, aus Python in Abschnitt 10 |
| Streams API | Daten aus Topics umformen und in andere Topics schreiben | nein, nur als Java-Bibliothek | Kapitel 7 |
| Connect API | Connectoren bauen, die Daten aus anderen Systemen holen oder dorthin bringen | nein, Connectoren schreibt man in Java, sie laufen im Dienst Kafka Connect | Kapitel 7 |
| Share Consumer API (Vorschau) | aus Topics lesen wie aus einer Warteschlange, mit Share Groups | ja, `ShareConsumer`, ebenfalls Vorschau | nur vorgestellt, in Kapitel 1 |

<nav class="nav"><a href="15-durchlauf-klick-archiv-noch.md">&lt; Zurück</a><a href="17-welche-api-steckt-in.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 15 "Die APIs von Kafka": Vortrag, Reserve und Quellen dort. -->
