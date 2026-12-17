#!/usr/bin/env bash
# Sets up the course environment of "Apache Kafka Praxis" on this machine:
# installs missing software, copies lab/ to ~/kafka-kurs/lab, creates the
# Python environment, starts all services and checks that they answer.
#
# Usage: bash einrichten.sh   (as a user, not as root)
# Running it again is safe: existing files and settings are left as they are.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
TARGET="$HOME/kafka-kurs/lab"
PY_LIB="confluent-kafka==2.16.2"
WAIT_SECONDS=600

step() { printf '\n==> %s\n' "$*"; }
info() { printf '    %s\n' "$*"; }
warn() { printf '    WARNUNG: %s\n' "$*"; }
fail() { printf '\nFEHLER: %s\n' "$*" >&2; exit 1; }

# --- Preconditions -----------------------------------------------------------
step "Voraussetzungen prüfen"

[ "$(id -u)" -ne 0 ] || fail "Bitte als Benutzer starten, nicht als root und nicht mit sudo: bash einrichten.sh"
[ -f "$HERE/lab/compose.yaml" ] || fail "Ordner lab mit compose.yaml fehlt neben diesem Skript."
command -v sudo >/dev/null || fail "sudo fehlt. Der Benutzer braucht sudo-Rechte."

. /etc/os-release
case "${ID:-}" in
  ubuntu|debian) info "Betriebssystem: ${PRETTY_NAME:-$ID}" ;;
  *) fail "Nur für Ubuntu und Debian gedacht, gefunden: ${PRETTY_NAME:-unbekannt}" ;;
esac
[ "$(uname -m)" = "x86_64" ] || warn "Getestet nur auf x86_64 (amd64), gefunden: $(uname -m)"

cpus=$(nproc)
mem_gb=$(awk '/MemTotal/ {printf "%d", $2/1024/1024 + 0.5}' /proc/meminfo)
disk_gb=$(df -Pk "$HOME" | awk 'NR==2 {printf "%d", $4/1024/1024}')
info "CPUs: $cpus, RAM: ${mem_gb} GB, frei in $HOME: ${disk_gb} GB"
[ "$cpus" -ge 4 ] || warn "Empfohlen sind 4 CPUs."
[ "$mem_gb" -ge 15 ] || warn "Empfohlen sind 16 GB RAM. Mit weniger starten nicht alle Dienste sicher."
[ "$disk_gb" -ge 30 ] || warn "Empfohlen ist eine Platte mit 50 GB."

sudo true || fail "sudo hat nicht funktioniert, Passwort falsch oder keine sudo-Rechte."

# Keep sudo credentials alive while long downloads run.
(
  while kill -0 "$$" 2>/dev/null; do
    sleep 60
    sudo -n -v 2>/dev/null || exit 0
  done
) </dev/null >/dev/null 2>&1 &
SUDO_KEEPALIVE_PID=$!
trap 'kill "$SUDO_KEEPALIVE_PID" 2>/dev/null || true' EXIT

# --- Software ----------------------------------------------------------------
step "Software prüfen und fehlende installieren"

missing=()
for p in ca-certificates curl python3 python3-venv python3-pip; do
  dpkg -s "$p" >/dev/null 2>&1 || missing+=("$p")
done
if [ "${#missing[@]}" -gt 0 ]; then
  info "Installiere: ${missing[*]}"
  sudo apt-get update -qq
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq "${missing[@]}"
else
  info "Python 3 mit venv und pip, curl: vorhanden"
fi

if ! command -v docker >/dev/null; then
  info "Installiere Docker über das offizielle Skript von get.docker.com"
  curl -fsSL https://get.docker.com | sudo sh
else
  info "Docker: vorhanden"
fi
if ! sudo docker compose version >/dev/null 2>&1; then
  info "Installiere Docker Compose"
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq docker-compose-plugin
fi
info "$(sudo docker --version)"
info "$(sudo docker compose version)"
sudo systemctl enable --now docker >/dev/null 2>&1 || true

relogin=0
if ! id -nG "$USER" | tr ' ' '\n' | grep -qx docker; then
  sudo usermod -aG docker "$USER"
  relogin=1
  info "Benutzer $USER in die Gruppe docker aufgenommen"
fi
# Until the next login the new group is not active, so use sudo for now.
if docker info >/dev/null 2>&1; then use_sudo=0; else use_sudo=1; fi
run_docker() {
  if [ "$use_sudo" -eq 1 ]; then sudo "$@"; else "$@"; fi
}

# --- Files -------------------------------------------------------------------
step "Kursdateien nach $TARGET kopieren"

mkdir -p "$TARGET"
# Copy only files that do not exist yet, never overwrite.
tar -C "$HERE/lab" -cf - . | tar -C "$TARGET" -xf - --skip-old-files
info "Fertig. Vorhandene Dateien wurden nicht überschrieben."

# NiFi and Connect run as user 1000 in their containers and write into data.
if [ "$(id -u)" -ne 1000 ]; then
  chmod 777 "$TARGET/data"
  info "Eigene Benutzernummer ist $(id -u), nicht 1000: Ordner data für alle beschreibbar gemacht."
fi

# --- Python ------------------------------------------------------------------
step "Python-Umgebung in $TARGET/python/.venv"

cd "$TARGET/python"
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q --disable-pip-version-check "$PY_LIB"
info "confluent-kafka $(.venv/bin/python -c 'import confluent_kafka; print(confluent_kafka.version()[0])')"

# --- Services ----------------------------------------------------------------
step "Dienste starten (beim ersten Mal einige Minuten, die Images werden geladen)"

cd "$TARGET"
run_docker docker compose up -d </dev/null

# --- Checks ------------------------------------------------------------------
step "Warten, bis alles antwortet (höchstens $((WAIT_SECONDS / 60)) Minuten)"

deadline=$(( $(date +%s) + WAIT_SECONDS ))
wait_for() {  # description, command...
  local what="$1"; shift
  until "$@" </dev/null >/dev/null 2>&1; do
    [ "$(date +%s)" -lt "$deadline" ] || fail "$what antwortet nicht. Nachsehen mit: cd $TARGET && docker compose ps -a"
    sleep 5
  done
  info "$what: ok"
}
healthy() { [ "$(run_docker timeout 30 docker compose ps --format '{{.Health}}' "$1")" = "healthy" ]; }
quorum3() {
  run_docker timeout 30 docker compose exec -T cli bin/kafka-metadata-quorum.sh --bootstrap-server kafka1:9092 describe --status \
    | grep -E '^CurrentVoters:' | grep -o '"id": *[0-9]*' | wc -l | grep -qx 3
}
http_ok() { curl -skf --max-time 10 -o /dev/null "$1"; }
connect_ok() { curl -sf --max-time 10 localhost:8083/connector-plugins | grep -q FileStreamSourceConnector; }
python_ok() { (cd "$TARGET/python" && timeout 30 .venv/bin/python verbindung.py); }

wait_for "Broker 1" healthy kafka1
wait_for "Broker 2" healthy kafka2
wait_for "Broker 3" healthy kafka3
wait_for "Controller, alle drei im Quorum" quorum3
wait_for "Python-Programm verbindung.py" python_ok
wait_for "Kafka Connect, Port 8083" connect_ok
wait_for "Schema Registry, Port 8081" http_ok http://localhost:8081/subjects
wait_for "Kafka UI, Port 8080" http_ok http://localhost:8080/
wait_for "Prometheus, Port 9090" http_ok http://localhost:9090/-/ready
wait_for "Grafana, Port 3000" http_ok http://localhost:3000/api/health
wait_for "NiFi, Port 8443" http_ok https://localhost:8443/nifi/

# --- Done --------------------------------------------------------------------
nifi_user=$(grep -E '^NIFI_USER=' "$TARGET/.env" | cut -d= -f2-)
nifi_pass=$(grep -E '^NIFI_PASSWORD=' "$TARGET/.env" | cut -d= -f2-)
bind=$(grep -E '^BIND_ADDRESS=' "$TARGET/.env" | cut -d= -f2-)

step "Fertig. Die Kursumgebung läuft in $TARGET"
cat <<EOF

    Kafka-Werkzeuge:   cd $TARGET && docker compose exec cli bash
    Python:            cd $TARGET/python && source .venv/bin/activate

    Im Browser des eigenen Rechners, nach Weiterleitung des Ports
    (VS Code: Reiter "Ports" > "Forward a Port"):
      Kafka UI         http://localhost:8080
      NiFi             https://localhost:8443/nifi   Benutzer $nifi_user, Passwort $nifi_pass
      Prometheus       http://localhost:9090
      Grafana          http://localhost:3000
EOF
if [ "$bind" != "127.0.0.1" ]; then
  info ""
  warn "BIND_ADDRESS ist $bind: Die Weboberflächen sind aus dem Netz erreichbar, ohne Anmeldung."
fi
if [ "$relogin" -eq 1 ]; then
  info ""
  info "Einmal ab- und wieder anmelden, damit docker ohne sudo funktioniert."
fi
