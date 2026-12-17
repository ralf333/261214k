# Kafka course environment / Kafka-Kursumgebung

## 🇬🇧 English

This folder rebuilds the environment of the course "Apache Kafka Praxis" on your own machine, the way it ran during the course: a Kafka cluster with three nodes, Kafka Connect, Schema Registry, Kafka UI, NiFi, Prometheus and Grafana, all course files and the Python environment.

### Requirements

- Ubuntu or Debian, 64 bit (amd64), freshly installed is fine
- 4 CPUs, 16 GB RAM, 50 GB disk
- Outgoing internet access, for software and Docker images
- A user with sudo rights

The script installs missing software itself: Docker with Docker Compose, Python 3 with venv and pip, curl.

### Setup

1. Copy the folder `kafka-lab-setup` to the machine, for example with `scp -r kafka-lab-setup user@machine:` or by dragging it into the Explorer of VS Code when connected to the machine.
2. On the machine, as a user, not as root:
   ```bash
   cd kafka-lab-setup
   bash einrichten.sh
   ```
   The script asks for your sudo password if required.
3. The first run takes a few minutes because Docker downloads the images. At the end the script checks every service and prints the addresses.

Result: the course files in `~/kafka-kurs/lab`, the Python environment in `~/kafka-kurs/lab/python/.venv`, all services running, an empty cluster. Running the script again is safe, it never overwrites existing files.

### Opening the web UIs

For safety all ports listen on the machine itself only. The web UIs have no login, Kafka and Connect no authentication. To open them in the browser of your own computer, forward the ports, for example in VS Code with Remote - SSH: tab "Ports" > "Forward a Port", then 8080, 8443, 9090 or 3000.

| UI | Address |
|---|---|
| Kafka UI | http://localhost:8080 |
| NiFi | https://localhost:8443/nifi, user and password in `~/kafka-kurs/lab/.env` |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

NiFi accepts only the name localhost and port 8443, so the port forward is required for NiFi in any case.

Only on a machine in a trusted network: set `BIND_ADDRESS=0.0.0.0` in `~/kafka-kurs/lab/.env`, then `docker compose up -d` in `~/kafka-kurs/lab`. The other UIs are then reachable at `http://IP:8080` and so on, without login.

### Everyday commands

In `~/kafka-kurs/lab`:

| What | Command |
|---|---|
| state of the services | `docker compose ps -a` |
| shell with the Kafka tools | `docker compose exec cli bash` |
| stop everything, data stays | `docker compose stop` |
| start again | `docker compose start` |
| reset to an empty cluster, all data lost | `docker compose down`, then `docker compose up -d` |

Python: `cd ~/kafka-kurs/lab/python && source .venv/bin/activate` in every new terminal.

### Removing it

In `~/kafka-kurs/lab`: `docker compose down -v --rmi all`, then `rm -rf ~/kafka-kurs`.

## 🇩🇪 Deutsch

Dieser Ordner baut die Umgebung des Kurses "Apache Kafka Praxis" auf einer eigenen Maschine nach, so wie sie im Kurs lief: ein Kafka-Cluster mit drei Knoten, Kafka Connect, Schema Registry, Kafka UI, NiFi, Prometheus und Grafana, alle Kursdateien und die Python-Umgebung.

### Voraussetzungen

- Ubuntu oder Debian, 64 Bit (amd64), frisch installiert genügt
- 4 CPUs, 16 GB RAM, 50 GB Platte
- ausgehender Internetzugang, für Software und Docker-Images
- ein Benutzer mit sudo-Rechten

Fehlende Software installiert das Skript selbst: Docker mit Docker Compose, Python 3 mit venv und pip, curl.

### Einrichten

1. Den Ordner `kafka-lab-setup` auf die Maschine kopieren, etwa mit `scp -r kafka-lab-setup benutzer@maschine:` oder per Ziehen in den Explorer von VS Code, wenn VS Code mit der Maschine verbunden ist.
2. Auf der Maschine als Benutzer, nicht als root:
   ```bash
   cd kafka-lab-setup
   bash einrichten.sh
   ```
   Das Skript fragt nach dem sudo-Passwort, falls nötig.
3. Der erste Lauf dauert einige Minuten, weil Docker die Images lädt. Am Ende prüft das Skript jeden Dienst und gibt die Adressen aus.

Ergebnis: die Kursdateien in `~/kafka-kurs/lab`, die Python-Umgebung in `~/kafka-kurs/lab/python/.venv`, alle Dienste laufen, der Cluster ist leer. Ein zweiter Aufruf schadet nicht, das Skript überschreibt keine vorhandenen Dateien.

### Weboberflächen öffnen

Zur Sicherheit sind alle Ports nur auf der Maschine selbst erreichbar. Die Weboberflächen haben keine Anmeldung, Kafka und Connect keine Authentifizierung. Um sie im Browser des eigenen Rechners zu öffnen, die Ports weiterleiten, etwa in VS Code mit Remote - SSH: Reiter "Ports" > "Forward a Port", dann 8080, 8443, 9090 oder 3000.

| Oberfläche | Adresse |
|---|---|
| Kafka UI | http://localhost:8080 |
| NiFi | https://localhost:8443/nifi, Benutzer und Passwort in `~/kafka-kurs/lab/.env` |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

NiFi nimmt nur den Namen localhost und Port 8443 an, für NiFi ist die Weiterleitung deshalb immer nötig.

Nur auf einer Maschine in einem vertrauenswürdigen Netz: in `~/kafka-kurs/lab/.env` `BIND_ADDRESS=0.0.0.0` setzen, dann in `~/kafka-kurs/lab` `docker compose up -d`. Die übrigen Oberflächen sind dann unter `http://IP:8080` usw. erreichbar, ohne Anmeldung.

### Befehle für den Alltag

Im Ordner `~/kafka-kurs/lab`:

| Was | Befehl |
|---|---|
| Zustand der Dienste | `docker compose ps -a` |
| Shell mit den Kafka-Werkzeugen | `docker compose exec cli bash` |
| alles anhalten, Daten bleiben | `docker compose stop` |
| wieder starten | `docker compose start` |
| auf einen leeren Cluster zurücksetzen, alle Daten weg | `docker compose down`, dann `docker compose up -d` |

Python: `cd ~/kafka-kurs/lab/python && source .venv/bin/activate` in jedem neuen Terminal.

### Wieder entfernen

In `~/kafka-kurs/lab`: `docker compose down -v --rmi all`, dann `rm -rf ~/kafka-kurs`.
