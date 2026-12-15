<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Kafka API</p>

# Mehrere Angaben in einem Value

- ein Klick hat meist mehr als eine Angabe: Nutzer, Seite, Gerät, Verweildauer
- Kafka speichert den Value, wie er kommt, und macht keine Vorgaben zum Format
- Producer und Consumer müssen sich auf ein Format einigen
- verbreitet und gut lesbar: JSON

```
{"nutzer": "anna", "seite": "jobs", "geraet": "mobil", "sekunden": 12}
```

<nav class="nav"><a href="09-durchlauf-der-erste-consumer.md">&lt; Zurück</a><a href="11-durchlauf-klicks-als-json.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel02-skript.md, Folie 9 "Mehrere Angaben in einem Value": Vortrag, Reserve und Quellen dort. -->
