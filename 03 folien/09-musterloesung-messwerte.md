<link rel="stylesheet" href="../rahmen/theme/slides.css">
<div class="slide light content">

<p class="eyebrow">Anwendungsfälle</p>

# Musterlösung: Messwerte

| Frage | Antwort | weil |
|---|---|---|
| Ereignisse | Messung genommen | jede Messung ist eine Tatsache |
| Message | Server, Zeitpunkt, drei Werte, als JSON, etwa 120 Bytes | eine Messung, ein Ereignis |
| Topics | eines: messwerte | alle Server liefern dieselbe Art Daten |
| Key | der Servername | die Werte eines Servers bleiben in einer Reihenfolge |
| Partitionen | 6 | heute reicht ein Consumer je Gruppe, 6 lässt Reserve für mehr Server und Consumer und verteilt sich auf 3 Broker |
| aufheben | 3 Tage | die Ablage hält die Daten selbst, Kafka überbrückt nur einen Ausfall |
| Consumer Groups | ueberwachung, ablage | beide brauchen alle Messwerte |

<nav class="nav"><a href="08-uebung-messwerte-vieler-server.md">&lt; Zurück</a><a href="10-apache-nifi-datenfluesse-im.md">Weiter &gt;</a></nav>

</div>
<!-- Notes: Skript skript/kapitel03-skript.md, Folie 8 "Musterlösung: Messwerte": Vortrag, Reserve und Quellen dort. -->
