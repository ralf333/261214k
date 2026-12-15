<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Die Admin API aus Python

| Was das Programm tut | im Code | Werkzeug |
|---|---|---|
| ein Topic anlegen | `admin.create_topics(...)` | kafka-topics.sh --create |
| eine Einstellung eines Topics ändern | `admin.incremental_alter_configs(...)` | kafka-configs.sh --alter |
| Einstellungen eines Topics lesen | `admin.describe_configs(...)` | kafka-configs.sh --describe |

- die Admin API antwortet später, das Programm wartet mit result() auf die Antwort
- ein Programm kann so beim Start seine Topics anlegen und ihre Einstellungen setzen

<nav class="nav"><a href="19-durchlauf-drei-consumer-eine.md">&lt; Zurück</a><a href="21-durchlauf-topic-per-programm.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 19 "Die Admin API aus Python": Vortrag, Reserve und Quellen dort. -->
