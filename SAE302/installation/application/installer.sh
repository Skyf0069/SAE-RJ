#!/bin/sh
# installer.sh : installe (ou met à jour) LINRJ sur une machine Debian ou Ubuntu.
#
# À lancer EN ROOT, depuis n'importe où :
#   sh installer.sh
#
# Réglages possibles, à écrire devant la commande (exemple : LINRJ_PORT=80 sh installer.sh)
#   LINRJ_PORT      port de l'application (8000 par défaut)
#   LINRJ_DOSSIER   dossier d'installation (/opt/linrj par défaut)
#   LINRJ_ADMIN     identifiant du premier administrateur (demandé sinon)
#   STATS_ADMIN_MDP son mot de passe (demandé sinon, sans l'afficher)
#
# Ce que fait le script :
#   1. installe Python, MariaDB et le client SSH
#   2. crée le compte système « linrj » (sans mot de passe, sans terminal)
#   3. copie l'application et ses bibliothèques dans /opt/linrj
#   4. crée la base MariaDB et le fichier de configuration .env
#   5. crée la clé SSH de collecte
#   6. crée le premier administrateur (obligatoire)
#   7. installe le service systemd, qui démarre avec la machine
# Il peut être relancé : la base, le .env, la clé et les comptes sont gardés.

set -eu
umask 022

PORT="${LINRJ_PORT:-8000}"
DOSSIER="${LINRJ_DOSSIER:-/opt/linrj}"
SOURCE="$(cd "$(dirname "$0")/../../code" && pwd)"
ENVF="$DOSSIER/code/.env"

erreur() { echo "ERREUR : $*" >&2; exit 1; }
etape() { echo; echo "== $*"; }
en_linrj() { runuser -u linrj -- env HOME="$DOSSIER" "$@"; }

[ "$(id -u)" -eq 0 ] || erreur "à lancer en root (su -, ou sudo)."
command -v apt-get >/dev/null || erreur "ce script est prévu pour Debian ou Ubuntu."
[ -f "$SOURCE/run.py" ] || erreur "dossier code/ introuvable à côté de installation/."
case "$PORT" in ''|*[!0-9]*) erreur "LINRJ_PORT doit être un nombre." ;; esac

etape "1. Paquets"
apt-get update -qq
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
    python3 python3-venv mariadb-server openssh-client iputils-ping >/dev/null

etape "2. Compte système linrj"
id linrj >/dev/null 2>&1 ||
    useradd --system --home-dir "$DOSSIER" --shell /usr/sbin/nologin linrj

etape "3. Application dans $DOSSIER"
mkdir -p "$DOSSIER/code" "$DOSSIER/ssh"
rm -rf "$DOSSIER/code/app"
cp -r "$SOURCE/app" "$SOURCE/config.py" "$SOURCE/run.py" "$SOURCE/requirements.txt" "$DOSSIER/code/"
[ -x "$DOSSIER/venv/bin/python" ] || python3 -m venv "$DOSSIER/venv"
"$DOSSIER/venv/bin/pip" install --quiet --disable-pip-version-check -r "$DOSSIER/code/requirements.txt"

etape "4. Base de données et configuration"
if [ -d /run/systemd/system ]; then
    systemctl enable --quiet --now mariadb
fi
if [ -f "$ENVF" ]; then
    echo "Le fichier .env existe déjà : il est gardé tel quel."
else
    # Mots de passe tirés au hasard, en hexadécimal : aucun caractère spécial à encoder.
    MDP_BASE="$(python3 -c 'import secrets; print(secrets.token_hex(24))')"
    SECRET="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
    mariadb <<SQL
CREATE DATABASE IF NOT EXISTS linrj CHARACTER SET utf8mb4;
CREATE USER IF NOT EXISTS 'linrj'@'localhost' IDENTIFIED BY '$MDP_BASE';
ALTER USER 'linrj'@'localhost' IDENTIFIED BY '$MDP_BASE';
GRANT ALL PRIVILEGES ON linrj.* TO 'linrj'@'localhost';
SQL
    (umask 077; cat > "$ENVF" <<FIN
STATS_DB_URI=mysql+pymysql://linrj:$MDP_BASE@localhost/linrj?charset=utf8mb4
STATS_SECRET=$SECRET
STATS_COLLECTE=collecte_ssh
STATS_SSH_UTILISATEUR=diskstat
STATS_SSH_CLE=$DOSSIER/ssh/diskstat_key
STATS_SSH_HOTES_CONNUS=$DOSSIER/ssh/known_hosts
STATS_SSH_DELAI=5
STATS_SESSION_MINUTES=30
FIN
    )
fi

etape "5. Clé SSH de collecte"
[ -f "$DOSSIER/ssh/diskstat_key" ] ||
    ssh-keygen -q -t ed25519 -N '' -C linrj-collecte -f "$DOSSIER/ssh/diskstat_key"
# Le code appartient à root : l'application ne peut pas se modifier elle-même.
chown -R root:root "$DOSSIER/code" "$DOSSIER/venv"
chown root:linrj "$ENVF" && chmod 640 "$ENVF"
chown -R linrj:linrj "$DOSSIER/ssh" && chmod 700 "$DOSSIER/ssh"

etape "6. Premier administrateur"
cd "$DOSSIER/code"
flask_linrj() { en_linrj ${STATS_ADMIN_MDP:+STATS_ADMIN_MDP="$STATS_ADMIN_MDP"} "$DOSSIER/venv/bin/flask" --app run "$@"; }
if flask_linrj etat | grep -q 'dont 0 administrateur'; then
    IDENTIFIANT="${LINRJ_ADMIN:-}"
    until [ -n "$IDENTIFIANT" ]; do
        printf "Identifiant de l'administrateur : "
        read -r IDENTIFIANT || erreur "un administrateur est obligatoire."
    done
    # Trois essais : l'installation ne se termine pas sans administrateur.
    essai=1
    until flask_linrj creer-admin --identifiant "$IDENTIFIANT" --nom "$IDENTIFIANT"; do
        essai=$((essai + 1))
        [ "$essai" -le 3 ] || erreur "un administrateur est obligatoire : relancez le script."
    done
else
    echo "Il y a déjà un administrateur : rien à faire."
fi

etape "7. Service"
sed -e "s|@DOSSIER@|$DOSSIER|g" -e "s|@PORT@|$PORT|g" \
    "$(dirname "$SOURCE")/installation/application/linrj.service" > /etc/systemd/system/linrj.service
if [ -d /run/systemd/system ]; then
    systemctl daemon-reload
    systemctl enable --quiet linrj
    systemctl restart linrj
    sleep 2
    systemctl is-active --quiet linrj || erreur "le service ne démarre pas : journalctl -u linrj -n 50"
fi

echo
echo "== LINRJ est installé : http://$(hostname -I | awk '{print $1}'):$PORT/"
echo
echo "Reste à faire sur CHAQUE machine à suivre (en root), avec cette clé publique :"
echo "  sh autoriser-collecte.sh \"$(cat "$DOSSIER/ssh/diskstat_key.pub")\""
