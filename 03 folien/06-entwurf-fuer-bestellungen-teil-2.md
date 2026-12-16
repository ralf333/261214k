<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Anwendungsfälle</p>

# Entwurf für bestellungen, Teil 2

| Frage | Antwort | weil |
|---|---|---|
| Partitionen | 6 | die größte Gruppe soll mit bis zu 6 Consumern arbeiten können, und 6 verteilt sich gleichmäßig auf 3 Broker |
| aufheben | 14 Tage | die Buchhaltung liest einmal täglich, nach einem langen Ausfall sind die Bestellungen noch da |
| Consumer Groups | lager, versand, buchhaltung | jede Abteilung braucht jede Bestellung |

- Anlegen nach diesem Entwurf: `--partitions 6 --config retention.ms=1209600000`

<nav class="nav"><a href="05-entwurf-fuer-bestellungen-teil-1.md">&lt; Zurück</a><a href="07-durchlauf-bestellungen-anlegen.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel03-skript.md, Folie 5 "Entwurf für bestellungen, Teil 2": Vortrag, Reserve und Quellen dort. -->
