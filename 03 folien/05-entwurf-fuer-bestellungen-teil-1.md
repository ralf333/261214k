<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Anwendungsfälle</p>

# Entwurf für bestellungen, Teil 1

| Frage | Antwort | weil |
|---|---|---|
| Ereignisse | Bestellung eingegangen, Bestellung storniert | das meldet der Webshop in seinen Dateien |
| Message | eine Zeile als JSON, etwa 120 Bytes | jede Abteilung findet darin, was sie braucht |
| Topics | eines: bestellungen | alle Ereignisse einer Bestellung gehören in eine Reihenfolge |
| Key | die Bestellnummer | Eingang und Storno derselben Bestellung landen in derselben Partition |

```
{"ereignis":"eingegangen","bestellung":"B-1001","kunde":"K-17","artikel":"A-300","menge":2,"betrag":39.80}
```

<nav class="nav"><a href="04-fragen-vor-dem-bau.md">&lt; Zurück</a><a href="06-entwurf-fuer-bestellungen-teil-2.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel03-skript.md, Folie 4 "Entwurf für bestellungen, Teil 1": Vortrag, Reserve und Quellen dort. -->
