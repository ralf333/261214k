# Kapitel 1: Durchlauf am laufenden Cluster

<style>
h1, h2, h3, h4 { break-after: avoid; page-break-after: avoid; break-inside: avoid; }
h1::after, h2::after, h3::after, h4::after { content: ""; display: block; height: 8em; margin-bottom: -8em; }
table, pre, blockquote, li { break-inside: avoid; page-break-inside: avoid; }
tr { break-inside: avoid; page-break-inside: avoid; }
</style>

Kurs Apache Kafka Praxis. Anleitung für die Übung, Stand Dezember 2026.

Die Übung hat zwei Teile:

- Teil A bis D: die Kursumgebung starten.
- Teil E bis K: die Grundbegriffe am laufenden Cluster.

Jeder Teil nennt zuerst sein Ziel. Jeder Schritt sagt, wozu er dient, dann folgt der Befehl. Der Sollwert zeigt, was danach zu sehen sein soll.

| Teil | Was wir erreichen wollen |
|---|---|
| Vorher | VS Code für die Verbindung einrichten, falls nötig |
| A | auf der Instanz arbeiten, im Ordner der Kursumgebung |
| B | worauf Sie arbeiten: die Umgebung läuft, was jeder Container ist, wie ein Broker eingestellt ist |
| C | die Kafka UI zeigt den Cluster |
| D | in der Shell mit Kafka arbeiten, eine erste Antwort aus dem Cluster |
| E | ein eigenes Topic anlegen und sehen, wie Kafka es verteilt |
| F | Messages mit Key schreiben |
| G | lesen und sehen, wo jede Message gelandet ist, bis in die Datei |
| H | den Offset einer Consumer Group beobachten |
| I | eine zweite Gruppe liest unabhängig |
| J | die Retention nachsehen |
| K | dasselbe in der Kafka UI |

Ab Teil E laufen alle Befehle in der Shell im Container cli, die in Schritt 10 geöffnet wird. Nur Schritt 18 läuft in einem Broker, dort steht, wie man hin und zurück wechselt.

---

## Vorher: VS Code für die Verbindung einrichten

Was wir erreichen wollen: VS Code auf Ihrem Arbeitsplatz kann sich mit Ihrer Instanz verbinden.

Wozu: Alles im Kurs läuft auf der Instanz, VS Code ist Ihr Zugang dorthin.

**Die Erweiterung "Remote - SSH" installieren:** in VS Code links auf das Symbol "Extensions" klicken, oder Strg+Umschalt+X. Oben im Suchfeld `Remote - SSH` eingeben. Den Eintrag "Remote - SSH" von Microsoft wählen und auf "Install" klicken.

Zu sehen: Unten links in VS Code erscheint das Symbol "Open a Remote Window" (`><`).

**Prüfen, ob Windows SSH mitbringt:** Die Erweiterung benutzt das SSH-Programm von Windows. In der Eingabeaufforderung von Windows `ssh -V` eingeben. Steht dort eine Versionsnummer mit OpenSSH, ist alles da. Meldet Windows, dass der Befehl nicht gefunden wurde: in den Windows-Einstellungen unter "Optionale Features" den "OpenSSH-Client" hinzufügen, bei Windows 10 unter Apps, bei Windows 11 unter System. Dafür braucht es Administratorrechte, sonst die IT des Arbeitsplatzes fragen.

Dann weiter mit Teil A.

## Teil A: Verbinden

Was wir erreichen wollen: Sie arbeiten in VS Code auf Ihrer Instanz, im Ordner der Kursumgebung.

Wozu: Alles im Kurs läuft auf der Instanz. Die Kursumgebung ist dort schon eingerichtet und gestartet.

**Schritt 1:** Um auf der Instanz zu arbeiten: in VS Code unten links auf das Symbol "Open a Remote Window" (`><`) klicken, "Connect to Host..." wählen und eingeben:

```
BENUTZER@IP-DER-INSTANZ
```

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

## Teil B: Worauf Sie arbeiten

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

**Auf einem Kafka-Server**

Dort startet man auf jedem Server den Broker: `bin/kafka-server-start.sh -daemon config/server.properties` im Kafka-Ordner, oder `systemctl start kafka`, wenn Kafka als Dienst eingerichtet ist. Bei einem ganz neuen Cluster bereitet man vorher einmal das Datenverzeichnis vor, mit `bin/kafka-storage.sh format`, wie im Handout unter "Eine Datei je Broker".

Warum `docker compose up -d` dasselbe tut: Jeder Broker-Container ist ein solcher Server. Sein Startskript schreibt zuerst /opt/kafka/config/server.properties aus den Werten in compose.yaml, formatiert beim ersten Start das Datenverzeichnis und ruft dann `kafka-server-start.sh /opt/kafka/config/server.properties` auf, denselben Befehl wie auf dem Server.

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

**Auf einem Kafka-Server**

Ob der Broker läuft, zeigt `systemctl status kafka`, ohne Dienst `ps aux | grep kafka.Kafka`. Ob er antwortet, prüft `bin/kafka-broker-api-versions.sh --bootstrap-server SERVER:9092`: Ist er erreichbar, kommt eine lange Liste.

Warum `docker compose ps -a` dasselbe zeigt: Up heißt, das Hauptprogramm des Containers läuft, und das ist beim Broker Kafka selbst. Für (healthy) prüft Docker alle 10 Sekunden, ob der Broker auf Port 9092 Verbindungen annimmt.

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

**Auf einem Kafka-Server: eine Einstellung ändern**

Auf einem Server öffnet man config/server.properties im Kafka-Ordner im Editor, ändert die Zeile und startet den Broker neu, mit `systemctl restart kafka`. Kafka liest die Datei nur beim Start.

In der Kursumgebung ändert man stattdessen die Zeile in compose.yaml und gibt `docker compose up -d` ein. Docker erzeugt dann den Container neu, und das Startskript schreibt die Datei mit dem neuen Wert. Eine Änderung direkt an der Datei im Container wäre beim nächsten Start überschrieben.

Vorsicht in der Kursumgebung: Der neu erzeugte Broker verliert dabei seine Daten, weil sein Ordner für die Daten im Container liegt. Eine Änderung in x-kafka-env trifft alle drei Broker, danach ist der Cluster leer. Auf Servern liegen die Daten auf der Platte des Servers und bleiben. Dort ändert man die Datei auf jedem Server und startet die Broker einen nach dem anderen neu, so läuft der Cluster dabei weiter.

</div>

## Teil C: Die Kafka UI

Was wir erreichen wollen: Die Kafka UI ist im Browser offen und zeigt den Cluster.

Wozu: Mit der Kafka UI sehen wir im weiteren Verlauf nach, was unsere Befehle im Cluster bewirkt haben.

**Schritt 9:** Um die Kafka UI zu öffnen, im Browser Ihres Arbeitsplatzes:

```
http://IP:8080
```

IP ist die IP-Adresse Ihrer Instanz, 8080 der Port, unter dem die Kafka UI erreichbar ist.

Die Kafka UI ist ein eigenes Programm, kafbat/kafka-ui, nicht Teil von Kafka. Sie verbindet sich wie jedes Werkzeug mit den Brokern. Womit, steht in compose.yaml im Block kafka-ui: `KAFKA_CLUSTERS_0_BOOTSTRAPSERVERS` nennt kafka1:9092, kafka2:9092 und kafka3:9092 als Startpunkte, `KAFKA_CLUSTERS_0_NAME` den angezeigten Namen training.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Auf einem Kafka-Server**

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

## Teil D: In der Shell mit Kafka arbeiten

Was wir erreichen wollen: eine Shell im Container cli, und eine erste Antwort des Clusters auf einen Befehl.

Wozu: So arbeiten wir im Kurs mit Kafka. Die Befehle sind die Werkzeuge von Kafka, wie auf jedem Server mit Kafka.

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

**Auf einem Kafka-Server**

Dort meldet man sich mit ssh an einem Rechner an, auf dem Kafka installiert ist, und wechselt mit `cd /opt/kafka` in den Kafka-Ordner. Das kann ein Broker sein oder ein eigener Rechner für die Verwaltung. Die Werkzeuge brauchen nur Java und das ausgepackte Kafka-Archiv.

Warum `docker compose exec cli bash` dasselbe tut: Der Container cli ist so ein Verwaltungsrechner, mit derselben Kafka-Installation unter /opt/kafka, aber ohne laufenden Broker. `exec ... bash` öffnet dort eine Shell, wie die Anmeldung mit ssh. Alle folgenden Befehle sind deshalb genau die, die man auf einem Server eingibt.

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

Jedes Werkzeug ist ein Skript für eine Aufgabe. Die Namen sagen, wofür: kafka-topics für Topics, kafka-console-producer zum Schreiben von Messages, kafka-console-consumer zum Lesen, kafka-consumer-groups für Consumer Groups. Mit diesen vier geht es ab Teil E vor allem weiter.

**Schritt 12:** Um zu sehen, welche Topics es gibt:

```bash
bin/kafka-topics.sh --bootstrap-server kafka1:9092 --list
```

- `bin/kafka-topics.sh` ist das Werkzeug für Topics. Es legt sie an, listet sie auf, beschreibt und löscht sie.
- `--bootstrap-server kafka1:9092` sagt dem Werkzeug, mit welchem Broker es sich zuerst verbinden soll. Das ist der Startpunkt. Von kafka1 erfährt das Werkzeug die Adressen der anderen Broker.
- `--list` ist die Aufgabe: alle Topics auflisten.

<div style="background-color:#f5f5f5; padding:0.8em 1em;">

**Auf einem Kafka-Server**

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

Die Shell im Container cli bleibt offen, in Teil E geht es dort weiter.

---

## Teil E: Ein Topic anlegen

Was wir erreichen wollen: ein eigenes Topic, und wir sehen, wie Kafka seine Partitionen auf die Broker verteilt.

Wozu: Ein Topic, verteilt auf drei Broker, mit Leader und Followern, am laufenden Cluster.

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

## Teil F: Messages schreiben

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

## Teil G: Lesen und sehen, wo alles gelandet ist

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

**Auf einem Kafka-Server**

`docker compose exec kafka1 bash` entspricht der Anmeldung mit ssh auf Server 1. Die Daten liegen dort in dem Ordner, den log.dirs in seiner server.properties nennt, in der Kursumgebung /var/lib/kafka/data.

`unset KAFKA_OPTS` braucht man auf einem Server in der Regel nicht. Dort steht ein Messwerkzeug nur in der Dienstdatei oder im Startskript des Brokers, nicht in der Shell eines angemeldeten Admins. In der Kursumgebung steht die Variable für den ganzen Container fest, deshalb erbt jede Shell sie. Der Schritt ist eine Eigenheit der Kursumgebung.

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

## Teil H: Der Offset einer Consumer Group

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
Um eine Gruppe noch einmal von vorn lesen zu lassen, setzt man ihre Position zurück, das kommt in Kapitel 2.

Sollwert:

```
dora	startseite
anna	abmelden
Processed a total of 2 messages
```

Nur die zwei neuen. Die Gruppe hat dort weitergelesen, wo sie aufgehört hatte.

## Teil I: Eine zweite Gruppe liest unabhängig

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

## Teil J: Die Retention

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

## Teil K: Dasselbe in der Kafka UI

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

---

## Wenn etwas nicht klappt, und weitere Fragen

**Wie komme ich aus dem Container wieder heraus?**

Mit `exit`. Dann ist man wieder in der Shell der Instanz, die Container laufen weiter. Zurück in den Container mit Schritt 10.

**Warum `bin/` vor jedem Werkzeug?**

Die Werkzeuge liegen im Ordner bin unter /opt/kafka. So ruft man sie auch in der Kafka-Doku auf, dort im Quickstart mit localhost statt kafka1.

**Was passiert bei `docker compose down`?**

Alle Container werden entfernt, mit allem, was sie gespeichert haben, auch allen Topics. Schritt 4 legt sie neu an, der Cluster ist dann leer. Auf Servern entspricht das keinem üblichen Vorgang, am ehesten: alle Broker anhalten, ihre Datenverzeichnisse löschen und den Cluster neu formatieren.

**Ein Container steht auf "Restarting"?**

Das Programm darin stürzt immer wieder ab. Den Grund zeigen seine Meldungen: `docker compose logs NAME`, am Ende der Ausgabe. NAME ist der Name aus der Spalte SERVICE, zum Beispiel kafka1. Bei einem Broker sind das dieselben Meldungen, die auf einem Server in logs/server.log im Kafka-Ordner stehen, bei einem Dienst auch in `journalctl -u kafka`. Kafka schreibt sie in diese Datei und zusätzlich auf die Konsole, und die Konsole zeigt Docker mit `docker compose logs`.

**`permission denied` bei docker.sock?**

Das Recht, Docker zu benutzen, greift oft erst nach neuer Anmeldung: in VS Code die Verbindung schließen und neu verbinden.

**Weboberfläche lädt nicht vom eigenen Rechner?**

Meist eine Firewall im Firmennetz. Dann die Seite über VS Code weiterleiten lassen: in VS Code unten im Bereich "Ports" den Port 8080 hinzufügen und im Browser http://localhost:8080 öffnen.

**Warum hat __consumer_offsets 50 Partitionen?**

Damit sich die Offsets vieler Gruppen auf mehrere Broker verteilen. 50 ist die Voreinstellung von Kafka.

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

**Was sind die anderen Dateien im Ordner klicks-1 (Schritt 18)?**

`.index` und `.timeindex` sind Index-Dateien, mit denen Kafka zu einem Offset oder Zeitpunkt schnell die Stelle in der .log-Datei findet. Den Ordner zeigt in der Shell in kafka1 `ls /var/lib/kafka/data/klicks-1`.
