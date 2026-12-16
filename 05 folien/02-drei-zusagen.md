<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Idempotenz, Exactly Once und At least once</p>

# Drei Zusagen

| Zusage | Was passieren kann | Passt, wenn |
|---|---|---|
| at most once, höchstens einmal | eine Message kann fehlen, keine kommt doppelt | eine fehlende Message nicht stört und sich Aufwand gegen Fehlen nicht lohnt, etwa bei einer Klick-Anzeige |
| at least once, mindestens einmal | keine fehlt, eine kann doppelt kommen | nichts fehlen darf und der Empfänger Doppeltes erkennt, etwa die Buchhaltung an der Bestellnummer |
| exactly once, genau einmal | keine fehlt, keine kommt doppelt | ein Programm von Topic zu Topic liest und schreibt, etwa der Filter aus Kapitel 2 |

<nav class="nav"><a href="01-title.md">&lt; Zurück</a><a href="03-wo-etwas-fehlt-oder.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel05-skript.md, Folie 1 "Drei Zusagen": Vortrag, Reserve und Quellen dort. -->
