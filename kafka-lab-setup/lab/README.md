# Kafka Training Lab

## 🇬🇧 English

Docker Compose environment for the 2-day Apache Kafka course. One instance per participant runs everything.

> Status: tested 2026-12-05 on a Debian 13 VM (4 vCPU, 16 GB): all services up, about 5 GB RAM in use.

### Components

| Service | Purpose | Port |
| --- | --- | --- |
| kafka1, kafka2, kafka3 | 3-node KRaft cluster (broker + controller each) | 19092, 29092, 39092 |
| cli | Kafka command line tools (open a shell: `docker compose exec cli bash`) | - |
| connect | Kafka Connect (distributed mode) | 8083 (localhost only) |
| schema-registry | Schema Registry | 8081 |
| kafka-ui | Web UI for topics, messages, consumer groups | 8080 |
| nifi | Apache NiFi (HTTPS, login from `.env`) | 8443 |
| prometheus | Metrics collection (JMX exporter on brokers) | 9090 |
| grafana | Dashboards, no login | 3000 |

### Usage

1. Start: `docker compose up -d`
2. CLI tools: `docker compose exec cli bash`, then `bin/kafka-topics.sh --bootstrap-server kafka1:9092 --list`
3. Programs on the instance connect to `localhost:19092,localhost:29092,localhost:39092`.
4. Reset everything: `docker compose down` (data is not persisted).

All ports listen on localhost only. The web UIs can be opened to the network with `BIND_ADDRESS` in `.env`.

Inside containers the brokers are `kafka1:9092`, `kafka2:9092`, `kafka3:9092`. The `./data` directory is shared with `cli`, `connect` and `nifi` as `/data`.

## 🇩🇪 Deutsch

Docker-Compose-Umgebung für den zweitägigen Apache-Kafka-Kurs. Eine Instanz pro Teilnehmer/in betreibt alles.

> Status: getestet am 05.12.2026 auf einer Debian-13-VM (4 vCPU, 16 GB): alle Dienste laufen, etwa 5 GB RAM belegt.

### Komponenten

| Dienst | Zweck | Port |
| --- | --- | --- |
| kafka1, kafka2, kafka3 | KRaft-Cluster mit 3 Knoten (jeweils Broker + Controller) | 19092, 29092, 39092 |
| cli | Kafka-Kommandozeilenwerkzeuge (Shell öffnen: `docker compose exec cli bash`) | - |
| connect | Kafka Connect (verteilter Modus) | 8083 (nur localhost) |
| schema-registry | Schema Registry | 8081 |
| kafka-ui | Weboberfläche für Topics, Nachrichten, Consumer Groups | 8080 |
| nifi | Apache NiFi (HTTPS, Login aus `.env`) | 8443 |
| prometheus | Metriken sammeln (JMX-Exporter auf den Brokern) | 9090 |
| grafana | Dashboards, ohne Login | 3000 |

### Benutzung

1. Starten: `docker compose up -d`
2. Kommandozeile: `docker compose exec cli bash`, dann `bin/kafka-topics.sh --bootstrap-server kafka1:9092 --list`
3. Programme auf der Instanz verbinden sich mit `localhost:19092,localhost:29092,localhost:39092`.
4. Alles zurücksetzen: `docker compose down` (Daten werden nicht gespeichert).

Alle Ports sind nur auf der Maschine selbst erreichbar. Die Weboberflächen lassen sich mit `BIND_ADDRESS` in `.env` für das Netz öffnen.

Innerhalb der Container heißen die Broker `kafka1:9092`, `kafka2:9092`, `kafka3:9092`. Das Verzeichnis `./data` ist in `cli`, `connect` und `nifi` als `/data` eingebunden.
