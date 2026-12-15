# Kapitel 1: Kafka: Komponenten und Werkzeuge - Skript

Teil 1: Grundlagen von Kafka. Vortrag mit Folien, ohne Übung.

Aufbau: Jeder Abschnitt "Folie N" entspricht einer Folie. "Auf der Folie" ist der sichtbare Inhalt, "Vortrag" der gesprochene Text.
Grau hinterlegt ist Reserve: Antworten auf Fragen, die kommen können, und Stoff zum weiteren Ausholen.
Blau hinterlegt sind die Quellen, am Ende jeder Folie.

Quellen:
- [Q1] Jay Kreps, Neha Narkhede, Jun Rao (LinkedIn): Kafka: a Distributed Messaging System for Log Processing. NetDB 2011. Der Aufsatz, in dem die Entwickler Kafka vorstellen.
- [Q2] Todd Palino (LinkedIn): Running Kafka At Scale. 20.03.2015. engineering.linkedin.com/kafka/running-kafka-scale
- [Q3] Apache Kafka, Use Cases. kafka.apache.org/uses
- [Q4] Apache Kafka, Introduction. kafka.apache.org/intro (Dokumentation zu Kafka 4.4, Dezember 2026)
- [Q5] Apache Kafka, Design. kafka.apache.org/41/design/design/ (Dokumentation zu Kafka 4.1, der Version der Kursumgebung)
- [Q6] RabbitMQ, Streams und Queues. rabbitmq.com/docs/streams, rabbitmq.com/docs/queues (Dokumentation zu RabbitMQ 4.4, Dezember 2026)

---

## 1. Was Kafka ist und wofür es gebaut wurde

## Folie 1: Was ist Kafka?

### Auf der Folie

Ein System, über das Anwendungen Daten austauschen

- Anwendungen schreiben laufend Daten hinein
- Kafka speichert sie der Reihe nach und hebt sie eine Zeit lang auf
- viele andere Anwendungen lesen sie, jede in ihrem Tempo
- verteilt auf mehrere Server

Entwickelt bei LinkedIn, 2011 an die Apache Software Foundation übergeben, freie Software

### Vortrag

**Was ist Kafka?** Kurz gesagt: ein System, über das Anwendungen Daten austauschen.
**Anwendungen schreiben** laufend Daten hinein.
**Kafka speichert** sie der Reihe nach und hebt sie eine Zeit lang auf.
Andere **Anwendungen lesen** sie, viele gleichzeitig, jede in ihrem eigenen Tempo.
Das Ganze läuft **verteilt** auf mehreren Servern.
Entwickelt hat Kafka **LinkedIn**, um 2010.
**2011** hat LinkedIn es an die **Apache Software Foundation** übergeben, seitdem ist es freie Software.

**Wozu** hat LinkedIn so ein System gebraucht?

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Anfang 2011 von LinkedIn als freie Software veröffentlicht, am 04.07.2011 in den Apache Incubator aufgenommen, am 23.10.2012 eigenständiges Apache-Projekt (incubator.apache.org/projects/kafka.html, en.wikipedia.org/wiki/Apache_Kafka). Entwickelt um 2010: [Q1] erschien im Juni 2011 und nennt Kafka zu diesem Zeitpunkt seit über sechs Monaten im Betrieb. Die Projektseite kafka.apache.org beschreibt Kafka als "open-source distributed event streaming platform". Der Begriff kommt bei den Grundbegriffen dieses Kapitels.

</div>

## Folie 2: Daten, die laufend entstehen

### Auf der Folie

LinkedIn, um 2010. Zwei Arten von Daten entstehen ohne Pause:

| Art | Beispiele |
|---|---|
| Nutzungsdaten | Anmeldungen, Seitenaufrufe, Klicks, Likes, Kommentare, Teilen, Suchanfragen |
| Betriebsdaten | Antwortzeiten, Fehler, Auslastung von Prozessor, Speicher, Netz und Platte jedes Servers |

Jede Handlung, jede Messung erzeugt Datenpunkte. Ein Seitenaufruf: Dutzende.

2011: knapp 1 Milliarde Datenpunkte pro Tag. 2015: über 800 Milliarden pro Tag.

### Vortrag

Bei LinkedIn fallen ständig Daten an.
Zum einen **Nutzungsdaten**: jede Anmeldung, jeder Klick, jedes Like, jeder Kommentar, jedes Teilen, jede Suche erzeugt Datenpunkte.
Zum anderen **Betriebsdaten**: Jeder Server meldet laufend Antwortzeiten, Fehler, Auslastung.

Das läuft **ohne Pause**, auf vielen Servern gleichzeitig.
Ein einziger Seitenaufruf erzeugt **Dutzende Datenpunkte**.

**2011** waren das knapp eine Milliarde am Tag.
**2015** über 800 Milliarden, in der Spitze 13 Millionen pro Sekunde.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und die Beiträge und Nachrichten zwischen Nutzern?**
Als Nutzungsdaten zählen die Handlungen: jemand hat gepostet, kommentiert, geteilt. Wo LinkedIn den Inhalt der Beiträge und Nachrichten speichert, ist hier nicht Thema.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Arten der Daten und die Aufzählung der Handlungen: [Q1], Abschnitt 1. Dutzende Datenpunkte je Seitenaufruf: [Q1], Abschnitt 1 ("dozens of items on each page"). Knapp eine Milliarde pro Tag ("close to a billion messages per day"): [Q1], Abschnitt 4. 800 Milliarden pro Tag, 175 Terabyte, Spitze 13 Millionen pro Sekunde: [Q2]. Zum Inhalt von Beiträgen und Nachrichten sagt [Q1] nichts.

</div>

## Folie 3: Wer die Daten braucht

### Auf der Folie

| Gebraucht in | Wofür | Wann |
|---|---|---|
| Suche | Treffer danach ordnen, was andere angeklickt haben | in Sekunden |
| Empfehlungen | "Das könnte Sie auch interessieren" | in Sekunden |
| Werbung | passende Anzeigen auswählen, abrechnen | in Sekunden |
| Schutz vor Missbrauch | Spam und automatisches Abgreifen von Daten erkennen | in Sekunden |
| Überwachung | Alarm bei Fehlern und Überlast | in Sekunden |
| Berichte und Analysen | Nutzung und Wachstum über Wochen und Monate auswerten | in großen Blöcken, zum Beispiel stündlich oder täglich |

Dieselben Daten, viele Abnehmer, sehr unterschiedliches Tempo

### Vortrag

Und diese Daten wollen **viele**.

Die **Suche** findet Profile, Beiträge, Stellen. Welche Treffer oben stehen, hängt auch davon ab, was andere angeklickt haben.
Die **Empfehlungen**, die **Werbung**, der **Spamschutz**, die **Überwachung**: alle brauchen dieselben Datenpunkte.
Und zwar schnell, das Ziel waren **wenige Sekunden**.
Je früher ein Spammer erkannt wird, desto weniger richtet er an.

Dazu kommen **Berichte und Analysen**: "Wie entwickelt sich die Nutzung über Wochen und Monate?"
Die haben es nicht eilig, die holen sich die Daten stündlich oder täglich **im großen Block**.

Und die Abnehmer **erzeugen selbst wieder Datenpunkte**: "Ist jemand der Empfehlung gefolgt?" "Wurde die Anzeige angeklickt?"

Also: dieselben Daten, viele Abnehmer, ganz unterschiedliches Tempo.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und Monats- oder Jahresberichte?**
Die rechnen auf dem, was stündlich oder täglich in die Analysesysteme geholt wurde. Kafka selbst hebt die Daten nur eine eingestellte Zeit lang auf. Der Default ist 7 Tage, einstellbar von wenigen Stunden bis unbegrenzt. Wie das genau funktioniert, kommt im nächsten Abschnitt.

**Dann liegen die Daten ja mehrfach an verschiedenen Stellen?**
Ja, und das ist so gewollt. Jeder Abnehmer legt sich die Daten in der Form ab, die er braucht: die Suche als Suchindex, die Analysen als Tabellen über Jahre, die Überwachung als Messreihen. Kafka ist die Durchgangsstation, über die alle dieselben Daten bekommen.

**Wo laufen die Analysen?**
In einem Data Warehouse (leseoptimierte Datenbank für Auswertungen) und in Hadoop (ein Analysesystem).

**Zum Ausholen:** Eine Anwendung kann bei Kafka zugleich lesen und schreiben, also Daten lesen und daraus neue erzeugen. Das kommt in Kapitel 2 wieder.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Suche, Empfehlungen, Werbung, Schutz vor Missbrauch: [Q1], Abschnitt 1. "delays of no more than a few seconds" zusätzlich zur Auswertung: [Q1], Abschnitt 1. Überwachung und Alarme, Hadoop als Abnehmer, Nutzung und Wachstum messen: [Q2]. Retention: Voreinstellung log.retention.hours = 168, also 7 Tage, in der Konfigurationsreferenz der Kafka-Dokumentation (kafka.apache.org/documentation, Broker Configs). Der Wert -1 bei retention.ms bedeutet keine zeitliche Grenze.

</div>

## Folie 4: Warum alte Werkzeuge nicht passten

### Auf der Folie

| Werkzeug um 2010 | gebaut für | an der Grenze, weil |
|---|---|---|
| gemeinsame Datenbank | den aktuellen Stand speichern, Abfragen beantworten | jeder Abnehmer sucht per Abfrage, was neu ist. Viele Abnehmer, hohe Frequenz: Last auf der Datenbank, die zugleich die Anwendung bedient |
| klassische Nachrichtensysteme (IBM MQ, ActiveMQ, RabbitMQ) | einzelne Messages sicher zustellen | damals nicht für so viele Messages pro Sekunde gebaut. Ein Rückstand bremste das System |
| Log-Sammler (Scribe, Flume) | große Mengen für die spätere Auswertung einsammeln | schrieben in Abständen Dateien an ein festes Ziel. Weitere Abnehmer, die selbst abholen, nicht vorgesehen |

Das Neue an Kafka: ein Nachrichtensystem für die Mengen eines Log-Sammlers, für viele Abnehmer, in Sekunden und im großen Block

### Vortrag

Gab es **damals** dafür **nichts Fertiges**?
Drei Wege lagen nahe, an diesen Mengen kamen alle an ihre Grenze.

Der naheliegendste: eine **gemeinsame Datenbank**, auf die alle zugreifen.
Eine Datenbank hält den **aktuellen Stand** und beantwortet Abfragen.
Hier sollen aber neue Datenpunkte in Sekunden bei vielen Abnehmern ankommen.
Dann sucht jeder Abnehmer immer wieder per Abfrage: **Was ist neu** seit dem letzten Mal?
Viele Abnehmer, hohe Frequenz, und das auf der Datenbank, die zugleich die Anwendung bedient.
Da kommt eine Datenbank an ihre Grenzen.

Dann **klassische Nachrichtensysteme** wie IBM MQ, ActiveMQ oder RabbitMQ, es gibt sie seit den **90ern**.
Das Prinzip: Eine Anwendung gibt eine Nachricht ab, englisch **Message**, und das System stellt sie einer anderen zu.
Diese Systeme waren darauf gebaut, **jede einzelne Message sicher** zuzustellen.
Bei LinkedIn wäre **jeder Datenpunkt eine Message** gewesen.
Auf **so viele Messages pro Sekunde** waren diese Systeme damals nicht ausgelegt.
Außerdem erwarteten sie, dass jede Message **gleich abgeholt** wird.
Ein Abnehmer, der nur einmal am Tag abholt, hinterließ einen **Rückstand**, und der bremste das System.

Und **Log-Sammler** wie Scribe oder Flume.
Die schafften die Mengen.
Sie sammelten die Daten aber ein und schrieben sie **in Abständen als Dateien** an ein **festes Ziel**, meist ins Analysesystem.
Ein Abnehmer kam also erst an die Daten, wenn die nächste Datei fertig war.
Weitere Abnehmer, die selbst abholen, waren nicht vorgesehen.

Das **Neue an Kafka** war also ein Nachrichtensystem, das mit **Mengen wie ein Log-Sammler** umgehen konnte.
Und das **viele Abnehmer** bediente, in Sekunden genauso wie im großen Block.
Wie sieht dieser Aufbau aus?

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Geht das nicht doch mit einer Datenbank?**
Bei kleineren Mengen und wenigen Abnehmern ja, und dann ist sie oft die einfachere Lösung. Wann Kafka sich lohnt und wann nicht, kommt am Ende dieses Teils.

**Muss bei Kafka nicht auch jeder Abnehmer abholen?**
Ja, auch bei Kafka holen die Abnehmer ab. Der Unterschied liegt darin, was das Nachfragen kostet. Die Datenbank muss jedes Mal suchen, was neu ist. Kafka legt die Daten der Reihe nach ab, und jeder Abnehmer liest einfach ab seiner Stelle weiter, wie mit einem Lesezeichen. Wie das funktioniert, kommt im nächsten Abschnitt.

**Braucht ein kleiner Onlinehändler Kafka?**
In der Regel nicht. Ein paar tausend Bestellungen am Tag bewältigt eine normale Datenbank mühelos. Und es gibt nur wenige Abnehmer, etwa die Module der Shop-Software. Kafka wäre Aufwand ohne Nutzen: Es läuft auf mehreren Servern, die überwacht und gepflegt werden wollen.
Neben der Menge zählt aber die Zahl der Abnehmer. Sollen viele unabhängige Anwendungen auf dieselben Daten reagieren, kann Kafka auch bei kleineren Mengen sinnvoll sein.

**Kann man Kafka Daten anvertrauen, die nicht verloren gehen dürfen?**
Ja, mit der passenden Einstellung. Das ist Thema von Kapitel 4 und 5.

**Ist RabbitMQ also schlechter?**
RabbitMQ und ähnliche Systeme sind für einen anderen Zweck gebaut: einzelne Messages zuverlässig zustellen, meist in kleineren Mengen. Dort ist Kafka laut eigener Dokumentation mit ihnen vergleichbar. Wann welches System passt, kommt am Ende dieses Teils.

**Zum Ausholen:** Warum bremste ein Rückstand das System? Die klassischen Nachrichtensysteme löschten eine Message nach der Zustellung und waren auf eine kurze Warteschlange ausgelegt. Holte ein Abnehmer selten ab, wuchs die Warteschlange stark an, und das System wurde deutlich langsamer.

**Ist das heute noch so?**
Die klassischen Nachrichtensysteme haben sich seitdem weiterentwickelt. Die Folie beschreibt die Lage um 2010, als Kafka entstand. Was die Systeme heute unterscheidet und wann welches passt, kommt am Ende dieses Teils.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Gründe gegen klassische Nachrichtensysteme und gegen Log-Sammler: [Q1], Abschnitt 2 ("Related Work"). Nicht für die Mengen gebaut: Der Standard JMS kann laut [Q1] nicht mehrere Messages in einer Anfrage bündeln, also "a full TCP/IP roundtrip" je Message. Die Systeme ließen sich außerdem schlecht auf mehrere Rechner verteilen. Leistungsabfall: "Their performance degrades significantly if messages are allowed to accumulate". Log-Sammler: Scribe schrieb die gesammelten Daten periodisch nach HDFS (das Dateisystem von Hadoop) oder auf ein NFS-Laufwerk, Yahoos System erzeugte "minute"-Dateien. Die meisten lieferten per "push" an ein Ziel, gebaut für "consuming the log data offline": [Q1], Abschnitt 2. Kafka "combines the benefits of traditional log aggregators and messaging systems": [Q1], Abschnitt 1. Gewöhnlicher Nachrichtenaustausch "often comparatively low-throughput", Kafka dort vergleichbar mit ActiveMQ oder RabbitMQ: [Q3]. IBM MQ erschien 1993 als MQSeries.

Die Zeile zur Datenbank und der Vergleich mit dem Lesezeichen sind eigene Begründung für den Kurs, [Q1] behandelt Datenbanken nicht. Dass Kafka-Abnehmer selbst abholen ("pull"), steht in [Q1], Abschnitt 2 und 3.

Bewusst weggelassen: [Q1] nennt einen weiteren Grund. Die umfangreichen Zustellgarantien der klassischen Systeme seien für Nutzungsdaten unnötig, ein verlorener Seitenaufruf ab und zu sei "certainly not the end of the world". Das gilt nicht für Geschäftsdaten, und Kafka bietet heute selbst starke Zustellgarantien (Kapitel 5).

</div>

---

## 2. Wie Kafka aufgebaut ist

## Folie 5: Server und Clients

### Auf der Folie

```mermaid
flowchart LR
    P[Producer<br/>z. B. Webserver] -- Messages --> K
    subgraph K[Cluster]
    B1[Broker 1]
    B2[Broker 2]
    B3[Broker 3]
    end
    K -- Messages --> C1[Consumer<br/>z. B. Spamschutz]
    K -- Messages --> C2[Consumer<br/>z. B. Analysen]
```

| Teil | Rolle |
|---|---|
| Broker | das Kafka-Programm, eine Pinnwand: nimmt Messages an, speichert sie, gibt sie heraus |
| Cluster | ein oder mehrere Broker, die sich die Arbeit teilen, im Betrieb mehrere, jeder auf einem eigenen Rechner |
| Producer | Programm, das Messages schreibt |
| Consumer | Programm, das Messages liest |
| Message | ein Datenpunkt, den ein Producer an die Broker schickt und Consumer dort abholen |

Begriffe auf Englisch, wie in Doku, Befehlen und Oberflächen

### Vortrag

Wie ist Kafka aufgebaut?
Kafka hat zwei Seiten: **Server** und **Clients**.
Clients und Server sprechen über das Netz miteinander.
Die Begriffe bleiben ab jetzt **englisch**, so wie sie in Doku, Befehlen und Oberflächen stehen.

Auf der Seite der Server stehen Rechner, und auf ihnen läuft das Kafka-Programm.
Dieses Programm heißt **Broker**.
Am besten stellt man sich ihn als **Pinnwand** vor: Programme hängen Nachrichten an, andere lesen sie, und Lesen nimmt nichts ab.
Kafka nennt diese Nachrichten **Messages**.

Ein Broker hat drei Aufgaben.
Er **nimmt Messages an**, er **speichert** sie auf der Platte seines Rechners, und er **gibt sie heraus**, wenn ein Programm sie abholt.

Ein einzelner Broker käme mit den Mengen von LinkedIn nicht hin, 2015 waren es bis zu 13 Millionen Datenpunkte pro Sekunde.
Und fiele er aus, stünde alles.
Deshalb arbeiten mehrere Broker zusammen, als **Cluster**, im Betrieb jeder auf einem eigenen Rechner.
Sie teilen sich die Arbeit.
Wie genau, kommt, wenn wir sehen, wie die Broker die Messages ablegen.
Reicht die Leistung nicht mehr, kann man weitere Broker hinzufügen und Daten auf sie umverteilen, mehr dazu in Kapitel 4.

Wie viele Broker braucht ein Cluster?
Technisch reicht **einer**, zum Ausprobieren genügt das.
Für den Betrieb sind **mindestens drei** üblich.
Warum drei und nicht zwei, kommt bei der Ausfallsicherheit.
Mehr als drei braucht man, wenn drei Broker die Datenmenge nicht mehr schaffen.

Auf der Seite der Clients sind die Programme, die Kafka nutzen.
Sie binden eine **Programmbibliothek** für Kafka ein, und die übernimmt für sie das Gespräch mit den Brokern.
Kafka liefert eine für Java mit, für Python, Go, C und andere Sprachen gibt es weitere.
Ab Kapitel 2 arbeiten wir mit der für Python.
Ein Programm, das Messages schreibt, heißt **Producer**.
Bei LinkedIn sind das zum Beispiel die Webserver, die jeden Klick melden.
Ein Programm, das Messages liest, heißt **Consumer**.
Die Abnehmer aus dem Beispiel von LinkedIn, Spamschutz, Analysen und die anderen, sind also Consumer.
Ein Programm kann auch beides sein.

Producer und Consumer sprechen **nie direkt** miteinander, nur mit den Brokern.
Der Producer schickt seine Messages an die Broker, die Consumer holen sie dort ab.

Als Nächstes sehen wir uns die Message genauer an, dann Producer und Consumer.
Danach, wie die Broker die Messages ablegen und im Cluster verteilen.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Müssen die Broker auf verschiedenen Rechnern laufen?**
Technisch nicht. Im Kurs laufen alle drei auf einem Rechner. Im Betrieb trennt man sie, damit der Ausfall eines Rechners nur einen Broker trifft.

**Woher weiß ein Programm, welchen Broker es ansprechen muss?**
Es bekommt die Adresse mindestens eines Brokers mit, üblich sind mehrere, falls einer gerade nicht läuft. Vom ersten Broker, den es erreicht, erfährt es, welche Broker es gibt und welcher welche Messages hält. Denn die Messages sind auf die Broker verteilt, wie, kommt gleich. Danach spricht es direkt mit dem Broker, bei dem die Messages liegen, die es schreiben oder lesen will.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: [Q4], Abschnitt "How does Kafka work in a nutshell?": Kafka ist "a distributed system consisting of servers and clients" über ein Netzwerkprotokoll; der Cluster aus einem oder mehreren Servern, die Server der Speicherschicht heißen "brokers"; fällt ein Server aus, übernehmen die anderen seine Arbeit; Clients für Java mitgeliefert, für Python, Go, C/C++ und weitere aus der Community. Producer und Consumer: [Q4], Abschnitt "Main Concepts and Terminology". 13 Millionen pro Sekunde: [Q2]. Programme erfahren von einem Broker, welcher Broker was hält: [Q5]. Mehrere Adressen beim Start (bootstrap.servers, "a list of host/port pairs"): Kafka-Doku 4.1, Producer Configs. "Mindestens drei üblich" folgt aus dem üblichen Replication Factor 3 ([Q4]). Ein neuer Broker übernimmt bestehende Partitionen nicht von selbst, sie werden umverteilt (Kapitel 4). "Broker" ist der übliche Name für die Zwischenstation in Nachrichtensystemen ("message broker"). Bewusst weggelassen: Server, auf denen Kafka Connect läuft (Kapitel 7).

</div>

## Folie 6: Die Message

### Auf der Folie

Zu einem Klick kennt der Webserver: Nutzer 48113, Seite /jobs/1234, Smartphone, 2026-12-14 10:15:02

Daraus baut er die Message:

| Feld | Bedeutung | hier |
|---|---|---|
| Key | eine Angabe, die der Producer als eigenes Feld mitgibt, danach wird entschieden, wo im Cluster die Message liegt | 48113 |
| Value | der Inhalt | Nutzer 48113, Seite /jobs/1234, Smartphone |
| Timestamp | der Zeitpunkt | 2026-12-14 10:15:02 |
| Header (optional) | Zusatzangaben, jeweils Name und Wert | quelle=webserver-07 |

Die Doku sagt Event, Record oder Message. Gemeint ist immer dasselbe.

### Vortrag

Was ein Producer schreibt und ein Consumer liest, ist eine **Message**.
Meist hält sie fest, dass **etwas passiert ist**: ein Klick, ein Seitenaufruf, ein Messwert.

Nehmen wir einen Klick.
Ein Nutzer klickt auf eine Seite.
Der Webserver kennt dazu alle Angaben: welcher **Nutzer**, welche **Seite**, welches **Gerät**, **wann**.

Der Webserver ist hier der Producer.
Aus diesen Angaben baut er eine Message.
Eine Message hat vier **Felder**, eines davon optional, und der Producer entscheidet, was in welches Feld kommt.

Der **Value**, also der Wert, ist der Inhalt.
Hier legt der Webserver die Angaben zum Klick hinein: Nutzer, Seite, Gerät.
Was im Value steht, schreibt Kafka nicht vor: Text, JSON, ein Bild, verschlüsselte Daten.
Für Kafka sind es nur Bytes.
Producer und Consumer müssen sich deshalb einig sein, welches Format gilt, denn der Consumer muss den Value wieder lesen können.

Der **Key**, also der Schlüssel, ist eine Angabe, die der Producer **als eigenes Feld** mitgibt.
Welche, wählt er selbst, hier wählt der Webserver die Nutzer-ID.
Er kann das Feld auch leer lassen.
Üblich ist als Key das, wozu die Messages gehören, etwa der Nutzer oder die Bestellung.
Sie steht damit zweimal in der Message, im Key und im Value.
Warum zweimal?
Mit dem Key wird entschieden, wo im Cluster eine Message abgelegt wird, das kommt, wenn wir sehen, wie die Broker die Messages ablegen.
Der Consumer bekommt die ganze Message mit allen Feldern.
Viele Anwendungen arbeiten aber nur mit dem Value weiter, etwa wenn sie ihn in eine Datenbank schreiben.
Deshalb soll der Value für sich allein vollständig sein.

Der **Timestamp**, der Zeitstempel, sagt, **wann**, hier wann der Klick war.
Gibt der Producer keinen an, trägt die Programmbibliothek beim Übergeben der Message die aktuelle Uhrzeit ein.

Und optional **Header**: Zusatzangaben neben dem Inhalt, jeweils mit Name und Wert.
Hier vermerkt der Webserver darin seinen eigenen Namen: quelle=webserver-07.

In der Doku heißt die Message mal **Event**, mal **Record**, mal **Message**.
Gemeint ist immer dasselbe.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Wofür nimmt man Header?**
Für Angaben, die der Consumer braucht, bevor er den Value liest, oder die nicht zum Inhalt gehören: von wem die Message kommt, in welchem Format der Value steht, eine Kennung, um eine Message durch mehrere Systeme zu verfolgen. Was darin steht, legen die Anwendungen fest.

**Wie groß darf eine Message sein?**
In der Voreinstellung etwa 1 MB. Große Dateien legt man in einen Dateispeicher, etwa ein Netzlaufwerk oder einen Objektspeicher wie S3, und schickt in der Message nur, wo die Datei liegt.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: [Q4], Abschnitt "Main Concepts and Terminology": Ein Event "records the fact that 'something happened'", heißt auch "record or message", hat "a key, value, timestamp, and optional metadata headers". Größe: message.max.bytes=1048588, abgelesen an der Kursumgebung. Kafka behandelt den Value als Bytes, das Format bestimmen die Anwendungen: [Q5]. Ohne angegebenen Timestamp setzt der Producer die aktuelle Zeit (CreateTime): Kafka-Doku, ProducerRecord (prüfen). Header als Schlüssel-Wert-Paare: KIP-82 (prüfen). Das Beispiel ist ausgedacht.

</div>

## Folie 7: Producer und Consumer

### Auf der Folie

- Producer und Consumer kennen sich nicht, sie sprechen nur mit den Brokern
- der Producer wartet auf die Bestätigung des Brokers, auf keinen Consumer
- jeder Consumer holt ab, wann er will, in seinem eigenen Tempo
- Lesen löscht nichts: jede lesende Anwendung bekommt alle Messages
- ein Programm kann Producer und Consumer zugleich sein

### Vortrag

Producer und Consumer **kennen sich nicht**.
Ein Producer weiß nicht, wer seine Messages liest.
Ein Consumer weiß nicht, wer sie geschrieben hat.
Beide sprechen nur mit den Brokern.

Der **Producer** schickt eine Message ab und wartet nur, bis der Broker sie bestätigt.
Auf Consumer wartet er nicht.
Der Webserver liefert die Seite aus, egal ob der Spamschutz gerade läuft.

Der **Consumer** holt die Messages ab, **wann er will**.
Er fragt beim Broker nach, ob es Neues gibt, und bekommt es.
Der **Spamschutz** läuft ständig, fragt laufend und ist in Sekunden am neuesten Stand.
Die **Analysen** werden einmal am Tag gestartet und holen alles seit gestern.
Keiner bremst den anderen.

Und das **Lesen löscht nichts**.
Außerdem hat jede lesende Anwendung ihre eigene Lesestelle, wie das geht, kommt gleich.
Deshalb bekommt jede lesende Anwendung alle Messages, unabhängig von den anderen.
Der Spamschutz bekommt jeden Klick, die Analysen bekommen ihn auch.
Eine neue Anwendung kommt dazu, ohne dass am Producer etwas geändert wird.

Ein Programm kann **beides** sein.
Eine Anwendung für Empfehlungen könnte zum Beispiel Klicks lesen und schreiben, ob jemand einer Empfehlung gefolgt ist.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Worauf wartet der Producer genau?**
Auf die Bestätigung des Brokers, dass er die Message angenommen hat. Was der Broker vor dieser Bestätigung alles erledigt, ist einstellbar, das kommt in Kapitel 2 und 4. Die Anwendung selbst muss dabei nicht stillstehen: Die Programmbibliothek wartet für sie im Hintergrund.

**Muss ein Consumer immer laufen?**
Nein. Er kann jederzeit aufhören und später weitermachen. Die Messages bleiben beim Broker liegen, eine eingestellte Zeit lang, ob er sie gelesen hat oder nicht. Das kommt gleich.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: [Q4], Abschnitt "Main Concepts and Terminology": Producer und Consumer "fully decoupled and agnostic of each other", "producers never need to wait for consumers"; Events werden nach dem Lesen nicht gelöscht. Consumer holen selbst ab ("pull"): [Q5], Abschnitt "Push vs. pull". Das Warten auf die Bestätigung des Brokers (acks, Default all seit Kafka 3.0): Kafka-Doku 4.1, Producer Configs, kommt in Kapitel 2 und 4. Senden im Hintergrund: Der Producer schickt asynchron, die Bestätigung kommt später (Kapitel 2). Ein Consumer, der in einer Gruppe läuft und länger als max.poll.interval.ms (Default 5 Minuten) nicht abholt, wird aus der Gruppe genommen; deshalb hier "einmal am Tag gestartet". Die Beispiele sind eigene Veranschaulichung am Fall LinkedIn.

</div>

---

## 3. Topic und Log

## Folie 8: Topic und Log

### Auf der Folie

```mermaid
flowchart LR
    P[Producer] --> L["Topic klicks: 0 | 1 | 2 | 3 | 4 | 5 | 6 | ..."]
    L --> A[Spamschutz liest als Nächstes 6]
    L --> B[Analysen liest als Nächstes 2]
```

- ein Topic sammelt üblicherweise die Messages einer Art, zum Beispiel alle Klicks
- Kafka legt jedes Topic als Log ab: neue Messages hinten angehängt
- jede Message hat ihre feste Nummer und wird nicht mehr geändert
- Lesen löscht nichts

### Vortrag

Wo landet eine Message beim Broker?
In einem **Topic**.
Ein Topic hat einen Namen, etwa **klicks**, **seitenaufrufe** oder **server-messwerte**.
Üblicherweise sammelt es die Messages **einer Art**, Kafka schreibt das aber nicht vor.
In ein Topic können **viele Producer** schreiben, alle Webserver in dasselbe Topic klicks.
Und **viele Consumer** können daraus lesen.

Wie ein Topic abgelegt ist, kennen Sie aus dem Betrieb: wie eine **Logdatei**.
Neue Zeilen kommen **hinten dazu**, der Reihe nach.
Eine geschriebene Zeile ändert niemand nachträglich.
Wer wissen will, was passiert ist, liest die Datei, und das Lesen ändert nichts an ihr.
Zehn Leute können dieselbe Logdatei lesen, jeder an seiner Stelle.

Genau so arbeitet Kafka, und Kafka nennt das auch so: **Log**.
Wir sehen ein Topic vorerst als ein einziges Log, bei der Verteilung auf mehrere Broker wird das genauer.
Der Broker hängt jede neue Message hinten an das Log des Topics an.
Jede Message bekommt eine **feste Nummer**, fortlaufend.
Was einmal im Log steht, wird **nicht mehr geändert**.
Deshalb bekommen alle Consumer unter derselben Nummer dieselbe Message, egal wann sie lesen, solange die Message noch im Log steht.
Auf der Folie lesen zwei Consumer dasselbe Topic, jeder an seiner eigenen Stelle.

Ändert sich etwas, schreibt der Producer eine **neue Message**.
Ein anderes Beispiel, ein Topic mit Bestellungen.
Wird eine Bestellung storniert, kommt hinten "Bestellung 4711 storniert" dazu.
Die frühere Message "Bestellung 4711 eingegangen" bleibt unverändert stehen.
Kafka **verknüpft die beiden nicht** von sich aus.
Dass sie zusammengehören, steht in den Messages selbst, hier in der Bestellnummer, die der Producer zum Beispiel als Key mitgeben kann.
Was daraus folgt, werten die Consumer aus.

Dass Messages im Log stehen bleiben, unterscheidet Kafka von den klassischen Nachrichtensystemen von damals.
Sie haben eine Message zugestellt und dann gelöscht.
Kafka **schreibt sie ins Log** und lässt sie dort stehen, für alle.

Der Broker speichert das Log tatsächlich als **Dateien auf der Platte**.
Es sind allerdings **keine Textdateien**: Nummer, Zeitstempel und Längen stehen binär darin, nur der Inhalt der Messages ist dazwischen zu erkennen, wenn er Text ist.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Zum Ausholen:** Wer mit Logdateien arbeitet, kennt `tail -f`: Man sieht neue Zeilen in dem Moment, in dem sie dazukommen. Ein Consumer macht im Prinzip dasselbe, nur über das Netz und mit vielen Lesern gleichzeitig.

**Kann man sich die Dateien ansehen?**
Ja, mit dem Werkzeug kafka-dump-log, das mit Kafka kommt. Es zeigt jede Message mit Nummer, Zeitstempel und Inhalt. Wir sehen uns damit im Durchlauf am Ende dieses Kapitels eine solche Datei an.

**Kann man eine einzelne Message löschen, etwa eine fehlerhafte?**
Eine einzelne Message mitten im Log nicht. In der Grundeinstellung löscht Kafka nur vorne im Log, nach Alter oder Größe, das kommt gleich. Eine fehlerhafte Message korrigiert man deshalb wie jede Änderung: mit einer neuen Message dahinter.

**Wer legt fest, welche Topics es gibt?**
Im Betrieb meist die Betreiber des Clusters. Ein Topic wird angelegt, mit Namen und Einstellungen. Das machen wir am Ende dieses Kapitels selbst. In der Grundeinstellung legt Kafka ein Topic auch von selbst an, sobald ein Producer in ein Topic schreibt, das es noch nicht gibt. Im Betrieb schaltet man das meist ab, damit kein Tippfehler ein neues Topic erzeugt.

**Wie viele Topics hat ein Cluster?**
Das hängt vom Einsatz ab, von einer Handvoll bis zu vielen tausend.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: [Q4], Abschnitt "Main Concepts and Terminology": Events sind in Topics organisiert und dauerhaft gespeichert, ein Topic ist "similar to a folder in a filesystem", Topics sind "multi-producer and multi-subscriber", Events werden "not deleted after consumption". Log, Anhängen ("append-only"), fortlaufende Nummer (Offset): [Q5]. Der Vergleich mit der Logdatei ist eigene Veranschaulichung, der Begriff "Log" steht selbst in [Q5]. Die Topicnamen sind ausgedacht. Automatisches Anlegen: auto.create.topics.enable, Default true, Kafka-Doku 4.1, Broker Configs (prüfen). Die Angabe zur Zahl der Topics ist eigene Einschätzung. Genau genommen hat jede Partition eines Topics ihr eigenes Log; das kommt bei der Verteilung auf die Broker. Sonderfälle des Löschens (kafka-delete-records bis zu einem Offset, Löschen je Key bei Compaction) bewusst weggelassen.

</div>

## Folie 9: Offset: wo jeder Consumer steht

### Auf der Folie

| Consumer | liest | was passiert |
|---|---|---|
| Spamschutz | laufend, ab Offset 1.204.311 | in Sekunden am neuesten Stand |
| Analysen | einmal am Tag, ab Offset 980.000 | holt alles seit gestern |
| neuer Consumer | je nach Einstellung von vorne oder ab jetzt | alles, was noch da ist, oder nur Neues |
| Consumer nach einem Fehler in der Verarbeitung | ab einem früheren Offset | liest noch einmal |

Offset: die laufende Nummer im Log, ab 0. "Gib mir alles ab Offset 20", ähnlich wie tail -n +20

### Vortrag

Jede Message im Log hat ihre Nummer.
Kafka nennt diese Nummer den **Offset**, gezählt wird ab 0.

Jeder Consumer merkt sich, ab welchem Offset er als Nächstes liest, wie mit einem **Lesezeichen**.
Hat er die Messages mit Offset 0 bis 19 gelesen, steht sein Lesezeichen bei 20.

Beim nächsten Abholen sagt der Consumer nur: **"Gib mir alles ab Offset 20."**
Bei einer Logdatei wäre das so etwas wie **tail -n +20**.
Der Broker muss nicht herausfinden, was neu ist: Alles ab Offset 20 ist neu.

So bekommt jeder Consumer, was er braucht.
Der **Spamschutz** holt laufend ab und ist in Sekunden am neuesten Stand.
Die **Analysen** kommen einmal am Tag und holen alles seit gestern.
Ein **neuer Consumer** fängt in der Grundeinstellung hinten an und liest nur, was ab jetzt kommt.
Man kann ihn aber auch vorne anfangen lassen, dann liest er alles, was noch da ist.
Deshalb steht im Durchlauf später `--from-beginning`.
Und wer nach einem **Fehler in der Verarbeitung** Messages noch einmal braucht, setzt seinen Offset zurück.

Wo bleibt das Lesezeichen, wenn der Consumer neu startet?
Während er läuft, hält der Consumer seine Stelle selbst.
Damit sie einen Neustart übersteht, meldet er sie an Kafka.
Diese Meldung heißt **Commit**, etwa "Spamschutz, bin bei 20".
In der Grundeinstellung schickt der Consumer sie von selbst, **alle fünf Sekunden**.
Nach einem Neustart fragt er bei Kafka nach seinem letzten Commit und macht dort weiter.
Stürzt er zwischen zwei Commits ab, liest er die Messages seit dem letzten Commit **noch einmal**.
Man kann das automatische Melden abschalten, dann meldet die Anwendung selbst, zum Beispiel erst, wenn eine Message fertig verarbeitet ist.
Einen Commit kann nur ein Consumer schicken, der zu einer **Consumer Group** gehört, die kommt gleich.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Eine Datenbank liest doch auch nur "WHERE id > letzter Stand". Wo ist der Unterschied?**
Eine fortlaufende ID verhält sich auf den ersten Blick wie ein Offset: Sie wird beim Einfügen vergeben und ändert sich nicht, wenn ältere Zeilen gelöscht werden. Mit einem Index ist die Abfrage auch schnell. Der Unterschied liegt an drei Stellen.
Die Reihenfolge der IDs ist nicht die Reihenfolge, in der Zeilen sichtbar werden. Schreiben zwei Anwendungen gleichzeitig, kann Zeile 101 fertig gespeichert sein, während 100 noch in Arbeit ist. Wer jetzt liest, sieht 101 und merkt sich "weiter ab 102". Zeile 100 erscheint kurz danach und wird nie gelesen. Bei Zeitstempeln ist es genauso. In Kafka wird eine Message erst lesbar, wenn alle davor im selben Log lesbar sind, da fehlt nichts.
Die Datenbanktabelle zeigt den aktuellen Stand. Wird eine Zeile geändert oder gelöscht, sieht die Abfrage nach neuen IDs das nicht. Im Log ist jede Änderung eine eigene Message und kommt bei allen Consumern an.
Und viele Abnehmer fragen ständig dieselbe Datenbank, die zugleich die Anwendung bedient. Bei Kafka lesen die Consumer bei den Brokern, nicht in der Datenbank der Anwendung. Die schreibende Anwendung merkt von ihnen nichts.
Bei wenigen Abnehmern, ohne gleichzeitiges Schreiben und ohne Änderungen passt die Datenbank deshalb gut. Wann welches passt, kommt am Ende dieses Kapitels.

**Wird Kafka nicht langsam, wenn sich viele Messages ansammeln?**
Kaum. Kafka schreibt immer hinten an und liest ab einem bekannten Offset. Die Stelle zu einem Offset findet es über ein Verzeichnis, einen Index, es muss das Gespeicherte nicht durchsuchen. Deshalb ist es für die Leistung weitgehend egal, wie viel dort liegt, und Kafka kann Daten auch lange aufheben. Alte Messages zu lesen ist etwas langsamer als frische: Frische liegen meist noch im Arbeitsspeicher des Rechners, alte müssen erst von der Platte gelesen werden.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Position eines Consumers als eine Zahl, "the offset of the next message to consume"; der Consumer nennt seinen Offset bei jeder Anfrage; zurückspulen: "A consumer can deliberately rewind back to an old offset and re-consume data": [Q5]. Leistung unabhängig von der Datenmenge: "Kafka's performance is effectively constant with respect to data size": [Q4]. Automatisches Melden: enable.auto.commit, Default true, "the consumer's offset will be periodically committed in the background"; auto.commit.interval.ms, Default 5000: Kafka-Doku 4.1, Consumer Configs (kafka.apache.org/41/configuration/consumer-configs/). Die Nummern in der Tabelle sind ausgedacht. Der Vergleich mit der Datenbankabfrage nach ID ist eigene Begründung für den Kurs. Dass Messages erst lesbar werden, wenn alle vorherigen es sind: Consumer lesen nur bis zur "high watermark" einer Partition, Kafka-Doku, Design, Replication (prüfen).

</div>

## Folie 10: Retention: wie lange Messages bleiben

### Auf der Folie

- Kafka hebt Messages eine eingestellte Zeit lang auf, gelesen oder nicht
- eingestellt je Topic, Default 7 Tage, möglich bis unbegrenzt
- gelöscht wird vorne, die Nummern bleiben: Offset 501 bleibt Offset 501
- was ein Consumer länger braucht, kann er selbst ablegen, in seiner eigenen Form

```mermaid
flowchart LR
    Q[Producer] --> K[Kafka]
    K --> S[Suche: Suchindex]
    K --> A[Analysen: Tabellen über Jahre]
    K --> U[Überwachung: Messreihen]
```

### Vortrag

Wenn Lesen nichts löscht: Wann verschwinden Messages dann?
In der Grundeinstellung nach **Zeit**.
Kafka hebt Messages eine **eingestellte Zeit** lang auf, egal ob schon gelesen oder nicht.
Das heißt **Retention** und wird **je Topic** eingestellt.
Der **Default ist 7 Tage**, einstellbar bis unbegrenzt.
Danach werden die ältesten Messages gelöscht.
Statt einer Zeit oder zusätzlich kann man eine **Größe** einstellen: Wird das Log größer, fallen vorne die ältesten Messages weg.

Gelöscht wird, ob gelesen oder nicht.
Holt ein Consumer länger nicht ab, als die Retention reicht, sind die ältesten Messages weg, bevor er sie gelesen hat.
Die Retention muss deshalb zum **langsamsten Consumer** passen.

Gelöscht wird **vorne**, und die Nummern **bleiben**.
Hier hinkt der Vergleich mit der Logdatei.
Schneidet man den Anfang einer Logdatei ab, sodass sie bei der früheren Zeile 498 beginnt, wird aus Zeile 501 die Zeile 4.
In Kafka bleibt **Offset 501 der Offset 501**.
Das Log fängt dann eben bei **498** an.
Der Offset ist also eine **feste Nummer** für genau diese Message, solange es sie gibt.

Kafka hebt die Daten also eine Zeit lang auf, in der Grundeinstellung eine Woche.
Was ein Consumer länger braucht, kann er in einem eigenen Speicher ablegen, in **seiner eigenen Form**.
Zum Beispiel eine Suche als Suchindex, die Analysen als Tabellen über Jahre, eine Überwachung als Messreihen.
Oder man stellt die Retention so lang ein, wie die Daten gebraucht werden.
Kafka ist dabei die **Drehscheibe**: Die Daten kommen einmal an, und alle Consumer holen sie sich von dort.

Dieselben Daten liegen dann mehrfach vor, bei jedem Consumer, der sie ablegt.
Das ist gewollt: Jeder hat sie so, wie er damit arbeiten kann.

Neben dem Löschen nach Zeit oder Größe gibt es eine zweite Art aufzuräumen, **Compaction**.
Dabei behält Kafka je Key nur die neueste Message.
So hebt Kafka zum Beispiel die Commits der Consumer auf: Je Consumer zählt nur der letzte.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und wer "ab Offset 20" fragt, wenn es Offset 20 nicht mehr gibt?**
Der bekommt sie nicht mehr. Was dann passiert, legt eine Einstellung des Consumers fest, sie heißt auto.offset.reset. Mit "earliest" macht er beim ältesten noch vorhandenen Offset weiter, also bei 498. Mit "latest", dem Default, springt er ans Ende und liest nur noch neue Messages, alles noch Vorhandene dazwischen überspringt er. Mit "none" meldet er einen Fehler. Die gelöschten Messages sind in jedem Fall verloren.

**Löscht Kafka jede Message einzeln?**
Nein. Kafka speichert das Log in mehreren Dateien hintereinander, sogenannten Segmenten. Gelöscht wird immer ein ganzes Segment, und zwar erst, wenn auch die jüngste Message darin älter ist als die Retention. Deshalb liegen Messages oft länger als 7 Tage. Bei wenig Verkehr wird ein Segment erst nach 7 Tagen abgeschlossen, dann können es bis fast 14 Tage sein.

**Offset heißt doch Abstand. Abstand wovon?**
Vom Anfang des Logs. Solange vorne nichts gelöscht ist, ist die Nummer genau dieser Abstand. Nach dem Löschen passt das wörtlich nicht mehr, der Name ist geblieben.

**Kann man Kafka dann auch als Datenbank benutzen?**
Mit unbegrenzter Retention hebt Kafka alles auf. Abfragen wie bei einer Datenbank, etwa "alle Bestellungen von Kunde X", kann Kafka aber nicht. Es liest der Reihe nach ab einer Nummer.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: [Q4], Abschnitt "Main Concepts and Terminology": Retention je Topic ("per-topic configuration setting"), danach werden alte Events verworfen. Default 7 Tage: log.retention.hours=168 und retention.ms=604800000, abgelesen an der Kursumgebung (Schritt 26). Offsets sind "monotonically increasing integers unique to a partition" und zählen die Messages "ever sent to that topic on that partition"; wer einen nicht mehr vorhandenen Offset anfragt, bekommt eine OutOfRangeException: Kafka-Doku 4.1, Implementation, Log (kafka.apache.org/41/implementation/log/). Dass beim Löschen nicht umnummeriert wird, folgt daraus, steht dort aber nicht wörtlich. In der Kursumgebung am 06.12.2026 beobachtet: 15 Messages nach Ablauf der Retention gelöscht, die nächste neue Message bekam Offset 15 (Vorführung in Teil J). "Data is deleted one log segment at a time", maßgeblich ist "the largest timestamp in a segment file": ebenda, Abschnitt Deletes. Ein Segment wird nach segment.ms (Default 7 Tage) oder segment.bytes (Default 1 GB) abgeschlossen: Kafka-Doku 4.1, Topic Configs (prüfen). In der Vorführung in Teil J wurde auch das zuletzt beschriebene Segment gelöscht, als es abgelaufen war. retention.bytes gilt je Partition: ebenda. auto.offset.reset: "What to do when there is no initial offset in Kafka or if the current offset does not exist any more on the server", Werte earliest, latest, none, by_duration, Default latest: Kafka-Doku 4.1, Consumer Configs. Die Rolle als Drehscheibe und die Beispiele für die Ablage bei den Consumern sind eigene Veranschaulichung.

</div>

---

## 4. Verteilung und Ausfallsicherheit

## Folie 11: Partition: Topic auf mehrere Broker

### Auf der Folie

```mermaid
flowchart LR
    subgraph B1[Broker 1]
    P0[Partition 0<br/>0, 1, 2, 3 ...]
    end
    subgraph B2[Broker 2]
    P1[Partition 1<br/>0, 1, 2 ...]
    end
    subgraph B3[Broker 3]
    P2[Partition 2<br/>0, 1, 2, 3, 4 ...]
    end
    B1 ~~~ B2 ~~~ B3
```

Topic klicks mit drei Partitionen

- jede Partition ist ein eigenes Log, mit eigener Nummerierung
- Kafka verteilt die Partitionen eines Topics auf die Broker
- gleicher Key, gleiche Partition
- Reihenfolge gilt innerhalb einer Partition

### Vortrag

Das Topic klicks bekommt laufend sehr viele Messages.
Läge sein Log auf einem einzigen Broker, müsste dieser eine Broker alles annehmen und ausliefern.
Die anderen Broker im Cluster hätten mit diesem Topic nichts zu tun.

Deshalb kann man ein Topic in **Partitionen** teilen.
Wie viele, legt man beim Anlegen des Topics fest, auch eine einzige ist möglich.
Bisher haben wir vereinfacht: Nicht das Topic hat ein Log, sondern **jede Partition hat ihr eigenes Log**, mit **eigener Nummerierung** ab 0.
Ein Offset ist also nur innerhalb einer Partition eindeutig.
Kafka verteilt die Partitionen eines Topics auf die Broker, so gleichmäßig es geht.
So schreiben und lesen Producer und Consumer bei mehreren Brokern gleichzeitig, und die Broker teilen sich die Arbeit an einem Topic.

In welche Partition kommt eine Message?
Das entscheidet der **Producer**.
Hat die Message einen **Key**, bildet der Producer daraus eine Zahl und teilt sie durch die Zahl der Partitionen, der Rest ist die Partition.
Messages mit **gleichem Key** landen deshalb in **derselben Partition**, alle Klicks von Nutzer 48113 also in derselben.
Viele verschiedene Keys teilen sich dabei eine Partition, bei drei Partitionen geht es nicht anders.
Hat die Message **keinen Key**, verteilt der Producer die Messages ungefähr **gleichmäßig** auf die Partitionen.
Der Producer kann die Partition auch ausdrücklich angeben, üblich ist das nicht.

Die Zuordnung über den Key gilt, solange sich die Zahl der Partitionen nicht ändert.
Kommen Partitionen dazu, ergibt derselbe Key einen anderen Rest.
Neue Messages eines Keys landen dann unter Umständen in einer anderen Partition als die alten.
Verringern lässt sich die Zahl gar nicht.
Deshalb plant man die Zahl der Partitionen am Anfang mit Reserve, das ist ein Thema für die Konzeption in Kapitel 3.

Das ist wichtig für die **Reihenfolge**.
Kafka garantiert sie **innerhalb einer Partition**.
Über Partitionen hinweg gibt es keine Reihenfolge.
Der Spamschutz zum Beispiel erkennt verdächtige Muster an der Abfolge der Klicks eines Nutzers.
Er braucht die Klicks jedes Nutzers in der richtigen Reihenfolge, deshalb ist die Nutzer-ID hier ein guter Key.
Mit dem Kundentyp als Key gäbe es nur wenige verschiedene Keys, und die Partitionen wären sehr ungleich voll.

Und der Offset gilt **je Partition**.
Ein Consumer, der ein Topic mit drei Partitionen liest, hat drei Offsets.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und wenn der Broker mit einer Partition ausfällt?**
Dann wäre diese Partition nicht erreichbar, bis der Broker wieder läuft, und bei einem Plattenschaden verloren. Wie Kafka das verhindert, kommt gleich.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: [Q4], Abschnitt "Main Concepts and Terminology": Topics sind "partitioned", verteilt auf "buckets" auf verschiedenen Brokern, damit Clients von vielen Brokern gleichzeitig lesen und auf viele schreiben können; eine neue Message wird an eine Partition angehängt; gleicher Key, gleiche Partition; ein Consumer liest eine Partition "in exactly the same order as they were written". Offset je Partition: [Q5]. Partitionen lassen sich erhöhen, nicht verringern, und neue Partitionen verändern die Zuordnung von Keys: Kafka-Doku, Operations, "Modifying topics" (prüfen).

</div>

## Folie 12: Consumer Group: Arbeit teilen

### Auf der Folie

```mermaid
flowchart LR
    T[Topic klicks<br/>Partition 0, 1, 2] --> G1[Consumer Group spamschutz<br/>3 Consumer, je 1 Partition]
    T --> G2[Consumer Group analysen<br/>1 Consumer, alle 3 Partitionen]
```

- ein oder mehrere Consumer bilden eine Gruppe, über denselben Gruppennamen
- jede Partition liest genau ein Consumer der Gruppe
- jede Gruppe liest alles, unabhängig von den anderen Gruppen
- jede Gruppe hat ihre eigenen Offsets, je Partition

### Vortrag

Bisher war jede lesende Anwendung ein Consumer.
Bei großen Mengen kann ein Consumer allein aber nicht mehr hinterherkommen.
Dann startet man dieselbe Anwendung mehrfach, zum Beispiel den Spamschutz dreimal.
Genau genommen ist jedes laufende Exemplar ein Consumer.
Alle Exemplare bekommen denselben Gruppennamen und bilden damit eine **Consumer Group**.
Die Anwendung als Ganzes ist also die Gruppe.
Kafka teilt die Partitionen unter ihnen auf: **Jede Partition liest genau ein Consumer der Gruppe.**
Drei Partitionen, drei Consumer: Jeder hat seine eigene.
Drei Partitionen, zwei Consumer: Einer liest zwei Partitionen, der andere eine.
Die Zahl der Partitionen begrenzt also, wie viele Consumer einer Gruppe gleichzeitig arbeiten können.
Hat die Gruppe mehr Consumer als Partitionen, bleiben die übrigen ohne Arbeit.
Sie springen ein, wenn ein anderer ausfällt.

Fällt ein Consumer aus, verteilt Kafka seine Partitionen auf die übrigen Consumer der Gruppe.
Das heißt **Rebalancing**, wir sehen es in Kapitel 2.
Die übrigen machen dort weiter, wo der letzte Commit der Gruppe steht.

Verschiedene Gruppen lesen **unabhängig voneinander**.
Die Gruppe "spamschutz" liest alle Klicks, und die Gruppe "analysen" liest dieselben Klicks ebenfalls, unabhängig davon.
Jede Gruppe hat ihre **eigenen Offsets**, je Partition.
Damit hat jede lesende Anwendung ihre eigene Lesestelle.
Die Commits hebt Kafka je Gruppe und Partition auf, im internen Topic **__consumer_offsets**, etwa "Gruppe spamschutz, Partition 1, bin bei 5".
Deshalb braucht ein Consumer einen Gruppennamen, damit Kafka seine Stelle aufheben kann.

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Jede Partition wird "by exactly one consumer within each subscribing consumer group at any given time" gelesen: [Q5]. Offsets der Gruppen im Topic __consumer_offsets und Verhalten bei mehr Consumern als Partitionen: Kafka-Doku, Design und Consumer (prüfen). Ein Consumer, der seinen Offset bei Kafka aufheben lässt, braucht einen Gruppennamen (group.id): Kafka-Doku 4.1, Consumer Configs. Die Gruppennamen sind ausgedacht.

</div>

## Folie 13: Replikation und Controller

### Auf der Folie

| Begriff | Bedeutung |
|---|---|
| Replikation | jede Partition wird mehrfach abgelegt, auf verschiedenen Brokern |
| Replication Factor | die Zahl der Exemplare, üblich ist 3 |
| Leader | das Exemplar einer Partition, über das geschrieben und gelesen wird |
| Follower | die übrigen Exemplare, sie holen sich laufend alles vom Leader |
| Controller | verwaltet den Cluster: welche Broker laufen, welche Partition wo liegt, wer Leader ist |

### Vortrag

Fällt ein Broker aus, wären seine Partitionen nicht mehr erreichbar, und bei einem Plattenschaden verloren.
Deshalb legt man jede Partition **mehrfach** ab, auf verschiedenen Brokern.
Das heißt **Replikation**.
Die Zahl der Exemplare ist der **Replication Factor**, er wird je Topic festgelegt, üblich ist 3.

Von den Exemplaren hat eines die Führung, der **Leader**.
Producer schreiben zum Leader, Consumer lesen vom Leader.
Die anderen Exemplare, die **Follower**, holen sich laufend alles vom Leader.
Fällt der Broker mit dem Leader aus, wird ein **Follower zum neuen Leader**.
Dafür kommt nur ein Follower infrage, der auf aktuellem Stand ist, also alle Messages des Leaders hat.
Und der Producer bekommt seine Bestätigung in der Grundeinstellung erst, wenn alle Exemplare auf aktuellem Stand die Message haben.
So geht beim Wechsel des Leaders normalerweise nichts verloren.
Es gibt Grenzfälle, etwa wenn nur noch ein Exemplar auf aktuellem Stand ist und genau dieses ausfällt, sie sind der Kern von Kapitel 4.

Wer das entscheidet, ist der **Controller**.
Er führt Buch über den Cluster: welche Broker laufen, welche Partition wo liegt, wer Leader ist.
Controller ist eine Aufgabe, die ein Broker zusätzlich übernehmen kann, oder man startet Kafka eigens nur als Controller.
Es ist dasselbe Kafka, kein eigenes Programm.
In kleinen Clustern, auch in unserer Kursumgebung, übernehmen die Broker die Aufgabe zusätzlich, in großen laufen die Controller oft getrennt, auf eigenen Rechnern.
Damit nicht alles an einem hängt, gibt es im Cluster **mehrere Controller**, meist drei.
Einer davon ist aktiv und entscheidet, die anderen haben jeden Stand mit und können übernehmen.
Das Verfahren, mit dem sich die Controller abstimmen, heißt **KRaft**, es ist in Kafka eingebaut.
Früher brauchte Kafka für diese Buchführung ein eigenes Zusatzprogramm, ZooKeeper. Seit Kafka 4.0 geht es nur noch mit KRaft.

Jetzt lässt sich sagen, warum im Betrieb **mindestens drei Broker** üblich sind.
Drei Exemplare je Partition brauchen drei Broker, denn jedes Exemplar liegt auf einem anderen.
Fällt dann ein Broker aus, sind noch **zwei** Exemplare da.
Die Daten liegen also weiterhin doppelt vor, auch während der ausgefallene Broker repariert wird.
Bei zwei Brokern gibt es nach einem Ausfall nur noch ein Exemplar, und ein weiterer Fehler in dieser Zeit kann Daten kosten.
Sind die Broker zugleich Controller, wie in kleinen Clustern und in unserer Kursumgebung, kommt dazu: Die Controller entscheiden mit **Mehrheit**.
Von drei bleiben nach einem Ausfall zwei, und zwei von drei sind eine Mehrheit.
Von zwei bliebe einer, und einer von zwei ist keine Mehrheit, der Cluster könnte dann keine neuen Leader mehr bestimmen.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Kann man den Replication Factor später ändern?**
Er wird beim Anlegen je Topic festgelegt. Nachträglich ändern geht, ist aber ein eigener Arbeitsschritt, bei dem Exemplare neu verteilt werden. Mehr dazu in Kapitel 4.

**Warum ist ZooKeeper überhaupt erwähnenswert?**
Viele Anleitungen und Beiträge im Netz stammen aus der Zeit davor und nennen ZooKeeper noch. Für Kafka ab 4.0 ist es nicht mehr nötig.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: [Q4], Abschnitt "Main Concepts and Terminology": Replikation je Partition, über Broker und Rechenzentren hinweg, "A common production setting is a replication factor of 3"; Abschnitt "How does Kafka work in a nutshell?": fällt ein Server aus, übernehmen die anderen. Leader und Follower, Schreiben über den Leader: [Q5], Abschnitt Replication. Controller und KRaft, ZooKeeper seit 4.0 entfernt: Kafka-Doku, KRaft (prüfen). Controller entscheiden per Mehrheit (Quorum, Raft): Kafka-Doku, KRaft, Abschnitt zu den Controller-Knoten (prüfen); 3 Controller verkraften den Ausfall von 1. Bewusst weggelassen: Consumer können auch von Followern lesen, wenn so eingestellt; die Liste der Follower auf aktuellem Stand (ISR), sie kommt im Durchlauf (Schritt 15) und in Kapitel 4.

</div>

## Folie 14: Alles zusammen: ein Broker fällt aus

<div style="background-color:#fff4e5; padding:0.8em 1em;">

**Kann entfallen.** Den Ausfall eines Brokers zeigt Kapitel 4 live. Weiter bei "5. Wann Kafka, wann nicht".

</div>

### Auf der Folie

```mermaid
flowchart LR
    P1[Producer] --> Cluster
    P2[Producer] --> Cluster
    subgraph Cluster
    direction TB
    subgraph B1[Broker 1]
    L0[Partition 0 Leader]
    F1a[Partition 1 Follower]
    end
    subgraph B2[Broker 2]
    L1[Partition 1 Leader]
    F0a[Partition 0 Follower]
    end
    subgraph B3[Broker 3]
    F0b[Partition 0 Follower]
    F1b[Partition 1 Follower]
    end
    L0 -.-> F0a
    L0 -.-> F0b
    L1 -.-> F1a
    L1 -.-> F1b
    end
    Cluster --> G1[Consumer Group A]
    Cluster --> G2[Consumer Group B]
```

Ein Topic mit 2 Partitionen, Replication Factor 3, zwei Consumer Groups. Gestrichelt: Die Follower holen vom Leader. Die Broker sind zugleich Controller.

### Vortrag

Jetzt alle Teile zusammen.
Und wir spielen durch, was passiert, wenn ein Broker ausfällt.

Links die **Producer**, sie schreiben in ein Topic, je nach Key in die eine oder andere Partition.
Das Topic hat hier **zwei Partitionen**.
Jede Partition liegt **dreimal** im Cluster, einmal als Leader, zweimal als Follower.
Die gestrichelten Pfeile zeigen: Die Follower holen sich laufend alles vom Leader.
Die **Leader** liegen auf verschiedenen Brokern, damit sich die Arbeit verteilt.
Die drei Broker sind hier zugleich die Controller.

Rechts zwei **Consumer Groups**.
Beide lesen dasselbe Topic, jede ab ihren eigenen Offsets.

Fällt jetzt **Broker 1** aus, ist der Leader von Partition 0 nicht mehr erreichbar.
Der aktive Controller macht einen der Follower auf Broker 2 oder 3 zum **neuen Leader**.
War Broker 1 selbst der aktive Controller, übernimmt zuerst einer der beiden anderen Controller diese Aufgabe.
Producer und Consumer arbeiten mit dem neuen Leader weiter.

Dieses Bild sehen wir am Ende des Kapitels in der Kursumgebung wieder, dort mit drei Partitionen.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Was, wenn zwei Broker gleichzeitig ausfallen?**
Sind die Broker zugleich die Controller, wie hier und in unserer Kursumgebung, fehlt den Controllern dann die Mehrheit: Einer von drei ist keine. Neue Leader kann dann niemand bestimmen, bis ein zweiter Broker wieder läuft. Laufen die Controller getrennt, bleibt von jeder Partition noch ein Exemplar. Ob Kafka dann noch Messages annimmt, hängt von Einstellungen ab, das ist der Kern von Kapitel 4.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: zusammengesetzt aus Folie 5 bis 13. Leader verschiedener Partitionen auf verschiedenen Brokern: an der Kursumgebung beobachtet (Schritt 15).

</div>

---

## 5. Wann Kafka, wann nicht

## Folie 15: Wofür Kafka gebaut ist

<div style="background-color:#fff4e5; padding:0.8em 1em;">

**Kann entfallen.** Weiter bei "Wann etwas anderes besser passt".

</div>

### Auf der Folie

| Kafka passt, wenn ... | weil ... |
|---|---|
| viele Anwendungen dieselben Daten brauchen | Lesen löscht nichts. Jede Anwendung bekommt dieselben Messages, unabhängig von den anderen |
| große Mengen laufend anfallen | ein Topic lässt sich in Partitionen auf mehrere Broker verteilen. Mehrere Server teilen sich das Schreiben und Ausliefern |
| Daten später noch einmal verarbeitet werden sollen | Messages bleiben bis zum Ende der Retention im Log, auch wenn sie längst gelesen sind |
| die Reihenfolge je Kunde, Gerät oder Vorgang zählt | Messages mit gleichem Key landen in derselben Partition, und dort bleibt die Reihenfolge erhalten |
| der Ausfall eines Rechners keine Daten kosten soll | jede Partition liegt in mehreren Exemplaren auf mehreren Brokern, die auf verschiedenen Rechnern laufen. Fällt einer aus, sind die Daten auf den anderen noch da |
| viele Systeme Daten miteinander austauschen | jedes System wird einmal an Kafka angeschlossen und tauscht darüber Daten mit allen anderen aus |

### Vortrag

Jetzt haben wir alles zusammen, um zu sagen, **wann Kafka passt**.
Jede Zeile auf der Folie ist eine Anforderung, und daneben steht, warum Kafka sie erfüllt.

**Viele Anwendungen brauchen dieselben Daten.**
Das geht, weil Lesen nichts löscht.
Jede Anwendung liest als eigene Consumer Group ab ihrem eigenen Offset und kommt den anderen nicht in die Quere.

**Große Mengen fallen laufend an.**
Ein Topic wird in Partitionen geteilt, und die liegen auf verschiedenen Brokern.
So teilen sich mehrere Server das Schreiben und Ausliefern.

**Daten sollen später noch einmal verarbeitet werden.**
Die Messages bleiben bis zum Ende der Retention im Log, ob sie gelesen wurden oder nicht.
Wer neu verarbeiten will, liest einfach noch einmal ab einem früheren Offset.

**Die Reihenfolge je Kunde, Gerät oder Vorgang zählt.**
Messages mit gleichem Key landen in derselben Partition.
Innerhalb einer Partition bleibt die Reihenfolge erhalten.

**Der Ausfall eines Rechners soll keine Daten kosten.**
Jede Partition liegt in mehreren Exemplaren auf mehreren Brokern, und die laufen auf verschiedenen Rechnern.
Fällt einer aus, sind die Daten auf den anderen noch da, und ein Follower übernimmt.

**Viele Systeme tauschen Daten miteinander aus.**
Kafka ist dann die Drehscheibe in der Mitte.
Jedes System wird einmal an Kafka angeschlossen und tauscht darüber Daten mit allen anderen aus.
Für Datenbanken und andere Systeme gibt es dafür fertige Anschlüsse, **Kafka Connect**.
Das kommt in Kapitel 7.

Je mehr dieser Zeilen zutreffen, desto eher lohnt sich Kafka.
Es muss aber nicht alles zutreffen, schon eine Zeile kann reichen, etwa viele Anwendungen, die dieselben Daten brauchen, bei kleinen Mengen.
Entscheidend ist, ob der Nutzen den Aufwand für den Betrieb aufwiegt, und was der Betrieb bedeutet, kommt gleich.

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Zusammenfassung aus Folie 5 bis 14. Kafka Connect als Teil von Kafka: [Q4]. Die Gegenüberstellung von Anforderung und Begründung ist eigene Darstellung.

</div>

## Folie 16: Wann etwas anderes besser passt

### Auf der Folie

| Lage | besser geeignet |
|---|---|
| überschaubare Mengen, wenige Abnehmer, Abfragen nach Inhalt | Datenbank |
| Aufgaben verteilen mit Prioritäten, Ablaufzeiten, Weiterleitung nach Regeln | klassische Warteschlange, zum Beispiel RabbitMQ |
| eine Anwendung wartet auf eine Antwort | direkter Aufruf, zum Beispiel über eine Schnittstelle |
| kein Personal für den Betrieb eines Clusters | Datenbank oder Kafka als Mietdienst |

Kafka heißt Betrieb: mehrere Server, Überwachung, Wissen im Team

### Vortrag

Und wann passt **etwas anderes** besser?

Bei **überschaubaren Mengen** und **wenigen Abnehmern**: eine **Datenbank**.
Die ist meist ohnehin da.
Ein Kafka-Cluster wäre ein zusätzliches System, das betrieben werden muss, ohne dass man seine Stärken braucht.
Erst recht, wenn man nach Inhalt fragen will, etwa "alle Bestellungen von Kunde X".
Das kann Kafka nicht.

Wenn es ums **Verteilen von Aufgaben** geht: eine **klassische Warteschlange** wie RabbitMQ.
Eine Aufgabe soll genau ein Consumer erledigen, und danach soll sie weg sein.
Eine Consumer Group verteilt zwar auch, aber ganze Partitionen.
Jeder Consumer bekommt alle Messages seiner Partition der Reihe nach, und bleibt eine hängen, warten die dahinter.
Eine Warteschlange verteilt jede Message einzeln an den nächsten freien Consumer.
Der Consumer bestätigt sie, und sie wird gelöscht.
Dazu gibt es Prioritäten, Ablaufzeiten und Regeln, nach denen Messages an verschiedene Warteschlangen gehen, fehlgeschlagene zum Beispiel in eine eigene.
Messages einzeln verteilen kann Kafka seit Version 4.2 auch, das kommt auf der nächsten Folie.
Prioritäten, Ablaufzeiten und diese Weiterleitung bleiben die Stärke der klassischen Warteschlange.

Wenn eine Anwendung **auf eine Antwort wartet**: ein **direkter Aufruf**.
Kafka ist eine Einbahnstraße.
Wer schreibt, wartet nicht darauf, dass jemand liest und antwortet.

**Kafka heißt Betrieb**.
Ein Cluster sind mehrere Server, die überwacht und gepflegt werden wollen, und jemand im Team muss sich damit auskennen.
Wer das nicht leisten will, kann Kafka auch als **Mietdienst** in der Cloud nutzen.
Oder er bleibt bei der Datenbank, wenn die Anforderungen es zulassen, denn die ist meist schon da und wird ohnehin betrieben.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Was ist ein Mietdienst für Kafka?**
Ein Anbieter betreibt den Cluster. Man legt nur Topics an und schließt seine eigenen Producer und Consumer an. Beispiele sind Amazon MSK und Confluent Cloud. Man zahlt dafür und spart den Betrieb der Server. Die eigenen Anwendungen überwachen und Rechte vergeben bleibt Aufgabe des Kunden.

**Kann Kafka nicht auch Anfrage und Antwort?**
Man kann es nachbauen, mit einem Topic für Anfragen und einem für Antworten. Dafür gebaut ist Kafka nicht, und ein direkter Aufruf ist meist einfacher.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Klassische Warteschlangen löschen Messages nach der Bestätigung ("destructive consume behaviour"); Prioritäten, Ablaufzeiten (TTL) und Weiterleitung bei Fehlern (dead-letter) als Merkmale der Warteschlangen von RabbitMQ: [Q6]. Abfragen nach Inhalt kann Kafka nicht, es liest der Reihe nach ab einem Offset: [Q5]. Die Abwägung zum Betrieb und die Beispiele für Mietdienste sind eigene Einschätzung.

</div>

## Folie 17: Heute verschwimmen die Grenzen

### Auf der Folie

| | Warteschlange | Log |
|---|---|---|
| wer eine Message bekommt | jeweils ein Consumer, er bestätigt sie einzeln | jede lesende Anwendung, ab ihrer Stelle |
| RabbitMQ | Queues | Streams |
| Kafka | Topic, gelesen mit Share Group, seit Version 4.2 | Topic, gelesen mit Consumer Group |

### Vortrag

Klassische Warteschlangen löschen eine Message, sobald der Consumer sie bestätigt hat, damals wie heute.
Wie sieht es **heute** aus?

Die Grenzen **verschwimmen**, und zwar von beiden Seiten.
**RabbitMQ** hat inzwischen neben seinen Warteschlangen eine zweite Art Ablage.
RabbitMQ nennt sie **Streams**, und sie ist ein **fortlaufendes Log**, wie bei Kafka.
Lesen löscht nichts, man kann ab einer beliebigen Stelle **nachlesen**, und Messages werden nach Zeit oder Größe gelöscht.

Und **Kafka** hat seit Version 4.2 auch eine Art Warteschlange, die **Share Groups**.
In einer Share Group bekommt jede Message jeweils ein Consumer der Gruppe, und er bestätigt sie einzeln.
Bestätigt er sie nicht rechtzeitig, wird sie wieder freigegeben, und ein Consumer der Gruppe bekommt sie erneut, nach einer begrenzten Zahl von Versuchen ist Schluss.
Dabei können mehr Consumer mitarbeiten, als das Topic Partitionen hat.
Die Messages bleiben trotzdem im Log stehen, bis die Retention abläuft.

Heute entscheidet man deshalb eher nach der Art der Aufgabe: **Warteschlange oder Log**.
Für das Verteilen von Aufgaben die Warteschlange, ob in RabbitMQ oder als Share Group in Kafka.
Für Datenströme mit vielen Abnehmern, Nachlesen und großen Mengen das Log.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Können wir Share Groups im Kurs ausprobieren?**
Die Kursumgebung läuft mit Kafka 4.1, dort sind Share Groups nur eine Vorschau und für den Betrieb nicht freigegeben. Im Kurs arbeiten wir mit Consumer Groups.

**Ist RabbitMQ mit Streams also dasselbe wie Kafka?**
In der Grundidee ja: ein Log, das man ab jeder Stelle nachlesen kann. Im Umfang nicht: Kafka ist ganz um das Log gebaut, mit Partitionen über viele Broker und einem großen Umfeld wie Kafka Connect. RabbitMQ sieht seine Streams als Ergänzung zu den Warteschlangen. Wer RabbitMQ schon im Haus hat und ein Log braucht, kann dort bleiben.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: RabbitMQ Streams als "append-only log of messages that can be repeatedly read until they expire", "non-destructive consumer semantics", Retention nach Alter oder Größe, Einstieg ab beliebigem Offset oder Zeitpunkt, viele Abnehmer ohne eigene Warteschlangen, Streams "were not introduced to replace queues but to complement them": [Q6]. Share Groups (Queues for Kafka, KIP-932): in Kafka 4.1 Vorschau, nicht für den Betrieb empfohlen; in Kafka 4.2 (veröffentlicht 17.02.2026) für den Betrieb freigegeben, Consumer einer Share Group lesen gemeinsam, ohne dass jede Partition an einen Consumer gebunden ist: Kafka-Doku 4.2, Upgrading (kafka.apache.org/42/getting-started/upgrade/), und Release-Ankündigung 4.2.0 (kafka.apache.org/blog/2026/02/17/apache-kafka-4.2.0-release-announcement/). Nicht rechtzeitig bestätigte Messages gehen an einen anderen Consumer (acquisition lock, Zeitlimit): KIP-932 (prüfen). Dass Share Groups keine Prioritäten und keine Weiterleitung wie RabbitMQ kennen: eigene Einschätzung nach KIP-932, prüfen.

</div>

## Folie 18: Typische Einsätze

### Auf der Folie

| Einsatz | Beispiel |
|---|---|
| Messages zwischen Anwendungen | Bestellsystem meldet an Lager, Versand, Buchhaltung |
| Nutzungsdaten erfassen | Klicks, Seitenaufrufe, Suchen (der ursprüngliche Zweck) |
| Messwerte sammeln | Auslastung und Fehler vieler Server zentral |
| Logdateien einsammeln | Logdateien aller Webserver laufend an eine zentrale Suche |
| Datenströme verarbeiten | Klicks laufend filtern, um Nutzerdaten ergänzen, je Minute zählen |
| Änderungen protokollieren | jede Buchung eines Kontos als Message, der Kontostand ergibt sich daraus |

Ausführlich in Kapitel 3

### Vortrag

Zum Schluss, wofür Kafka **typischerweise eingesetzt** wird.
Die Doku nennt diese Einsätze.

**Messages zwischen Anwendungen**, so wie es klassische Nachrichtensysteme tun.
**Nutzungsdaten**, der ursprüngliche Zweck bei LinkedIn.
**Messwerte** vieler Server zentral sammeln.
**Logdateien** vieler Server einsammeln, laufend als Datenstrom.
**Datenströme verarbeiten**, also laufend filtern, anreichern und zusammenfassen.
Und **Änderungen protokollieren**: Jede Änderung wird als Message festgehalten, und der aktuelle Zustand ergibt sich daraus.

Wie man so etwas plant und aufbaut, ist Thema von **Kapitel 3**.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Zum Ausholen:** Messwerte und Logs liegen nah an der Arbeit im Betrieb. Hier lohnt die Frage an die Teilnehmenden, welche Daten bei ihnen laufend anfallen und wer sie braucht.

**Was heißt "Änderungen protokollieren" genau?**
Man speichert jede einzelne Buchung eines Kontos. Der Kontostand ergibt sich, wenn man alle Buchungen der Reihe nach liest. Das heißt Event Sourcing. Kafka eignet sich dafür, weil es die Buchungen eines Kontos in fester Reihenfolge ablegt, wenn die Kontonummer der Key ist, sie nie nachträglich ändert und sie mit passender Retention beliebig lange aufhebt. Nur dann ergibt sich beim Lesen verlässlich derselbe Kontostand.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Messaging, Website Activity Tracking ("The original use case"), Metrics, Log Aggregation, Stream Processing, Event Sourcing ("state changes are logged as a time-ordered sequence of records"): [Q3]. Die Beispiele in der Tabelle sind eigene Veranschaulichung.

</div>

---

## 6. Die Kursumgebung

## Folie 19: Gesamtbild der Kursumgebung

### Auf der Folie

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

### Vortrag

Ab jetzt arbeiten wir mit einem **echten Kafka-Cluster**.
Jeder von Ihnen hat dafür eine **eigene Instanz**, einen Linux-Rechner im Rechenzentrum.
Mit **VS Code** verbinden Sie sich von Ihrem Arbeitsplatz aus mit der Instanz.
Was Sie dort eingeben, läuft auf der Instanz.

Auf der Instanz laufen **drei Broker**, kafka1 bis kafka3.
Zusammen sind sie ein Cluster.

Bereitgestellt wird das mit **Docker**.
Docker startet Programme in **Containern**.
Ein Container ist ein abgeschlossener Bereich auf der Instanz, mit eigenen Dateien.
Darin liegt ein Programm mit allem, was es zum Laufen braucht, bei Kafka zum Beispiel Java.
Jeder Broker läuft in einem eigenen Container.
Welche Container es gibt, steht in der Datei **compose.yaml**, und **ein Befehl** startet sie alle.
Docker ist hier das Mittel, um die Umgebung bereitzustellen.
Für die Arbeit mit Kafka brauchen Sie davon nur wenige Befehle: zum Starten, zum Nachsehen, ob alles läuft, und um in einen Container zu wechseln.

Mit Kafka arbeiten Sie im Container **cli**.
Dort sind die **Werkzeuge** installiert, die Kafka mitliefert.
Sie öffnen darin eine **Shell** und arbeiten wie auf einem Server, auf dem Kafka installiert ist.
Diese Werkzeuge und Befehle sind dieselben wie bei einer Kafka-Installation ohne Docker.

Dazu kommt die **Kafka UI**, eine Weboberfläche.
Sie zeigt, was im Cluster ist, und Sie öffnen sie im **Browser** Ihres Arbeitsplatzes.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Warum nicht direkt auf dem eigenen Rechner?**
Damit alle dieselbe Umgebung haben, unabhängig vom eigenen Rechner und seinen Rechten. Und die Instanz hat genug Leistung für einen Cluster mit allen Werkzeugen.

**Muss auf dem eigenen Rechner etwas installiert sein?**
Nur VS Code mit der Erweiterung "Remote - SSH" und ein Browser.

**Warum Container, warum wird Kafka nicht direkt auf der Instanz installiert?**
Drei Broker direkt auf einem Rechner bräuchten je ein eigenes Datenverzeichnis, eigene Ports und eigene Konfigurationsdateien, alles von Hand auseinanderzuhalten. In Containern hat jeder Broker einen eigenen abgeschlossenen Bereich: Innen sind Pfade und Port bei allen gleich, nur nach außen bekommt jeder einen eigenen Port. Außerdem lässt sich die ganze Umgebung mit einem Befehl starten und wieder entfernen, und alle haben exakt denselben Stand.

**Container und virtuelle Maschine, was ist der Unterschied?**
Eine virtuelle Maschine bringt ein ganzes eigenes Betriebssystem mit. Container teilen sich das Betriebssystem der Instanz und sind deshalb leichter und schneller gestartet.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: eigener Aufbau der Kursumgebung (Ordner lab), getestet am 13.12.2026 auf der Testinstanz mit Debian 13, 4 vCPU, 16 GB. Docker-Begriffe: Docker-Dokumentation, docs.docker.com. Bewusst weggelassen: Images, Volumes, Netzwerke und der Aufbau von compose.yaml. Docker stellt die Umgebung bereit und ist kein Kursinhalt.

</div>

## Folie 20: Was in der Kursumgebung läuft

### Auf der Folie

| Container | Wofür | im Kurs |
|---|---|---|
| kafka1, kafka2, kafka3 | die drei Broker, zugleich Controller | ab Kapitel 1 |
| cli | die Werkzeuge von Kafka, hier arbeiten Sie | ab Kapitel 1 |
| kafka-ui | Weboberfläche: Broker, Topics, Messages | ab Kapitel 1 |
| nifi | Datenflüsse zusammenklicken | Kapitel 3 |
| prometheus, grafana | Messwerte sammeln und anzeigen | Kapitel 6 |
| connect, schema-registry | andere Systeme anbinden, Formate verwalten | Kapitel 7 |
| jmx-agent | Hilfscontainer, lädt das Messwerkzeug und beendet sich | - |

### Vortrag

Welche Container laufen in der Kursumgebung, und wofür?

Das Wichtigste: **drei Broker**, kafka1 bis kafka3.
Sie bilden den **Cluster** und sind zugleich **Controller**, wie es in kleinen Clustern üblich ist.

Im Container **cli** arbeiten Sie mit Kafka.
Dort läuft kein Dienst, er enthält nur die Werkzeuge.
Die **Kafka UI** zeigt im Browser, was im Cluster ist.

Die übrigen Container brauchen wir in späteren Kapiteln.
**NiFi** in Kapitel 3, **Prometheus und Grafana** fürs Monitoring in Kapitel 6, **Connect und Schema Registry** in Kapitel 7.
Sie laufen von Anfang an mit, damit die Umgebung nur einmal gestartet werden muss.

Und ein **Hilfscontainer**, der beim Start einmal ein Messwerkzeug für die Broker herunterlädt und sich dann beendet.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Haben die Weboberflächen kein Passwort?**
Vier Container haben eine Weboberfläche: Kafka UI, NiFi, Prometheus und Grafana. Nur NiFi verlangt eine Anmeldung, Grafana nur zum Ändern der Einstellungen. Die anderen sind für den Kurs offen. Im echten Betrieb gehört vor jede eine Anmeldung.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: compose.yaml der Kursumgebung. Broker zugleich Controller: KAFKA_PROCESS_ROLES: broker,controller.

</div>

## Folie 21: Wie man den Cluster erreicht

### Auf der Folie

- eine Adresse genügt: der Broker nennt die anderen
- die Angabe heißt "bootstrap server", Startpunkt

| Wer fragt | Adresse von kafka1 |
|---|---|
| ein Werkzeug im Container cli | kafka1:9092 |
| eine Anwendung direkt auf der Instanz, zum Beispiel ein Python-Programm | localhost:19092 |

kafka2: localhost:29092, kafka3: localhost:39092

### Vortrag

Jedes Werkzeug und jede Anwendung braucht eine **Adresse**, um den Cluster zu finden.
Eine Adresse eines Brokers reicht.
**Ein Broker kennt die anderen.**
Wer sich mit einem verbindet, bekommt von ihm die Adressen aller Broker.
Deshalb heißt diese Angabe **bootstrap server**, also Startpunkt.
Sie steht in fast jedem Befehl.
Ist genau dieser Broker gerade nicht erreichbar, findet das Werkzeug den Cluster nicht.
Deshalb darf man mehrere Startpunkte angeben, mit Komma getrennt, zum Beispiel `kafka1:9092,kafka2:9092`.
Im Kurs genügt einer, Ausfälle sind Thema von Kapitel 4.

Wie die Adresse lautet, hängt davon ab, **von wo** man fragt.

Die Container erreichen sich untereinander **unter ihrem Namen**.
Für ein Werkzeug im Container cli heißt der erste Broker **kafka1**, Port **9092**.

Anwendungen, die direkt auf der Instanz laufen, kennen diese Namen nicht.
Für sie ist jeder Broker unter einem **eigenen Port** der Instanz erreichbar: kafka1 unter **localhost:19092**, kafka2 unter 29092, kafka3 unter 39092.
localhost heißt: dieser Rechner selbst.

Die Werkzeuge in Kapitel 1 laufen im Container cli, also **kafka1:9092**.
Die Python-Programme ab Kapitel 2 laufen auf der Instanz, also **localhost:19092**.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Was ist ein Port?**
Eine Nummer, unter der ein Programm auf einem Rechner erreichbar ist. Ein Rechner hat eine Adresse, die Programme darauf unterscheidet man an der Portnummer.

**Warum nicht einfach überall dieselbe Adresse?**
Jeder Broker teilt mit, unter welcher Adresse man ihn erreicht. Innerhalb von Docker ist das ein anderer Name als von der Instanz aus. Deshalb ist jeder Broker an zwei Ports erreichbar, einem für die Container und einem für die Instanz. Wer über einen davon fragt, bekommt die Adressen, die zu dieser Seite passen.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: compose.yaml der Kursumgebung, KAFKA_LISTENERS und KAFKA_ADVERTISED_LISTENERS. Bootstrap-Server als Startpunkt: Kafka-Doku, Producer- und Consumer-Konfiguration, bootstrap.servers ("used for establishing the initial connection to the Kafka cluster").

</div>

## Einschub 0: Was wo liegt

### Auf der Folie

| Was | Auf einem Kafka-Server, etwa | In der Kursumgebung |
|---|---|---|
| Installation | /opt/kafka | /opt/kafka in jedem Kafka-Container |
| Werkzeuge | /opt/kafka/bin | /opt/kafka/bin |
| Einstellungen des Brokers | /opt/kafka/config/server.properties | dieselbe Datei im Broker-Container, erzeugt aus compose.yaml |
| Daten | der Ordner aus log.dirs, oft eine eigene Platte | /var/lib/kafka/data im Broker-Container |
| Meldungen des Brokers | /opt/kafka/logs/server.log | `docker compose logs kafka1` |

### Vortrag

Bevor wir die Umgebung starten, einmal das Gesamtbild: was bei Kafka wo liegt.
Auf einem Server packt man Kafka in einen Ordner aus, oft /opt/kafka.
Darin liegen im Ordner **bin** die Werkzeuge, mit denen wir gleich arbeiten.
Im Ordner **config** liegt die Datei mit den Einstellungen des Brokers, server.properties.
Die **Daten**, also die Partitionen mit ihren Messages, liegen in einem Ordner, den man in dieser Datei festlegt.
Die **Meldungen** des Brokers, also was er gerade tut und welche Fehler er hat, schreibt er in die Datei server.log im Ordner logs.

In der Kursumgebung ist jeder Broker-Container ein solcher Server, mit derselben Installation unter /opt/kafka.
Nur zwei Dinge sind anders: Die Einstellungen kommen aus compose.yaml, und die Meldungen zeigt Docker an.
Beides erklären wir gleich.
Alle Pfade, die später im Kurs vorkommen, stehen in dieser Tabelle.

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Aufbau des Kafka-Archivs mit bin, config, libs und Start mit config/server.properties: Kafka 4.1, Quickstart. logs als Standardordner für die Meldungen (LOG_DIR in bin/kafka-run-class.sh), Datei server.log (config/log4j2.yaml). Installation unter /opt/kafka und Start mit /opt/kafka/config/server.properties im Image: docker/jvm/launch im Kafka-Repository, Version 4.1.0. Datenordner der Kursumgebung: compose.yaml, KAFKA_LOG_DIRS.

</div>

## Einschub 1: Eine Datei je Broker

### Auf der Folie

- jeder Broker liest beim Start eine Datei mit seinen Einstellungen: server.properties
- eine Einstellung je Zeile: `name=wert`
- liegt im Kafka-Ordner unter config/, etwa /opt/kafka/config/server.properties
- Start: `bin/kafka-server-start.sh config/server.properties`

### Vortrag

Jetzt genauer: wie ein Broker eingestellt wird.
Das ist auf jedem Kafka-Server gleich, mit oder ohne Docker.

Jeder Broker liest beim Start eine **Datei** mit seinen Einstellungen.
Sie heißt **server.properties** und liegt im Kafka-Ordner unter **config**.
Darin steht **eine Einstellung je Zeile**, in der Form `name=wert`, zum Beispiel `min.insync.replicas=2`.
Zeilen mit # am Anfang sind Kommentare.

Welche Datei der Broker liest, sagt man ihm beim Start:
`bin/kafka-server-start.sh config/server.properties`.
Er liest sie **nur beim Start**.
Ändert man danach etwas in der Datei, merkt der laufende Broker davon nichts, erst nach einem Neustart.

Was nicht in der Datei steht, hat seinen **Standardwert**.
Die Standardwerte stehen in der Kafka-Dokumentation, bei jeder Einstellung unter "Default".
In der Datei stehen deshalb nur die Werte, die man anders haben will, und die, für die es keinen Standard gibt.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Gibt es eine Vorlage für die Datei?**
Ja. Das Kafka-Archiv bringt im Ordner config Beispieldateien mit, darunter server.properties für einen Broker, der zugleich Controller ist. Sie sind ausführlich kommentiert. Man kopiert sie und passt die Werte an.

**Muss man Kafka nach jeder Änderung neu starten?**
Für Änderungen in der Datei ja. Viele Einstellungen kann man aber auch im laufenden Betrieb zentral ändern, ohne Neustart. Das kommt gleich in Einschub 4.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Start mit `bin/kafka-server-start.sh config/server.properties`: Kafka 4.1, Quickstart. Format der Datei (Java-Properties, `name=wert`, # für Kommentare) und Standardwerte je Einstellung: Kafka 4.1, Documentation, Broker Configs. Beispieldateien im Ordner config des Archivs: Kafka 4.1, Quickstart.

</div>

## Einschub 2: Die Datei von Broker 1

<div style="background-color:#fff4e5; padding:0.8em 1em;">

**Kann entfallen.** Die Zeilen besprecht ihr im Durchlauf, Teil B, Schritt 8, an der eigenen Datei. Weiter bei "Einschub 3: Drei Server, drei Dateien".

</div>

### Auf der Folie

```
process.roles=broker,controller
node.id=1
controller.quorum.voters=1@kafka1:9093,2@kafka2:9093,3@kafka3:9093
listeners=INTERNAL://:9092,CONTROLLER://:9093,HOST://:19092
advertised.listeners=INTERNAL://kafka1:9092,HOST://localhost:19092
listener.security.protocol.map=CONTROLLER:PLAINTEXT,INTERNAL:PLAINTEXT,HOST:PLAINTEXT
controller.listener.names=CONTROLLER
inter.broker.listener.name=INTERNAL
log.dirs=/var/lib/kafka/data
default.replication.factor=3
min.insync.replicas=2
offsets.topic.replication.factor=3
transaction.state.log.replication.factor=3
transaction.state.log.min.isr=2
group.initial.rebalance.delay.ms=0
```

### Vortrag

So sieht die server.properties von Broker 1 in unserem Cluster aus.
Genau diese Werte hat der Broker, mit dem wir gleich arbeiten.
Wir gehen sie in Gruppen durch.

**Wer bin ich?**
`process.roles=broker,controller` heißt: Dieser Kafka ist Broker und zugleich Controller, wie in kleinen Clustern üblich.
`node.id=1` ist seine Nummer im Cluster.
Jeder Broker braucht eine andere Nummer.
Das ist die Nummer, die wir später in den Spalten Leader, Replicas und Isr sehen.

**Wo sind die Controller?**
`controller.quorum.voters` zählt alle Controller des Clusters auf: Nummer, Name und Port.
Hier sind es drei, unsere drei Broker, jeweils auf Port 9093.
Über diese Liste finden sich die Controller und wählen untereinander, wer führt.
Diese Zeile ist auf allen drei Brokern gleich.

**Wo höre ich zu?**
`listeners` sind die Zugänge, an denen der Broker Verbindungen annimmt.
Jeder Zugang hat einen frei gewählten Namen und einen Port.
INTERNAL auf 9092 ist der Zugang für die Container, HOST auf 19092 der für die Instanz, die zwei Zugänge von eben.
CONTROLLER auf 9093 ist der Zugang, über den die Controller miteinander sprechen.

**Unter welcher Adresse erreicht man mich?**
`advertised.listeners` ist die Adresse, die der Broker den Clients **mitteilt**.
Wer über INTERNAL fragt, bekommt kafka1:9092 zurück, wer über HOST fragt, localhost:19092.
Das ist der Grund, warum ein Client nur einen Startpunkt braucht: Der Broker nennt ihm die Adressen.

`listener.security.protocol.map` legt für jeden Zugang fest, wie gesichert er ist.
PLAINTEXT heißt: unverschlüsselt und ohne Anmeldung, für den Kurs.
Im Betrieb steht dort zum Beispiel SSL für verschlüsselte Verbindungen.
`controller.listener.names` sagt, welcher Zugang den Controllern gehört, `inter.broker.listener.name`, über welchen die Broker sich gegenseitig Daten schicken, etwa beim Replizieren.

**Wo liegen meine Daten?**
`log.dirs` ist der Ordner für die Daten.
Darin bekommt jede Partition, von der dieser Broker ein Exemplar hat, einen eigenen Ordner.
Im Durchlauf schauen wir in Schritt 18 hinein.

**Vorgaben für Topics und Gruppen:**
`default.replication.factor=3`: Wer beim Anlegen eines Topics keinen Replication Factor angibt, bekommt drei Exemplare.
`min.insync.replicas=2`: Mindestens zwei Exemplare müssen eine Message haben, bevor sie als sicher gilt. Das kommt in Kapitel 2 und 4 ausführlich.
`offsets.topic.replication.factor=3` gilt für das Topic __consumer_offsets, in dem Kafka die Lesestellen der Gruppen speichert. Wir sehen es gleich in der Liste der Topics.
Die beiden Zeilen mit transaction.state.log gelten für ein ähnliches internes Topic für Transaktionen, Thema von Kapitel 5.
`group.initial.rebalance.delay.ms=0`: Wenn eine Consumer Group neu entsteht, wartet Kafka normalerweise 3 Sekunden, ob noch weitere Consumer dazukommen, bevor es die Partitionen verteilt. Im Kurs wollen wir nicht warten, deshalb 0.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Warum zwei Einstellungen für Adressen, listeners und advertised.listeners?**
listeners sagt, wo der Broker zuhört, auf seinem eigenen Rechner. advertised.listeners sagt, unter welcher Adresse andere ihn erreichen. Das kann verschieden sein, etwa wenn ein Rechner im Netz unter einem anderen Namen bekannt ist, als er selbst weiß. Stimmt advertised.listeners nicht, verbindet sich ein Client zwar mit dem Startpunkt, findet die Broker danach aber nicht.

**Wo steht, welcher Server welche Partitionen hat?**
Nicht in der Datei. Das verwalten die Controller, und sie speichern es in ihren eigenen Daten. Die Datei sagt nur, wie der Broker selbst eingestellt ist.

**Warum steht nirgends die Kennung des Clusters?**
Die Kennung wird beim ersten Vorbereiten des Datenverzeichnisses in dieses Verzeichnis geschrieben, mit kafka-storage.sh format, siehe den Kasten zu Schritt 4. Der Broker liest sie beim Start von dort.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Werte aus compose.yaml der Kursumgebung (gemeinsamer Block x-kafka-env und Block kafka1), übersetzt nach der Regel in Einschub 5. Bedeutung der Einstellungen process.roles, node.id, controller.quorum.voters, listeners, advertised.listeners, listener.security.protocol.map, controller.listener.names, inter.broker.listener.name, log.dirs, default.replication.factor, min.insync.replicas, offsets.topic.replication.factor, transaction.state.log.replication.factor, transaction.state.log.min.isr, group.initial.rebalance.delay.ms (Standardwert 3000): Kafka 4.1, Documentation, Broker Configs, und KRaft (controller.quorum.voters). Cluster-Kennung im Datenverzeichnis über kafka-storage.sh format: Kafka 4.1, KRaft, Provisioning Nodes.

</div>

## Einschub 3: Drei Server, drei Dateien

### Auf der Folie

| Zeile | Broker 1 | Broker 2 | Broker 3 |
|---|---|---|---|
| node.id | 1 | 2 | 3 |
| listeners | ...HOST://:19092 | ...HOST://:29092 | ...HOST://:39092 |
| advertised.listeners | kafka1:9092, localhost:19092 | kafka2:9092, localhost:29092 | kafka3:9092, localhost:39092 |
| alle anderen Zeilen | gleich | gleich | gleich |

### Vortrag

Jeder der drei Server hat seine **eigene** server.properties.
Die meisten Zeilen sind auf allen drei gleich.
**Verschieden** sind nur die Zeilen, die den Broker selbst betreffen: seine Nummer und seine Adressen.

Ist eine gemeinsame Zeile auf einem Server anders als auf den anderen, verhält sich der Cluster uneinheitlich.
Steht zum Beispiel min.insync.replicas auf einem Broker auf 1, gilt für Partitionen, deren Leader dort liegt, eine schwächere Regel.
Deshalb pflegt man diese Dateien im Betrieb nicht von Hand auf jedem Server.
Man erzeugt sie aus **einer Vorlage**, mit einem Werkzeug zur Verwaltung von Servern, zum Beispiel Ansible.
Die Vorlage enthält die gemeinsamen Zeilen, und nur Nummer und Adressen werden je Server eingesetzt.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Was passiert, wenn zwei Broker dieselbe node.id haben?**
Der zweite kann sich nicht beim Cluster anmelden, weil die Nummer schon vergeben ist. Die Nummer ist eindeutig, so wie eine Hausnummer in einer Straße.

**Was ist Ansible?**
Ein Werkzeug, das Einstellungen und Dateien auf viele Server gleichzeitig verteilt, nach einer Beschreibung, die man einmal schreibt. Es ist nicht Teil von Kafka. Andere Werkzeuge dieser Art sind Puppet oder Chef. In Kubernetes übernimmt das ein Operator, für Kafka etwa Strimzi.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Unterschiede je Broker aus compose.yaml der Kursumgebung (Blöcke kafka1 bis kafka3). node.id eindeutig im Cluster: Kafka 4.1, Broker Configs, node.id. Verwaltung mit Vorlagen über Werkzeuge wie Ansible: allgemeine Betriebspraxis, keine Kafka-Funktion.

</div>

## Einschub 4: Was man zentral ändert

### Auf der Folie

| Ebene | Wo eingestellt | Beispiel |
|---|---|---|
| Broker, beim Start | server.properties je Server | node.id, listeners, log.dirs |
| Broker, im Betrieb für alle | `kafka-configs.sh --entity-type brokers --entity-default` | min.insync.replicas |
| Topic | beim Anlegen oder mit `kafka-configs.sh --entity-type topics` | retention.ms |
| Client | im Programm | bootstrap.servers, acks |

### Vortrag

Nicht alles muss man in die Datei schreiben und neu starten.
Es gibt vier Stellen, an denen Einstellungen leben.

**Erstens: server.properties.**
Was der Broker zum Starten braucht, steht dort: seine Nummer, seine Adressen, sein Datenordner.
Das ändert man nur mit Neustart.

**Zweitens: zentral für alle Broker, im laufenden Betrieb.**
Viele Broker-Einstellungen kann man mit dem Werkzeug **kafka-configs.sh** für den ganzen Cluster ändern, ohne Neustart.
Der Wert wird im Cluster gespeichert, nicht in einer Datei, und gilt sofort für alle Broker.
Er hat Vorrang vor dem Wert in server.properties.
Welche Einstellungen das können, steht in der Kafka-Dokumentation bei jeder Einstellung unter "Update Mode": **read-only** heißt nur über die Datei mit Neustart, **cluster-wide** heißt zentral änderbar.

**Drittens: je Topic.**
Ein Topic kann eigene Werte haben, etwa eine eigene Retention.
Man setzt sie beim Anlegen oder später mit kafka-configs.sh.
Hat ein Topic keinen eigenen Wert, gilt der des Brokers.
Im Durchlauf sehen wir in Schritt 26 nach, welche Retention das Topic klicks hat. Geändert wird sie in Kapitel 2.

**Viertens: im Client.**
Producer und Consumer stellen sich in ihrem Programm selbst ein, etwa an welchen Broker sie sich wenden und wie lange sie auf Bestätigung warten.
Das sehen wir in Kapitel 2.

Für den Betrieb heißt das: Die Datei legt das Gerüst fest, die laufenden Änderungen macht man zentral.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Wie sieht so eine zentrale Änderung aus?**
`bin/kafka-configs.sh --bootstrap-server kafka1:9092 --alter --entity-type brokers --entity-default --add-config min.insync.replicas=2`. `--entity-default` heißt: für alle Broker. Mit `--entity-name 1` statt dessen nur für Broker 1. Mit `--describe` statt `--alter` sieht man die aktuellen Werte.

**Woher weiß ich, woher ein Wert gerade kommt?**
kafka-configs.sh mit `--describe` nennt bei jedem Wert die Quelle. STATIC_BROKER_CONFIG heißt: aus server.properties. DYNAMIC_DEFAULT_BROKER_CONFIG heißt: zentral für alle Broker gesetzt. DYNAMIC_TOPIC_CONFIG heißt: für dieses Topic gesetzt. Das sehen wir in Kapitel 2.

**Was gilt, wenn ein Wert an mehreren Stellen steht?**
Der speziellere gewinnt: ein Wert für ein Topic vor dem zentralen Wert, der zentrale vor dem aus server.properties, der vor dem Standardwert.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Update Mode read-only, per-broker, cluster-wide und Änderung mit kafka-configs.sh `--entity-default` und `--entity-name`: Kafka 4.1, Documentation, Broker Configs, "Updating Broker Configs". Reihenfolge der Quellen (dynamic per-broker, dynamic cluster-wide default, static aus server.properties, Kafka-Standard): ebenda. Topic-Einstellungen beim Anlegen oder mit kafka-configs.sh: Kafka 4.1, Topic-Level Configs. Quellen STATIC_BROKER_CONFIG und DYNAMIC_DEFAULT_BROKER_CONFIG: Ausgabe von kafka-configs.sh `--describe`, Kapitel 2, Schritt 55 bis 58.

</div>

## Einschub 5: Und in der Kursumgebung?

<div style="background-color:#fff4e5; padding:0.8em 1em;">

**Kann entfallen.** Das zeigt der Durchlauf, Teil B, Schritt 6, an compose.yaml. Weiter bei "Die Dateien für Kapitel 1".

</div>

### Auf der Folie

| compose.yaml | server.properties |
|---|---|
| `KAFKA_NODE_ID: 1` | `node.id=1` |
| `KAFKA_MIN_INSYNC_REPLICAS: 2` | `min.insync.replicas=2` |
| `KAFKA_LOG_DIRS: /var/lib/kafka/data` | `log.dirs=/var/lib/kafka/data` |

- gemeinsamer Block für alle drei Broker: die gleichen Zeilen
- Block je Broker: Nummer und Adressen

### Vortrag

In der Kursumgebung schreibt niemand die drei Dateien von Hand.
Die Werte stehen in **compose.yaml**, der Beschreibung der Container.
Beim Start eines Broker-Containers schreibt das Startskript daraus seine server.properties, und Kafka liest sie wie auf jedem Server.

Die Übersetzung folgt einer festen Regel.
Vorne steht **KAFKA_**, dann der Name der Einstellung in Großbuchstaben, **Punkte werden zu Unterstrichen**.
Aus `min.insync.replicas` wird so `KAFKA_MIN_INSYNC_REPLICAS`.

compose.yaml ist dabei genau so aufgeteilt wie die drei Dateien.
Ein **gemeinsamer Block** enthält die Zeilen, die auf allen Brokern gleich sind.
Jeder Broker hat dazu einen **eigenen Block** mit Nummer und Adressen.
Das ist dieselbe Idee wie die Vorlage für Ansible: einmal das Gemeinsame, je Server das Eigene.

Wir ändern im Kurs nichts in compose.yaml.
Was wir ändern, ändern wir mit den Werkzeugen von Kafka, zentral, wie im Betrieb.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und wenn ein Name selbst einen Unterstrich oder Bindestrich hat?**
Dann gilt: Unterstrich wird doppelter Unterstrich, Bindestrich wird dreifacher Unterstrich. Bei den Einstellungen im Kurs kommt das nicht vor.

**Was steht noch in compose.yaml, das keine Kafka-Einstellung ist?**
CLUSTER_ID ist die Kennung, mit der das Startskript das Datenverzeichnis formatiert, wie `kafka-storage.sh format --cluster-id` auf einem Server. KAFKA_HEAP_OPTS legt fest, wie viel Arbeitsspeicher Java bekommt, auf einem Server setzt man dieselbe Variable vor dem Start oder in der Dienstdatei. KAFKA_OPTS hängt das Messwerkzeug für Kapitel 6 an. Alle drei sind Variablen, die kafka-server-start.sh auch auf einem Server auswertet, keine Zeilen in server.properties.

**Kann man die fertige Datei im Container ansehen?**
Ja, in einer Shell im Container kafka1 mit `cat /opt/kafka/config/server.properties`. Ändern bringt nichts: Beim nächsten Start schreibt das Startskript sie neu aus compose.yaml.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Startskript des Images apache/kafka 4.1.0 (docker/jvm/launch im Kafka-Repository): erzeugt /opt/kafka/config/server.properties und startet mit `exec /opt/kafka/bin/kafka-server-start.sh /opt/kafka/config/server.properties`. Übersetzungsregel für Umgebungsvariablen (Präfix KAFKA_, Punkt zu Unterstrich, Unterstrich zu doppeltem, Bindestrich zu dreifachem Unterstrich): Kafka-Repository, docker/examples/README.md. KAFKA_HEAP_OPTS und KAFKA_OPTS werden von kafka-run-class.sh ausgewertet: bin/kafka-run-class.sh. Noch nicht in der Kursumgebung geprüft: Inhalt von /opt/kafka/config/server.properties im laufenden Container (siehe "Vor dem Kurs zu prüfen" in kapitel01-skript.md).

</div>

## Die Dateien für Kapitel 1

<div style="background-color:#fff4e5; padding:0.8em 1em;">

**Für dich, vor Kursbeginn**

Wann: am Morgen von Tag 1, vor 9 Uhr.
Satz an Claude: "Prüf, ob die Kursumgebung auf allen Servern läuft."
Claude prüft auf jeder Maschine, ob ~/kafka-kurs/lab da ist und alle Container laufen. Eingerichtet ist die Kursumgebung seit 14.12.2026. Die Ordner python und nifi sind leer bis auf die virtuelle Umgebung für Python: Die Dateien jedes Kapitels legt Claude erst hin, wenn du es am Anfang des Kapitels sagst, im Abschnitt "Die Dateien für Kapitel N". Ein Repository gibt es nicht, es wird nichts heruntergeladen.


</div>

### Auf der Folie

Ordner auf Ihrer Instanz: ~/kafka-kurs/lab

| Datei oder Ordner | Wozu | Wann |
|---|---|---|
| compose.yaml | beschreibt die Container: drei Broker, cli mit den Werkzeugen, Kafka UI und die Dienste für später | Kapitel 1, Durchlauf |
| .env | die Versionen der Programme, das Passwort für NiFi | Kapitel 3 |
| python | Programme, die mit Kafka sprechen; jetzt noch leer, die Programme kommen mit Kapitel 2, 3, 4 und 5 dazu | ab Kapitel 2 |
| nifi | Bestelldatei und fertige Flüsse für NiFi; jetzt noch leer, die Dateien kommen mit Kapitel 3 dazu | Kapitel 3 |
| data | Ordner, den die Container cli, connect und nifi als /data sehen | Kapitel 3 und 4 |
| monitoring, connect | Einstellungen für Prometheus und Kafka Connect | Kapitel 6 und 7 |

### Vortrag

Bis jetzt war alles Theorie.
Ab jetzt arbeiten Sie an einem echten Cluster.
Jede und jeder hat eine eigene Instanz, darauf läuft die Kursumgebung, vorbereitet und gestartet.
Alles, was wir in den zwei Tagen brauchen, liegt im Ordner kafka-kurs/lab.
Heute im ersten Durchlauf brauchen wir davon nur den Cluster selbst.

Das Ziel der Übungen in diesem Kapitel: Sie sehen jeden Begriff von eben am laufenden Cluster.
Ein Topic anlegen und seine Partitionen ansehen, Messages schreiben und lesen, den Offset einer Gruppe sehen, eine Partition als Datei auf der Platte finden, die Retention nachschlagen.
Dafür nehmen wir nur die Werkzeuge, die Kafka mitbringt, genau so wie auf einem Server.

### Zeigen

Auf deiner Instanz im Terminal, im Ordner ~/kafka-kurs/lab:

```bash
ls -A
```

```
.env  README.md  compose.yaml  connect  data  monitoring  nifi  python
```

Die Teilnehmenden machen dasselbe gleich in Schritt 3.

## Folie 22: Durchlauf: die Umgebung starten

### Auf der Folie

| Teil | Was wir erreichen wollen |
|---|---|
| A | auf der Instanz arbeiten, Material ist dort |
| B | worauf Sie arbeiten: die Umgebung läuft, was jeder Container ist, wie ein Broker eingestellt ist |
| C | die Kafka UI zeigt den Cluster |
| D | in der Shell mit Kafka arbeiten, eine erste Antwort aus dem Cluster |

### Vortrag

Jetzt gehen Sie auf Ihre Instanz.
Wir prüfen zuerst, dass alles läuft, und geben dann die ersten Befehle an Kafka.
Jeder Teil hat ein **Ziel**, und jeder Schritt sagt, **wozu** er dient.

### Vorher: VS Code für die Verbindung einrichten

Was wir erreichen wollen: VS Code auf Ihrem Arbeitsplatz kann sich mit Ihrer Instanz verbinden.

Wozu: Alles im Kurs läuft auf der Instanz, VS Code ist Ihr Zugang dorthin.

**Die Erweiterung "Remote - SSH" installieren:** in VS Code links auf das Symbol "Extensions" klicken, oder Strg+Umschalt+X. Oben im Suchfeld `Remote - SSH` eingeben. Den Eintrag "Remote - SSH" von Microsoft wählen und auf "Install" klicken.

Zu sehen: Unten links in VS Code erscheint das Symbol "Open a Remote Window" (`><`).

**Prüfen, ob Windows SSH mitbringt:** Die Erweiterung benutzt das SSH-Programm von Windows. In der Eingabeaufforderung von Windows `ssh -V` eingeben. Steht dort eine Versionsnummer mit OpenSSH, ist alles da. Meldet Windows, dass der Befehl nicht gefunden wurde: in den Windows-Einstellungen unter "Optionale Features" den "OpenSSH-Client" hinzufügen, bei Windows 10 unter Apps, bei Windows 11 unter System. Dafür braucht es Administratorrechte, sonst die IT des Arbeitsplatzes fragen.

Dann weiter mit Teil A.

### Teil A: Verbinden

Was wir erreichen wollen: Sie arbeiten in VS Code auf Ihrer Instanz, im Ordner der Kursumgebung.

Wozu: Alles im Kurs läuft auf der Instanz. Die Kursumgebung ist dort schon eingerichtet und gestartet.

**Schritt 1:** Um auf der Instanz zu arbeiten: in VS Code unten links auf das Symbol "Open a Remote Window" (`><`) klicken, "Connect to Host..." wählen und eingeben:

```
BENUTZER@IP-DER-INSTANZ
```

<div style="background-color:#fff4e5; padding:0.8em 1em;">

**Für dich:** Jetzt im Chat schicken, jeder Person ihre Zeile. Benutzer ist überall `ubuntu`. Die beiden Teilnehmenden haben dasselbe Passwort, deins ist ein anderes.

| Wer | IP | Passwort |
|---|---|---|
| du | 52.29.119.241 | `wVeSuRmk` |
| Teilnehmer/in 1 | 63.183.159.84 | `rpefsntx` |
| Teilnehmer/in 2 | 52.28.127.107 | `rpefsntx` |

</div>

Bei der Frage nach dem Betriebssystem "Linux" wählen. Beim ersten Verbinden fragt VS Code, ob Sie dem Fingerabdruck der Instanz vertrauen: "Continue". Dann das Passwort eingeben.

Zu sehen: Unten links steht "SSH:" und die IP-Adresse.

Dann den Ordner der Kursumgebung öffnen, damit Sie seine Dateien im Editor sehen: Menü "File" > "Open Folder...". Oben in VS Code erscheint eine Eingabezeile für einen Pfad auf der Instanz, nicht das Dateifenster von Windows. Dort eingeben

```
/home/BENUTZER/kafka-kurs/lab
```

und "OK". BENUTZER wie eben. Fragt VS Code, ob Sie den Autoren der Dateien vertrauen, "Yes, I trust the authors" wählen. Fragt es noch einmal nach dem Passwort, dasselbe wie eben.

Zu sehen: Links im Explorer von VS Code der Ordner LAB mit compose.yaml und den Ordnern connect, data, monitoring, nifi und python. Ein Klick auf eine Datei zeigt sie im Editor, zum Beispiel compose.yaml. Die Ordner nifi und python sind noch leer. Dort kommen in den nächsten Kapiteln Dateien dazu, und sie erscheinen hier von selbst.

**Schritt 2:** Um Befehle auf der Instanz einzugeben: Menü "Terminal" > "New Terminal".

**Schritt 3:** Um in den Ordner der Kursumgebung zu wechseln und ihn anzusehen:

```bash
cd ~/kafka-kurs/lab
ls -A
```

Sollwert:

```
.env  README.md  compose.yaml  connect  data  monitoring  nifi  python
```

- `cd ~/kafka-kurs/lab` wechselt in den Ordner der Kursumgebung. Ist der Ordner in VS Code geöffnet, startet das Terminal schon dort, dann ändert der Befehl nichts.
- `ls -A` listet den Ordner, auch versteckte Dateien wie .env.

Was in dem Ordner liegt:

| Eintrag | Wofür |
|---|---|
| compose.yaml | die Beschreibung aller Container der Kursumgebung, in Schritt 6 sehen Sie hinein |
| .env | die Versionen der Programme, etwa KAFKA_VERSION=4.1.0, und die Zugangsdaten für NiFi und Grafana |
| README.md | eine Kurzbeschreibung der Umgebung, auf Englisch |
| connect | die Einstellungen für Kafka Connect, Kapitel 7 |
| data | ein Austauschordner: Die Container cli, connect und nifi sehen ihn unter /data, Kapitel 3 |
| monitoring | die Einstellungen für Prometheus, Grafana und das Messwerkzeug der Broker, Kapitel 6 |
| nifi | noch leer, die Dateien kommen mit Kapitel 3 |
| python | noch leer bis auf die Python-Umgebung, die Programme kommen mit Kapitel 2 |

### Teil B: Worauf Sie arbeiten

<div style="background-color:#fff4e5; padding:0.8em 1em;">

**Für dich: Zeit für Teil B**

Dauer: etwa 15 Minuten, davon Schritt 8 mit der Tabelle etwa 7.
Ausgleich: Die Einschübe "Die Datei von Broker 1" und "Und in der Kursumgebung?" sind als "Kann entfallen" markiert, ihr Inhalt kommt hier am eigenen Broker.
Abkürzung, wenn es eng wird: Schritt 7 weglassen, in Schritt 6 nur x-kafka-env und den Block kafka1 zeigen.

</div>

Was wir erreichen wollen: Die Umgebung läuft, und Sie wissen, woraus sie besteht: welchem Server eines echten Betriebs jeder Container entspricht, wie Kafka auf einem Broker installiert ist und wie der Broker eingestellt ist.

Wozu: Alle Befehle danach arbeiten mit diesen Teilen. Wer weiß, was dort liegt, versteht, was ein Befehl tut.

**Schritt 4:** Um sicherzugehen, dass alle Container laufen:

```bash
docker compose up -d
```

- `docker compose` ist das Werkzeug von Docker, das mehrere Container nach der Beschreibung in compose.yaml verwaltet. Es liest die Datei im aktuellen Ordner, deshalb vorher `cd ~/kafka-kurs/lab` aus Schritt 3.
- `up` heißt: alle Container starten, die noch nicht laufen. Was schon läuft, bleibt unverändert.
- `-d` heißt: im Hintergrund. Die Container laufen weiter, und das Terminal ist wieder frei.

Zu sehen:

| Meldung | Bedeutung |
|---|---|
| `Container ... Running` | Container läuft schon |
| `Container lab-jmx-agent-1 Started`, `Exited` | Hilfscontainer prüft kurz, ob das Messwerkzeug für die Broker da ist, und beendet sich |
| `Container lab-kafka1-1 Healthy` | Broker antwortet |

Denselben Befehl braucht man, wenn die Instanz neu gestartet wurde. Dann steht bei den Containern `Started` statt `Running`.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und direkt auf Kafka, ohne Docker?**
Auf drei Servern ist Kafka installiert, etwa unter /opt/kafka, das ausgepackte Archiv von kafka.apache.org. Jeder Server hat seine eigene Datei config/server.properties mit den Einstellungen seines Brokers.
Vor dem allerersten Start eines neuen Clusters erzeugt man einmal eine Kennung für den Cluster, mit `bin/kafka-storage.sh random-uuid`. Mit ihr bereitet man auf jedem Server das Datenverzeichnis vor: `bin/kafka-storage.sh format --cluster-id KENNUNG --config config/server.properties`. Ohne diesen Schritt startet ein Broker nicht.
Dann startet man auf jedem Server den Broker: `bin/kafka-server-start.sh -daemon config/server.properties`, `-daemon` heißt im Hintergrund. Ist Kafka als Dienst eingerichtet, stattdessen `systemctl start kafka`. Eine fertige Dienstdatei bringt Kafka nicht mit, die richtet der Betrieb selbst ein.
Warum `docker compose up -d` dasselbe tut: Jeder Broker-Container ist ein solcher Server. Beim Start schreibt das Startskript des Kafka-Images zuerst die Datei /opt/kafka/config/server.properties, aus den Einstellungen in compose.yaml. Dann formatiert es das Datenverzeichnis mit der Kennung aus compose.yaml, beim ersten Start; ist es schon formatiert, überspringt es den Schritt. Zuletzt ruft es `kafka-server-start.sh /opt/kafka/config/server.properties` auf, denselben Befehl wie oben. Docker nimmt uns also das Tippen auf drei Servern ab, die Schritte sind dieselben.
Die übrigen Container, Kafka UI, NiFi und so weiter, sind eigene Programme neben Kafka. Auf Servern liefen sie auf eigenen Rechnern oder gar nicht.

</div>

**Schritt 5:** Um zu prüfen, ob alle Container gestartet sind und die Broker antworten:

```bash
docker compose ps -a
```

- `ps` listet die Container mit ihrem Zustand.
- `-a` nimmt auch beendete Container dazu, hier den Hilfscontainer.

Sollwert, Spalten SERVICE und STATUS:

| SERVICE | STATUS |
|---|---|
| kafka1, kafka2, kafka3 | Up ... (healthy) |
| cli, connect, grafana, kafka-ui, nifi, prometheus, schema-registry | Up ... |
| jmx-agent | Exited (0) |

(healthy) heißt: Docker hat den Broker gefragt, und er hat geantwortet. Steht dort "(health: starting)", eine halbe Minute warten und wiederholen.
Exited (0) beim Hilfscontainer ist richtig: ohne Fehler beendet.

Jeder Container steht für einen Rechner, wie es ihn in einem echten Betrieb mit Kafka gibt:

| Container | In einem echten Betrieb | Im Kurs |
|---|---|---|
| kafka1, kafka2, kafka3 | drei Server, auf jedem ist Kafka installiert und läuft als Broker und zugleich als Controller | der Cluster, ab Kapitel 1 |
| cli | ein Rechner für die Verwaltung, auf dem Kafka nur wegen der Werkzeuge in bin/ liegt; dort läuft kein Broker | die Werkzeuge, ab Kapitel 1 |
| (kein Container) | ein Server, auf dem eine Anwendung läuft, die schreibt oder liest | die Instanz selbst, dort laufen die Python-Programme ab Kapitel 2 |
| kafka-ui | eine Weboberfläche, ein eigenes Programm, nicht Teil von Kafka | ab Kapitel 1 |
| nifi | Apache NiFi, ein eigenes Programm für Datenflüsse | Kapitel 3 |
| prometheus, grafana | die Server für das Monitoring | Kapitel 6 |
| connect | Server mit Kafka Connect, das gehört zu Apache Kafka | Kapitel 7 |
| schema-registry | eine Schema Registry, ein eigenes Programm von Confluent | Kapitel 7 |
| jmx-agent | kein Gegenstück, ein Hilfscontainer der Kursumgebung | - |

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und direkt auf Kafka, ohne Docker?**
Ob der Broker läuft, zeigt auf dem Server `systemctl status kafka`, wenn Kafka als Dienst eingerichtet ist. Ohne Dienst sucht man den Prozess: `ps aux | grep kafka.Kafka`, Kafka läuft als Java-Programm mit diesem Namen.
Ob er auch antwortet, prüft man mit einem Werkzeug von Kafka: `bin/kafka-broker-api-versions.sh --bootstrap-server SERVER:9092` gibt eine lange Liste aus, wenn der Broker erreichbar ist.
Warum `docker compose ps -a` dasselbe zeigt: Up heißt, das Hauptprogramm des Containers läuft, und das ist beim Broker Kafka selbst. Für (healthy) fragt Docker alle 10 Sekunden, ob der Broker auf Port 9092 eine Verbindung annimmt, so steht es in compose.yaml. Das ist eine einfachere Form der Prüfung mit kafka-broker-api-versions.sh.

</div>

**Schritt 6:** Um zu sehen, wie die Kursumgebung beschrieben ist: links im Explorer von VS Code auf compose.yaml klicken.

Worauf achten, von oben nach unten:

- **x-kafka-common:** was alle drei Broker-Container gemeinsam haben, vor allem `image`, das Programm im Container: apache/kafka in der Version aus .env.
- **x-kafka-env:** die Einstellungen, die für alle drei Broker gleich sind. Fast jede Zeile, die mit KAFKA_ beginnt, ist eine Einstellung von Kafka. Ausnahmen sind KAFKA_HEAP_OPTS und KAFKA_OPTS, sie betreffen Java, siehe Schritt 8. Beim Start wird daraus eine Zeile in der Datei server.properties des Brokers, die Sie in Schritt 8 sehen. Die Regel: KAFKA_ fällt weg, der Rest wird klein geschrieben, aus _ wird ein Punkt. Aus `KAFKA_LOG_DIRS` wird `log.dirs`.
- **services:** ein Block je Container, mit den Namen aus Schritt 5.
- **Block kafka1:** `<<: *kafka-common` holt den gemeinsamen Teil herein. `ports` macht den Broker auf der Instanz unter Port 19092 erreichbar. Unter `environment` holt `<<: *kafka-env` den gemeinsamen Block herein, dazu kommen KAFKA_NODE_ID und die beiden Zeilen mit den Adressen. Darin, im Namen (`hostname`) und im Port unterscheiden sich kafka1, kafka2 und kafka3: 19092, 29092, 39092.
- **Block cli:** dasselbe Programm apache/kafka, aber statt des Brokers startet `sleep infinity`, ein Befehl, der nichts tut und nie endet. So läuft der Container, ohne dass darin ein Broker läuft, und Sie können die Werkzeuge darin benutzen.

**Schritt 7:** Um zu sehen, wie Kafka auf dem Server von Broker 1 installiert ist:

```bash
docker compose exec kafka1 ls /opt/kafka
```

- `docker compose exec kafka1` führt den Befehl dahinter im Container kafka1 aus. Das ist so, als meldete man sich auf Server 1 an und gäbe ihn dort ein.
- `ls /opt/kafka` listet den Ordner, in dem Kafka liegt.

Sollwert:

```
LICENSE  NOTICE  bin  config  kafka.jsa  libs  licenses  logs  site-docs  storage.jsa
```

| Eintrag | Was darin liegt |
|---|---|
| bin | die Werkzeuge und Startskripte, etwa kafka-server-start.sh und kafka-topics.sh |
| config | die Dateien mit Einstellungen, darunter server.properties |
| libs | das Programm Kafka selbst, Kafka ist in Java geschrieben |
| logs | Dateien mit Meldungen des Brokers, hier controller.log |
| site-docs | die Dokumentation |
| LICENSE, NOTICE, licenses | die Lizenzen |
| kafka.jsa, storage.jsa | nur im Docker-Image: vorbereitete Dateien, mit denen Java schneller startet |

Bis auf die beiden .jsa-Dateien und den Ordner logs, den Kafka beim Start anlegt, ist das genau das Archiv, das man von kafka.apache.org herunterlädt und auf einem Server auspackt.

**Schritt 8:** Um zu sehen, mit welchen Einstellungen Broker 1 läuft:

```bash
docker compose exec kafka1 cat /opt/kafka/config/server.properties
```

- `cat` gibt den Inhalt einer Datei aus.

Sollwert, die Reihenfolge der Zeilen kann anders sein:

```
advertised.listeners=INTERNAL://kafka1:9092,HOST://localhost:19092
listeners=INTERNAL://:9092,CONTROLLER://:9093,HOST://:19092
transaction.state.log.min.isr=2
controller.quorum.voters=1@kafka1:9093,2@kafka2:9093,3@kafka3:9093
transaction.state.log.replication.factor=3
node.id=1
listener.security.protocol.map=CONTROLLER:PLAINTEXT,INTERNAL:PLAINTEXT,HOST:PLAINTEXT
inter.broker.listener.name=INTERNAL
controller.listener.names=CONTROLLER
offsets.topic.replication.factor=3
group.initial.rebalance.delay.ms=0
process.roles=broker,controller
min.insync.replicas=2
log.dirs=/var/lib/kafka/data
default.replication.factor=3
```

Das ist die Datei, die Kafka beim Start liest. Jede Zeile ist eine Einstellung, `name=wert`. Was jede bewirkt, nach Fragen geordnet:

| Frage | Zeile | Was sie bewirkt | Ohne die Zeile |
|---|---|---|---|
| Wer bin ich? | process.roles=broker,controller | Dieser Kafka ist Broker, er speichert Messages und bedient Producer und Consumer. Und er ist Controller, er verwaltet, welche Broker, Topics und Partitionen es gibt. | muss gesetzt sein |
| | node.id=1 | die Nummer im Cluster. Diese Nummer zeigt Kafka später in Schritt 15 bei jeder Partition. Broker 2 hat die 2, Broker 3 die 3. | muss gesetzt sein |
| Wo sind die Controller? | controller.quorum.voters | alle Controller des Clusters: Nummer@Name:Port. Sie wählen untereinander, wer führt. | muss gesetzt sein, oder stattdessen controller.quorum.bootstrap.servers, für Controller, die man im Betrieb ändern kann |
| Wo höre ich zu? | listeners | die Zugänge, an denen der Broker Verbindungen annimmt: INTERNAL auf 9092 für die Container, CONTROLLER auf 9093 für alle Verbindungen zu den Controllern, HOST auf 19092 für Programme auf der Instanz | ein einziger Zugang auf Port 9092 |
| Wie erreicht man mich? | advertised.listeners | die Adresse, die der Broker den Clients nennt: über INTERNAL kafka1:9092, über HOST localhost:19092 | dieselbe wie bei listeners |
| | listener.security.protocol.map | wie jeder Zugang gesichert ist. PLAINTEXT heißt unverschlüsselt und ohne Anmeldung, für den Kurs. | Kafka kennt nur Zugänge, die so heißen wie ein Verfahren, etwa PLAINTEXT oder SSL. Eigene Namen wie INTERNAL brauchen diese Zeile. Nur den Namen aus controller.listener.names ordnet Kafka dann selbst PLAINTEXT zu. |
| | controller.listener.names=CONTROLLER | welcher Zugang den Controllern gehört | muss gesetzt sein |
| | inter.broker.listener.name=INTERNAL | über welchen Zugang die Broker sich gegenseitig Daten schicken, etwa beim Replizieren | der Zugang mit dem Namen PLAINTEXT |
| Wo liegen meine Daten? | log.dirs=/var/lib/kafka/data | der Ordner für die Daten, darin ein Unterordner je Partition. In Schritt 18 sehen Sie hinein. | /tmp/kafka-logs |
| Vorgaben für Topics | default.replication.factor=3 | Ein Topic, bei dem man beim Anlegen nichts angibt, bekommt 3 Exemplare. | 1 Exemplar |
| | min.insync.replicas=2 | Mindestens 2 Exemplare müssen eine Message haben, bevor sie als geschrieben gilt, wenn der Producer das verlangt. Kapitel 2 und 4. | 1 |
| Interne Topics | offsets.topic.replication.factor=3 | Exemplare von __consumer_offsets, dort speichert Kafka die Offsets der Gruppen. In Schritt 12 sehen Sie das Topic. | 3, hier nur ausdrücklich gesetzt |
| | transaction.state.log.replication.factor=3, transaction.state.log.min.isr=2 | dasselbe für das interne Topic der Transaktionen, Kapitel 5 | 3 und 2, hier nur ausdrücklich gesetzt |
| Gruppen | group.initial.rebalance.delay.ms=0 | Entsteht eine Consumer Group neu, verteilt Kafka die Partitionen sofort. | Kafka wartet 3 Sekunden, ob noch weitere Consumer dazukommen. |

Drei Zeilen aus x-kafka-env fehlen in der Datei, weil sie keine Einstellungen von Kafka sind:

- `CLUSTER_ID` ist die Kennung des Clusters. Das Startskript schreibt sie beim ersten Start einmal in den Ordner für die Daten, mit `kafka-storage.sh format`.
- `KAFKA_HEAP_OPTS` gibt Java 512 MB Arbeitsspeicher.
- `KAFKA_OPTS` lädt das Messwerkzeug für Prometheus in Java.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und direkt auf Kafka: eine Einstellung ändern?**

Auf einem Server öffnet man config/server.properties im Kafka-Ordner im Editor, ändert die Zeile und startet den Broker neu, mit `systemctl restart kafka`. Kafka liest die Datei nur beim Start.

In der Kursumgebung ändert man stattdessen die Zeile in compose.yaml und gibt `docker compose up -d` ein. Docker erzeugt dann den Container neu, und das Startskript schreibt die Datei mit dem neuen Wert. Eine Änderung direkt an der Datei im Container wäre beim nächsten Start überschrieben.

Vorsicht in der Kursumgebung: Der neu erzeugte Broker verliert dabei seine Daten, weil sein Ordner für die Daten im Container liegt. Eine Änderung in x-kafka-env trifft alle drei Broker, danach ist der Cluster leer. Auf Servern liegen die Daten auf der Platte des Servers und bleiben. Dort ändert man die Datei auf jedem Server und startet die Broker einen nach dem anderen neu, so läuft der Cluster dabei weiter.

</div>

### Teil C: Die Kafka UI

Was wir erreichen wollen: Die Kafka UI ist im Browser offen und zeigt den Cluster.

Wozu: Mit der Kafka UI sehen wir ab jetzt nach, was unsere Befehle im Cluster bewirkt haben.

**Schritt 9:** Um die Kafka UI zu öffnen, im Browser Ihres Arbeitsplatzes:

```
http://IP:8080
```

IP ist die IP-Adresse Ihrer Instanz, 8080 der Port, unter dem die Kafka UI erreichbar ist.

Die Kafka UI ist ein eigenes Programm, kafbat/kafka-ui, nicht Teil von Kafka. Sie verbindet sich wie jedes Werkzeug mit den Brokern. Womit, steht in compose.yaml im Block kafka-ui: `KAFKA_CLUSTERS_0_BOOTSTRAPSERVERS` nennt kafka1:9092, kafka2:9092 und kafka3:9092 als Startpunkte, `KAFKA_CLUSTERS_0_NAME` den angezeigten Namen training.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und direkt auf Kafka, ohne Docker?**
Die Kafka UI installiert man auf einem eigenen Rechner und trägt dort die Adressen der Broker ein.

Warum es in der Kursumgebung dasselbe ist: Der Container kafka-ui ist dieser Rechner. `ports: 8080:8080` in compose.yaml macht ihn auf der Instanz unter Port 8080 erreichbar.

</div>

Sollwert auf der Seite "Dashboard":

| Feld | Wert |
|---|---|
| Online | 1 clusters |
| Cluster name | training |
| Brokers count | 3 |
| Topics | 5 |

Steht bei Topics noch 0, eine halbe Minute warten und die Seite neu laden.

Fünf Topics, obwohl wir noch keines angelegt haben. Das klärt sich in Schritt 12.

### Teil D: In der Shell mit Kafka arbeiten

Was wir erreichen wollen: eine Shell im Container cli, und eine erste Antwort des Clusters auf einen Befehl.

Wozu: So arbeiten wir ab jetzt mit Kafka. Die Befehle sind die Werkzeuge von Kafka, wie auf jedem Server mit Kafka.

**Schritt 10:** Um im Container cli zu arbeiten:

```bash
docker compose exec cli bash
```

- `exec` heißt: in einem laufenden Container ein Programm starten.
- `cli` ist der Container.
- `bash` ist das Programm, eine Shell. Ab jetzt läuft alles, was Sie eingeben, im Container.

Sollwert, die Zeichenfolge vorne weicht ab:

```
d5f2f08f8d2d:/opt/kafka$
```

Vorne steht der Rechnername im Container, eine von Docker vergebene Kennung. Dahinter der Ordner, in dem Sie sind: **/opt/kafka**, dort ist Kafka installiert.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und direkt auf Kafka, ohne Docker?**
Man meldet sich mit ssh an einem Rechner an, auf dem Kafka installiert ist, und wechselt in den Kafka-Ordner, etwa `cd /opt/kafka`. Das kann einer der Broker sein oder ein eigener Rechner für die Verwaltung. Die Werkzeuge brauchen nur Java und das ausgepackte Kafka-Archiv, keinen laufenden Broker.
Warum `docker compose exec cli bash` dasselbe tut: Der Container cli ist so ein Verwaltungsrechner. Er enthält dieselbe Kafka-Installation unter /opt/kafka wie die Broker, aber es läuft kein Broker darin. `exec ... bash` öffnet eine Shell darin, wie die Anmeldung mit ssh. Alle Befehle ab Schritt 11 sind deshalb genau die Befehle, die man auf einem Server eingibt.

</div>

**Schritt 11:** Um zu sehen, welche Werkzeuge Kafka mitliefert:

```bash
ls bin
```

Sollwert: rund 50 Namen, darunter:

```
kafka-console-consumer.sh
kafka-console-producer.sh
kafka-consumer-groups.sh
kafka-topics.sh
```

Jedes Werkzeug ist ein Skript für eine Aufgabe. Die Namen sagen, wofür: kafka-topics für Topics, kafka-console-producer zum Schreiben von Messages, kafka-console-consumer zum Lesen, kafka-consumer-groups für Consumer Groups. Mit diesen vier arbeiten wir im nächsten Abschnitt vor allem.

**Schritt 12:** Um zu sehen, welche Topics es gibt:

```bash
bin/kafka-topics.sh --bootstrap-server kafka1:9092 --list
```

- `bin/kafka-topics.sh` ist das Werkzeug für Topics. Es legt sie an, listet sie auf, beschreibt und löscht sie.
- `--bootstrap-server kafka1:9092` sagt dem Werkzeug, mit welchem Broker es sich zuerst verbinden soll. Das ist der Startpunkt. Von kafka1 erfährt das Werkzeug die Adressen der anderen Broker.
- `--list` ist die Aufgabe: alle Topics auflisten.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und direkt auf Kafka, ohne Docker?**
Dort steht hinter `--bootstrap-server` der Name eines Broker-Servers mit seinem Port, etwa `kafka-01.firma.de:9092`.

Warum kafka1:9092 dasselbe ist: kafka1 ist der Name des Containers von Broker 1, und die Container erreichen sich untereinander unter ihrem Namen. 9092 ist der Zugang INTERNAL aus der server.properties in Schritt 8.

</div>

Sollwert:

```
__consumer_offsets
_schemas
connect-configs
connect-offsets
connect-status
```

Bleibt die Liste leer, sind Kafka und die Dienste aus Kapitel 7 noch nicht so weit, ihre Topics anzulegen. Eine halbe Minute warten und wiederholen.

Angelegt haben wir nichts, trotzdem gibt es fünf Topics. Kafka und die Dienste aus Kapitel 7 haben sie für sich angelegt:

| Topic | von | wofür |
|---|---|---|
| __consumer_offsets | Kafka | die Offsets der Consumer Groups |
| _schemas | Schema Registry | die Formate der Messages |
| connect-configs, connect-offsets, connect-status | Kafka Connect | Einstellungen und Fortschritt |

Die Dienste rund um Kafka speichern ihre eigenen Daten also wieder in Kafka.

**Schritt 13:** Um dieselben Topics mit Partitionen und Replikation zu sehen: in der Kafka UI links unter "training" auf "Topics".

Sollwert:

| Topic Name | Partitions | Replication Factor |
|---|---|---|
| __consumer_offsets | 50 | 3 |
| _schemas | 1 | 3 |
| connect-configs | 1 | 3 |
| connect-offsets | 25 | 3 |
| connect-status | 5 | 3 |

Replication Factor 3: Jede Partition liegt auf allen drei Brokern, ein Leader und zwei Follower. Mit "IN" markiert die Kafka UI interne Topics. Der Schalter "Show Internal Topics" blendet sie aus.

Die Shell im Container cli bleibt offen, im nächsten Abschnitt geht es dort weiter.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Wie komme ich aus dem Container wieder heraus?**
Mit `exit`. Dann ist man wieder in der Shell der Instanz, die Container laufen weiter. Zurück in den Container mit Schritt 10.

**Warum `bin/` vor jedem Werkzeug?**
Die Werkzeuge liegen im Ordner bin unter /opt/kafka. So ruft man sie auch in der Kafka-Doku auf, dort im Quickstart mit localhost statt kafka1.

**Was passiert bei `docker compose down`?**
Alle Container werden entfernt, mit allem, was sie gespeichert haben, auch allen Topics. Der nächste Start mit Schritt 4 ist schnell, weil nichts mehr heruntergeladen wird, aber der Cluster ist leer. Auf Servern entspricht das keinem üblichen Vorgang, am ehesten: alle Broker anhalten, ihre Datenverzeichnisse löschen und den Cluster neu formatieren.

**Ein Container steht auf "Restarting"?**
Das Programm darin stürzt immer wieder ab. Den Grund zeigen seine Meldungen: `docker compose logs NAME`, am Ende der Ausgabe. NAME ist der Name aus der Spalte SERVICE, zum Beispiel kafka1. Bei einem Broker sind das dieselben Meldungen, die auf einem Server in der Datei logs/server.log im Kafka-Ordner stehen, bei einem Dienst auch in `journalctl -u kafka`. Kafka schreibt seine Meldungen in diese Datei und zusätzlich auf die Konsole. Die Konsole des Hauptprogramms sammelt Docker, und `docker compose logs` zeigt sie.

**`permission denied` bei docker.sock?**
Das Recht, Docker zu benutzen, greift oft erst nach neuer Anmeldung: in VS Code die Verbindung schließen und neu verbinden.

**Weboberfläche lädt nicht vom eigenen Rechner?**
Meist eine Firewall im Firmennetz. Dann die Seite über VS Code weiterleiten lassen: in VS Code unten im Bereich "Ports" den Port 8080 hinzufügen und im Browser http://localhost:8080 öffnen.

**Warum hat __consumer_offsets 50 Partitionen?**
Damit sich die Offsets vieler Gruppen auf mehrere Broker verteilen. 50 ist die Voreinstellung von Kafka.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Ausgaben der Schritte 3, 10, 11 und 12 aus einem Durchlauf auf der Testinstanz am 13.12.2026, Kafka 4.1.0. Unmittelbar nach dem Start war die Liste in Schritt 12 leer, eine Minute später standen alle fünf Topics darin. Schritte 4, 5, 9 und 13 aus dem Durchlauf am 05.12.2026. Aufruf als bin/kafka-topics.sh: Kafka-Doku, Quickstart. 50 Partitionen für __consumer_offsets: offsets.topic.num.partitions=50, abgelesen an der Kursumgebung.

</div>

---

## 7. Die Werkzeuge im Einsatz

## Folie 23: Durchlauf: Grundbegriffe am Cluster

### Auf der Folie

| Teil | Was wir erreichen wollen |
|---|---|
| E | ein eigenes Topic anlegen und sehen, wie Kafka es verteilt |
| F | Messages mit Key schreiben |
| G | lesen und sehen, wo jede Message gelandet ist, bis in die Datei |
| H | den Offset einer Consumer Group beobachten |
| I | eine zweite Gruppe liest unabhängig |
| J | die Retention nachsehen |
| K | dasselbe in der Kafka UI |

### Vortrag

Jetzt sehen Sie die **Grundbegriffe am laufenden Cluster**.
Topic, Partition, Key, Offset, Consumer Group, Leader und Follower, und zum Schluss die Retention.
Wir legen ein Topic **klicks** an, wie im Beispiel von LinkedIn, und schreiben ein paar Klicks hinein.

Alle Befehle laufen in der Shell im Container cli, die aus Schritt 10 noch offen ist.
Nur Schritt 18 läuft in einem Broker, dort steht, wie man hin und zurück wechselt.

### Teil E: Ein Topic anlegen

Was wir erreichen wollen: ein eigenes Topic, und wir sehen, wie Kafka seine Partitionen auf die Broker verteilt.

Wozu: Ein Topic, verteilt auf drei Broker, mit Leader und Followern, diesmal echt.

**Schritt 14:** Um das Topic klicks mit 3 Partitionen und 3 Exemplaren anzulegen:

```bash
bin/kafka-topics.sh --bootstrap-server kafka1:9092 --create --topic klicks --partitions 3 --replication-factor 3
```

- `bin/kafka-topics.sh --bootstrap-server kafka1:9092` kennen Sie aus Schritt 12: das Werkzeug für Topics, Startpunkt kafka1.
- `--create` ist die Aufgabe: ein Topic anlegen.
- `--topic klicks` ist sein Name.
- `--partitions 3` teilt es in drei Partitionen.
- `--replication-factor 3` legt jede Partition dreimal ab, auf drei verschiedenen Brokern.

Sollwert:

```
Created topic klicks.
```

**Schritt 15:** Um zu sehen, wo Partitionen, Leader und Follower liegen:

```bash
bin/kafka-topics.sh --bootstrap-server kafka1:9092 --describe --topic klicks
```

- `--describe` ist die Aufgabe: das Topic beschreiben, Partition für Partition.

Sollwert, die Nummern der Broker können abweichen. Die Ausgabe ist Text, hier als Tabelle gezeigt. Die erste Zeile fasst das Topic zusammen: TopicId ist eine interne Kennung, PartitionCount und ReplicationFactor sind die Werte aus Schritt 14. Darunter folgt eine Zeile je Partition:

| Partition | Leader | Replicas | Isr |
|---|---|---|---|
| 0 | 2 | 2,3,1 | 2,3,1 |
| 1 | 3 | 3,1,2 | 3,1,2 |
| 2 | 1 | 1,2,3 | 1,2,3 |

So liest man das:
- Die Broker sind durchnummeriert: Broker 1 ist kafka1, 2 ist kafka2, 3 ist kafka3.
- **Leader**: die Nummer des Brokers, der das führende Exemplar hält. Jede Partition hat hier einen anderen, die Arbeit ist verteilt.
- **Replicas**: alle Broker mit einem Exemplar, hier alle drei.
- **Isr**: die Exemplare, die auf aktuellem Stand sind. Hier alle drei, alles in Ordnung. Mehr dazu in Kapitel 4.

In der ersten Zeile steht außerdem `Configs: min.insync.replicas=2`. Das ist die Zeile min.insync.replicas=2 aus der server.properties in Schritt 8, ein Thema von Kapitel 4.
Am Ende jeder Zeile stehen noch `Elr:` und `LastKnownElr:`, beide leer. Sie gehören zu einer Absicherung für Ausfälle und sind ebenfalls Thema von Kapitel 4.

### Teil F: Messages schreiben

Was wir erreichen wollen: sechs Klicks im Topic, jeder mit dem Nutzernamen als Key.

Wozu: An ihnen sehen wir gleich, wie der Key die Partition bestimmt.

Warum so: Wir geben die Messages in einem Befehl vor, damit bei allen dieselben Daten im Topic sind.

**Schritt 16:** Um sechs Messages zu schreiben:

```bash
printf "anna:startseite\nben:jobs\nanna:profil\ncarla:suche\nben:nachrichten\nanna:jobs\n" | bin/kafka-console-producer.sh --bootstrap-server kafka1:9092 --topic klicks --property parse.key=true --property key.separator=:
```

- `printf "..."` gibt sechs Zeilen aus, `\n` ist jeweils das Zeilenende.
- `|` reicht diese Zeilen an das nächste Programm weiter.
- `bin/kafka-console-producer.sh` ist ein Producer für die Shell: Er schickt jede Zeile, die er bekommt, als eine Message ab.
- `--topic klicks` ist das Topic, in das er schreibt.
- `--property parse.key=true` sagt ihm, dass jede Zeile einen Key enthält.
- `--property key.separator=:` sagt, woran er Key und Value trennt: am Doppelpunkt. Vor dem Doppelpunkt steht der Key, dahinter der Value.

Sollwert: keine Ausgabe. Der Befehl kehrt nach den sechs Zeilen einfach zurück.

### Teil G: Lesen und sehen, wo alles gelandet ist

Was wir erreichen wollen: alle Messages lesen, mit Partition und Offset, und sie in der Datei auf der Platte wiederfinden.

Wozu: Hier sehen wir die Regeln der Partitionen in Aktion: gleicher Key, gleiche Partition, Reihenfolge innerhalb der Partition, Offset je Partition.

**Schritt 17:** Um alle Messages von Anfang an zu lesen, mit Partition, Offset und Key:

```bash
bin/kafka-console-consumer.sh --bootstrap-server kafka1:9092 --topic klicks --from-beginning --property print.partition=true --property print.offset=true --property print.key=true --max-messages 6
```

- `bin/kafka-console-consumer.sh` ist ein Consumer für die Shell: Er gibt jede Message, die er liest, als Zeile aus.
- `--from-beginning` heißt: ab der ältesten Message, die noch da ist. Hier ist das Offset 0, weil noch nichts gelöscht wurde. Ohne diese Angabe würde er nur Messages zeigen, die ab jetzt kommen.
- `--property print.partition=true`, `print.offset=true` und `print.key=true` lassen ihn zu jeder Message auch Partition, Offset und Key ausgeben. Sonst zeigt er nur den Value.
- `--max-messages 6` heißt: nach sechs Messages aufhören. Sonst würde er weiter auf neue warten, bis man ihn mit Strg+C beendet.

Sollwert, die Reihenfolge der Partitionen kann abweichen:

```
Partition:1	Offset:0	anna	startseite
Partition:1	Offset:1	ben	jobs
Partition:1	Offset:2	anna	profil
Partition:1	Offset:3	ben	nachrichten
Partition:1	Offset:4	anna	jobs
Partition:2	Offset:0	carla	suche
Processed a total of 6 messages
```

Was man daran sieht:
- **Alle Messages von anna** liegen in Partition 1, in der Reihenfolge, in der sie geschrieben wurden.
- **ben** landet ebenfalls in Partition 1. Verschiedene Keys können sich eine Partition teilen.
- **carla** liegt in Partition 2, mit eigenem **Offset 0**: Jede Partition zählt für sich.
- **Partition 0** ist leer. Welche Partition ein Key bekommt, ergibt sich aus einer Rechnung mit dem Key. Bei nur drei verschiedenen Keys kann dabei eine Partition leer bleiben.

**Schritt 18:** Um die Messages von Partition 1 in der Datei auf der Platte zu sehen.

Die Dateien liegen bei den Brokern, nicht im Container cli. Deshalb wechseln wir in den Container kafka1, also zum Broker 1. Er hat von jeder Partition ein Exemplar, weil das Topic drei Exemplare auf drei Brokern hat.

Um in den Container kafka1 zu wechseln: zuerst die Shell im Container cli verlassen, dann eine Shell in kafka1 öffnen.

```bash
exit
```

```bash
docker compose exec kafka1 bash
```

Um das Messwerkzeug für diese Shell abzuschalten:

```bash
unset KAFKA_OPTS
```

- Im Broker-Container ist in der Variablen `KAFKA_OPTS` das Messwerkzeug eingetragen, das der Hilfscontainer beim Start geladen hat. Es liefert Messwerte des Brokers für Prometheus (Kapitel 6) und startet mit jedem Kafka-Programm. Es will einen Port belegen, den der laufende Broker schon belegt. Ohne diesen Schritt bricht der nächste Befehl deshalb ab.
- `unset` entfernt die Variable, nur für diese Shell. Der laufende Broker merkt davon nichts.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Und direkt auf Kafka, ohne Docker?**
`docker compose exec kafka1 bash` entspricht der Anmeldung mit ssh auf Server 1, dem Rechner von Broker 1. Die Datendateien liegen in dem Ordner, den log.dirs in seiner server.properties nennt. In der Kursumgebung ist das /var/lib/kafka/data, auf Servern oft ein Ordner auf einer eigenen Platte.
`unset KAFKA_OPTS` braucht man auf einem Server in der Regel nicht. Auch dort trägt man ein Messwerkzeug für den Broker in KAFKA_OPTS ein, aber nur für den Dienst, in seiner Dienstdatei oder seinem Startskript. Die Shell eines angemeldeten Admins hat die Variable dann nicht. In der Kursumgebung steht sie für den ganzen Container fest, deshalb erbt jede Shell darin sie. Der Schritt ist also eine Eigenheit der Kursumgebung, kein Teil der Arbeit mit Kafka.

</div>

Um zu sehen, welche Dateien zu Partition 1 gehören:

```bash
ls /var/lib/kafka/data/klicks-1
```

Sollwert:

```
00000000000000000000.index  00000000000000000000.log  00000000000000000000.timeindex  leader-epoch-checkpoint  partition.metadata
```

- /var/lib/kafka/data ist der Ordner aus log.dirs in Schritt 8. Darin hat jede Partition jedes Topics einen eigenen Ordner, benannt nach Topic und Nummer der Partition, hier klicks-1.

| Datei | Was darin steht |
|---|---|
| 00000000000000000000.log | die Messages selbst, das Log der Partition. Die Zahl im Namen ist der erste Offset in der Datei. Wird die Datei zu groß oder zu alt, beginnt Kafka eine neue. |
| .index | findet zu einem Offset schnell die Stelle in der .log-Datei |
| .timeindex | findet zu einem Zeitpunkt schnell den Offset |
| leader-epoch-checkpoint | ab welchem Offset welche Amtszeit eines Leaders begann, jede Leaderwahl zählt eine Nummer hoch. Damit passen die Exemplare nach einem Ausfall wieder zusammen. |
| partition.metadata | die Kennung des Topics |

Um die Datei anzusehen:

```bash
/opt/kafka/bin/kafka-dump-log.sh --files /var/lib/kafka/data/klicks-1/00000000000000000000.log --print-data-log
```

- `/opt/kafka/bin/kafka-dump-log.sh` ist das Werkzeug, das eine Log-Datei lesbar ausgibt. Der Pfad steht voll da, weil die Shell in kafka1 nicht in /opt/kafka beginnt.
- `--files ...` ist die Datei. /var/lib/kafka/data ist der Datenordner der Broker, so eingestellt in der Kursumgebung. Darin hat jede Partition einen eigenen Ordner, hier klicks-1 für Partition 1.
- `--print-data-log` gibt auch Key und Value jeder Message aus, nicht nur die Verwaltungsangaben.

Sollwert, Zeitstempel und einige Zahlen weichen ab:

```
Dumping /var/lib/kafka/data/klicks-1/00000000000000000000.log
Log starting offset: 0
baseOffset: 0 lastOffset: 4 count: 5 ... CreateTime: 1797156395296 size: 149 ... compresscodec: none ...
| offset: 0 CreateTime: 1797156395279 keySize: 4 valueSize: 10 ... key: anna payload: startseite
| offset: 1 CreateTime: 1797156395295 keySize: 3 valueSize: 4 ... key: ben payload: jobs
| offset: 2 CreateTime: 1797156395296 keySize: 4 valueSize: 6 ... key: anna payload: profil
| offset: 3 CreateTime: 1797156395296 keySize: 3 valueSize: 11 ... key: ben payload: nachrichten
| offset: 4 CreateTime: 1797156395296 keySize: 4 valueSize: 4 ... key: anna payload: jobs
```

So liest man das:
- **Die Zeilen mit |** sind die fünf Messages von Partition 1, mit Offset, Timestamp, Key und Value. Der Timestamp heißt hier CreateTime, in Millisekunden seit 1970, der Value heißt payload.
- **Die Zeile darüber** beschreibt ein Paket: Die fünf Messages kamen kurz nacheinander vom selben Producer, und er hat sie zu einem Paket gebündelt. So liegen sie als ein Paket von 149 Bytes in der Datei. Producer bündeln Messages, weil das weniger Anfragen an den Broker kostet.
- **00000000000000000000.log** heißt die Datei, weil sie mit Offset 0 beginnt. Wird sie zu groß oder zu alt, beginnt Kafka eine neue Datei, benannt nach deren erstem Offset.

Um zurück in den Container cli zu kommen:

```bash
exit
```

```bash
docker compose exec cli bash
```

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Zum Ausholen: die Datei roh ansehen.** Zeigt, dass es eine gewöhnliche Datei ist, an die hinten angehängt wird. In der Shell in kafka1, vor dem `exit`:

```bash
cat -v /var/lib/kafka/data/klicks-1/00000000000000000000.log
```

Zu sehen: Steuerzeichen wie `^@` und dazwischen lesbar `anna`, `startseite`, `ben`, `jobs` und so weiter, in der Reihenfolge, in der sie geschrieben wurden. Offset, Timestamp und Längen stehen binär dazwischen.

**Was sind die anderen Dateien im Ordner?**
`.index` und `.timeindex` sind Index-Dateien, mit denen Kafka zu einem Offset oder Zeitpunkt schnell die Stelle in der .log-Datei findet. Den Ordner zeigt in der Shell in kafka1 `ls /var/lib/kafka/data/klicks-1`.

</div>

### Teil H: Der Offset einer Consumer Group

Was wir erreichen wollen: sehen, wie sich eine Consumer Group merkt, wie weit sie gelesen hat.

Wozu: Jede Consumer Group hat ihren eigenen Offset je Partition. Damit holt jede Gruppe in ihrem eigenen Tempo ab und macht nach einer Pause dort weiter, wo sie war.

**Schritt 19:** Um als Consumer Group spamschutz alles zu lesen:

```bash
bin/kafka-console-consumer.sh --bootstrap-server kafka1:9092 --topic klicks --group spamschutz --from-beginning --property print.key=true --max-messages 6
```

- Neu ist nur `--group spamschutz`: Der Consumer liest als Mitglied der Gruppe spamschutz. Kafka hebt für diese Gruppe die Position auf.
- Der Rest ist wie in Schritt 17, diesmal nur mit Key.

Sollwert: die sechs Messages, danach `Processed a total of 6 messages`.

**Schritt 20:** Um den Offset der Gruppe anzusehen:

```bash
bin/kafka-consumer-groups.sh --bootstrap-server kafka1:9092 --describe --group spamschutz
```

- `bin/kafka-consumer-groups.sh` ist das Werkzeug für Consumer Groups.
- `--describe --group spamschutz` ist die Aufgabe: die Gruppe spamschutz beschreiben, Partition für Partition.

Sollwert, die Reihenfolge der Zeilen kann abweichen:

| PARTITION | CURRENT-OFFSET | LOG-END-OFFSET | LAG |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 5 | 5 | 0 |
| 2 | 1 | 1 | 0 |

Die Ausgabe hat mehr Spalten. GROUP und TOPIC nennen Gruppe und Topic. CONSUMER-ID, HOST und CLIENT-ID nennen den Consumer, der die Partition gerade liest. Dort steht -, weil gerade keiner läuft.

So liest man das:
- **CURRENT-OFFSET**: die Position, die Kafka für die Gruppe aufhebt. Ab diesem Offset liest die Gruppe beim nächsten Mal. Das ist das Lesezeichen aus dem Vortrag. Kafka speichert es im Topic __consumer_offsets aus Schritt 12.
- **LOG-END-OFFSET**: der Offset, den die nächste neue Message in dieser Partition bekommt.
- **LAG**: der Abstand dazwischen, also wie viele Messages die Gruppe noch nicht gelesen hat.

Darüber steht `Consumer group 'spamschutz' has no active members.` Das ist richtig: Der Consumer aus Schritt 19 hat sich nach sechs Messages beendet. Die Position bleibt trotzdem gespeichert.

**Schritt 21:** Um zwei neue Klicks zu schreiben:

```bash
printf "dora:startseite\nanna:abmelden\n" | bin/kafka-console-producer.sh --bootstrap-server kafka1:9092 --topic klicks --property parse.key=true --property key.separator=:
```

Derselbe Befehl wie in Schritt 16, mit zwei anderen Zeilen.

**Schritt 22:** Um zu sehen, dass die Gruppe jetzt einen Rückstand hat:

```bash
bin/kafka-consumer-groups.sh --bootstrap-server kafka1:9092 --describe --group spamschutz
```

Sollwert: Partition 1 hat jetzt LOG-END-OFFSET 7 und **LAG 2**. Beide neuen Messages sind dort gelandet, die von anna wie alle von anna.

**Schritt 23:** Um zu sehen, dass die Gruppe bei ihrem Offset weitermacht:

```bash
bin/kafka-console-consumer.sh --bootstrap-server kafka1:9092 --topic klicks --group spamschutz --property print.key=true --max-messages 2
```

Diesmal ohne `--from-beginning`.
Mit wäre das Ergebnis dasselbe.
Die Gruppe spamschutz hat in Schritt 19 gelesen und dabei ihre Position an Kafka gemeldet, in Partition 1 zum Beispiel "bin bei 5".
Kafka hebt diese Position für die Gruppe auf, das hat Schritt 20 gezeigt.
`--from-beginning` gilt nur für eine Gruppe, für die Kafka noch keine Position aufhebt, also beim allerersten Lesen.
Hat die Gruppe eine Position, liest sie dort weiter, mit oder ohne `--from-beginning`.
Um eine Gruppe noch einmal von vorn lesen zu lassen, setzt man ihre Position zurück (siehe Reserve am Ende).

Sollwert:

```
dora	startseite
anna	abmelden
Processed a total of 2 messages
```

Nur die zwei neuen. Die Gruppe hat dort weitergelesen, wo sie aufgehört hatte.

### Teil I: Eine zweite Gruppe liest unabhängig

Was wir erreichen wollen: Eine zweite Gruppe liest dieselben Messages, ohne die erste zu stören.

Wozu: Hier sieht man, dass Lesen nichts löscht. Die zweite Gruppe bekommt alle Messages, obwohl die erste sie schon gelesen hat, und keine Gruppe stört die andere.

**Schritt 24:** Um als Gruppe analysen alles zu lesen:

```bash
bin/kafka-console-consumer.sh --bootstrap-server kafka1:9092 --topic klicks --group analysen --from-beginning --property print.key=true --max-messages 8
```

Wie Schritt 19, nur mit der Gruppe analysen und acht Messages.

Sollwert: alle acht Messages, danach `Processed a total of 8 messages`. Die Gruppe spamschutz hat sie längst gelesen, gelöscht ist trotzdem nichts.

**Schritt 25:** Um alle Consumer Groups zu sehen:

```bash
bin/kafka-consumer-groups.sh --bootstrap-server kafka1:9092 --list
```

- `--list` ist die Aufgabe: alle Gruppen auflisten.

Sollwert, die Reihenfolge und die Zahl im Namen console-consumer-... können abweichen:

```
spamschutz
console-consumer-12943
analysen
```

Die Gruppe console-consumer-... stammt aus Schritt 17. Ohne `--group` legt kafka-console-consumer.sh eine Gruppe mit zufälligem Namen an.

### Teil J: Die Retention

Was wir erreichen wollen: nachsehen, wie lange Kafka die Messages in klicks aufhebt.

Wozu: Die Retention ist eine Einstellung je Topic. Hier sehen wir, wo sie steht und welchen Wert sie hat.

**Schritt 26:** Um die Retention des Topics anzusehen:

```bash
bin/kafka-configs.sh --bootstrap-server kafka1:9092 --describe --entity-type topics --entity-name klicks --all | grep " retention.ms="
```

- `bin/kafka-configs.sh` ist das Werkzeug für Einstellungen.
- `--describe --entity-type topics --entity-name klicks` heißt: die Einstellungen des Topics klicks zeigen.
- `--all` zeigt alle, auch die, die nur den Default haben. Ohne würde es nur ausdrücklich gesetzte zeigen.
- `| grep " retention.ms="` filtert aus der langen Liste die eine Zeile heraus. Das Leerzeichen vor retention.ms sorgt dafür, dass ähnlich benannte Einstellungen wie local.retention.ms nicht mitkommen.

Sollwert:

```
  retention.ms=604800000 sensitive=false synonyms={}
```

604800000 Millisekunden sind 7 Tage, der Default.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Zum Ausholen: Löschen nach Retention vorführen.** Zeigt, dass beim Löschen nicht umnummeriert wird. Dauert rund 5 Minuten Wartezeit, weil Kafka nur alle 5 Minuten prüft, was abgelaufen ist.

Ein Topic, das Messages nach 20 Sekunden löscht und alle 5 Sekunden eine neue Datei beginnt:

```bash
bin/kafka-topics.sh --bootstrap-server kafka1:9092 --create --topic kurzlebig --partitions 1 --replication-factor 3 --config retention.ms=20000 --config segment.ms=5000
```

Drei Blöcke mit je fünf Messages, mit Pausen, damit mehrere Dateien entstehen:

```bash
for b in 1 2 3; do for n in 1 2 3 4 5; do echo "block$b-msg$n"; done | bin/kafka-console-producer.sh --bootstrap-server kafka1:9092 --topic kurzlebig; sleep 7; done
```

Ältester und nächster Offset (`--time` -2 heißt ältester, -1 heißt Ende):

```bash
bin/kafka-get-offsets.sh --bootstrap-server kafka1:9092 --topic kurzlebig --time -2
```

```bash
bin/kafka-get-offsets.sh --bootstrap-server kafka1:9092 --topic kurzlebig --time -1
```

Die Ausgabe hat die Form Topic:Partition:Offset. Sollwert direkt danach: kurzlebig:0:0 und kurzlebig:0:15. Nach rund 4 bis 5 Minuten erneut abfragen. Sollwert dann: beide kurzlebig:0:15. Alles ist gelöscht, die Nummerierung steht trotzdem bei 15.

Drei neue Messages schreiben und von Anfang an lesen:

```bash
for n in 1 2 3; do echo "neu-msg$n"; done | bin/kafka-console-producer.sh --bootstrap-server kafka1:9092 --topic kurzlebig
```

```bash
bin/kafka-console-consumer.sh --bootstrap-server kafka1:9092 --topic kurzlebig --from-beginning --property print.offset=true --max-messages 3
```

Sollwert:

```
Offset:15	neu-msg1
Offset:16	neu-msg2
Offset:17	neu-msg3
```

Das Log beginnt jetzt bei 15. Offset 15 ist und bleibt Offset 15.

</div>

### Teil K: Dasselbe in der Kafka UI

Was wir erreichen wollen: alles, was wir eben mit Befehlen gesehen haben, in der Weboberfläche wiederfinden.

Wozu: Im Alltag ist der Blick in die Weboberfläche oft schneller. Und man sieht, dass beide Wege dieselbe Auskunft aus demselben Cluster geben.

**Schritt 27:** Um das Topic klicks anzusehen: in der Kafka UI links "Topics", dann "klicks".

Sollwert im Reiter "Overview":

| Feld | Wert |
|---|---|
| Partitions | 3 |
| Replication Factor | 3 |
| In Sync Replicas | 9 of 9 |
| Message Count | 8 |

9 of 9: drei Partitionen mal drei Exemplare, alle auf aktuellem Stand.

Darunter je Partition die Spalte "Next Offset": Partition 0 bei 0, Partition 1 bei 7, Partition 2 bei 1. Das ist der LOG-END-OFFSET aus Schritt 22.

**Schritt 28:** Um die Messages zu sehen: Reiter "Messages".

Zu sehen: die acht Messages mit Partition, Offset, Key und Value.

**Schritt 29:** Um die Consumer Groups zu sehen: links "Consumers".

Zu sehen: analysen, spamschutz und die Gruppe console-consumer-... aus Schritt 17, jeweils mit "Consumer Lag" und dem Zustand "EMPTY", weil gerade kein Consumer läuft.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Kann man Messages auch von Hand eintippen?**
Ja. Den Befehl aus Schritt 16 ohne `printf ... |` am Anfang starten, dann jede Message als Zeile eintippen, zum Beispiel `erik:suche`. Beenden mit Strg+D.

**Warum landen anna und ben in derselben Partition?**
Der Producer bildet aus dem Key eine Zahl und teilt sie durch die Zahl der Partitionen. Der Rest bestimmt die Partition. Bei drei Partitionen teilen sich zwangsläufig viele Keys eine. Garantiert ist nur, dass derselbe Key in derselben landet, solange sich die Zahl der Partitionen nicht ändert.

**Was heißt ein großer LAG im Betrieb?**
Die Gruppe kommt nicht hinterher, oder sie läuft gerade nicht. Die Messages bleiben liegen, aber nur bis zum Ende der Retention. Holt die Gruppe länger nicht ab, sind die ältesten Messages weg, bevor sie sie gelesen hat. Wächst der LAG dauerhaft, holt die Gruppe ihn nie auf. Den LAG zu überwachen ist deshalb ein Thema von Kapitel 6.

**Kann man den Offset einer Gruppe zurücksetzen?**
Ja, mit `bin/kafka-consumer-groups.sh` und der Aufgabe `--reset-offsets`. So liest eine Gruppe nach einem Fehler in der Verarbeitung noch einmal. Kommt in Kapitel 2.

**Wie werde ich das Topic wieder los?**
`bin/kafka-topics.sh --bootstrap-server kafka1:9092 --delete --topic klicks` Vorher alle Consumer beenden, die das Topic lesen. Ein laufender Consumer legt es sonst sofort wieder an, dann mit nur einer Partition.

</div>

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: alle Ausgaben und Sollwerte aus einem Durchlauf auf der Testinstanz am 06.12.2026, Kafka 4.1.0, Kafka UI (kafbat) 1.1.0, damals mit dem inzwischen entfernten Hilfsskript kcli, das dieselben Werkzeuge im Container cli aufrief. Schritte 12 bis 26 in der jetzigen Form (bin/...sh im Container cli, Schritt 18 mit unset KAFKA_OPTS in kafka1) am 13.12.2026 auf der Testinstanz nachgeprüft, Ausgaben wie angegeben; die Shell in kafka1 beginnt in /. Schritte 27 bis 29 und die Vorführung zur Retention aus dem Durchlauf vom 06.12.2026; ohne Abschalten bricht kafka-dump-log im Broker-Container mit "Failed to start Prometheus JMX Exporter ... Address in use" ab. Datei je Partition unter KAFKA_LOG_DIRS=/var/lib/kafka/data aus compose.yaml. Die Nummern der Leader wechselten zwischen zwei Durchläufen, die Verteilung der Keys auf die Partitionen blieb gleich. Bestimmung der Partition aus dem Key (Hashwert, Rest der Division) durch den Producer: Kafka-Doku, Producer (prüfen). `--from-beginning` entspricht auto.offset.reset=earliest und greift nur ohne gespeicherten Offset der Gruppe: Hilfetext von kafka-console-consumer (prüfen). Producer bündeln Messages (batch.size, linger.ms): Kafka-Doku 4.1, Producer Configs.

</div>

## Folie 24: Zusammenfassung Kapitel 1

### Auf der Folie

- Producer schreiben, Consumer lesen, dazwischen ein Cluster aus Brokern
- Messages liegen in Topics, als Log: neue hinten angehängt, Lesen löscht nichts
- jeder Consumer liest ab seinem Offset
- Messages bleiben eine eingestellte Zeit lang, gelesen oder nicht (Retention)
- ein Topic kann in Partitionen geteilt sein, jede ein eigenes Log, gleicher Key landet in derselben Partition
- Consumer Groups teilen sich die Partitionen, jede Gruppe mit eigenen Offsets
- jede Partition liegt so oft vor wie der Replication Factor, üblich 3: ein Leader, die übrigen Follower
- die Kursumgebung: drei Broker, Shell im Container cli, Kafka UI

Weiter mit Kapitel 2: Producer und Consumer in Python

### Vortrag

Was bleibt aus Kapitel 1?

**Producer** schreiben, **Consumer** lesen, und dazwischen steht ein **Cluster** aus Brokern.
Messages liegen in **Topics**, als **Log**: Neue kommen hinten dazu, und **Lesen löscht nichts**.
Jeder Consumer liest ab seinem **Offset**.
Messages bleiben eine eingestellte Zeit lang, gelesen oder nicht, das ist die **Retention**.
Ein Topic kann in **Partitionen** geteilt sein, jede ein eigenes Log, und der **Key** bestimmt, in welche Partition eine Message kommt.
**Consumer Groups** teilen sich die Partitionen, jede Gruppe mit eigenen Offsets.
Jede Partition liegt so oft vor, wie der **Replication Factor** sagt, üblich dreimal: ein Leader, die übrigen Follower.
Und die Kursumgebung kennen Sie jetzt: drei Broker, die Shell im Container cli und die Kafka UI.

All das haben Sie eben am laufenden Cluster gesehen.
In **Kapitel 2** schreiben und lesen wir mit eigenen **Python-Programmen**.

<div style="background-color:#e8f1fb; padding:0.8em 1em;">

Quellen: Zusammenfassung von Folie 1 bis 23.

</div>

---

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

## Vor dem Kurs zu prüfen

| Nr. | Punkt | Stelle |
|---|---|---|
| 1 | Bestimmung der Partition aus dem Key (Hashwert) in der Doku nachlesen | Schritt 17 |
| 2 | Partitionen lassen sich erhöhen, nicht verringern, mit Folgen für die Zuordnung der Keys | Folie 11 |
| 3 | Offsets der Gruppen in __consumer_offsets, überzählige Consumer einer Gruppe ohne Arbeit | Folie 12 |
| 4 | ZooKeeper seit Kafka 4.0 entfernt, Controller über KRaft | Folie 13 |
| 5 | Umsetzung der Umgebungsvariablen KAFKA_... in Kafka-Einstellungen beim Image apache/kafka | Schritt 6 und 8 |
| 5a | Inhalt von /opt/kafka/config/server.properties im laufenden Container kafka1 mit der Liste in Einschub 2 vergleichen: am 15.12.2026 auf trainer-server-01 geprüft, gleich | Einschub 2 und 5, Schritt 8 |
| 6 | Adresse für git clone festlegen (Korrekturprotokoll E1) | Schritt 3 |
| 7 | Docker-Images vorab auf die Instanzen laden lassen (Korrekturprotokoll E2) | Schritt 4 |
| 8 | Wortlaut der Browserwarnung bei NiFi in Chrome, Edge und Firefox | Kapitel 3 |
| 9 | Vom Schulungsrechner (Guacamole) aus alle vier Weboberflächen erreichbar (Kafka UI 8080, NiFi 8443, Prometheus 9090, Grafana 3000) | Schritt 9, Kapitel 3 und 6 |
| 10 | Kursumgebung läuft mit Kafka 4.1, aktuell ist 4.4. Vor dem Kurs auf die neueste Version heben? | Abschnitt 6 |
| 11 | Sobald die Instanzen des Veranstalters da sind (spätestens Freitag, 11.12.2026): Claude verbindet sich per SSH-Key mit allen Instanzen und prüft nur lesend: `cat /etc/os-release`, `type docker`, `bash -c "docker compose version"`, `python3 --version`, `dpkg -s python3-venv` (ohne dieses Paket bricht in Kapitel 2, Schritt 2 das Anlegen der Python-Umgebung ab), `git --version`. Die Instanzen bleiben im Lieferzustand. Danach Bericht an den Trainer, er entscheidet das Vorgehen. Besprochene Lösung, falls nur das alte docker-compose vorhanden ist: auf allen Instanzen eine exportierte Shell-Funktion in der .bashrc, die `docker compose` auf `docker-compose` umlenkt. Material und Kursablauf bleiben unverändert | Abschnitt 6 |
| 12 | Messages werden erst bis zur high watermark lesbar, keine Lücken beim Lesen | Folie 9, Reserve |

Zum Durcharbeiten auf der Testinstanz:
- vorher einen Snapshot anlegen, zum Beispiel `kapitel1-abschnitt5`
- statt git clone das Material vom eigenen Rechner kopieren:

```bash
ssh ralf@192.168.56.80 mkdir -p kafka-kurs
```

```bash
scp -r "/home/ralf/Documents/kurse/apache kafka/lab" ralf@192.168.56.80:kafka-kurs/
```

</div>
