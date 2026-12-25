#!/bin/sh
# desinstaller.sh : retire LINRJ (service, dossier, base, compte). À lancer en root.
# MariaDB et Python restent installés : ils peuvent servir à autre chose.
set -eu
DOSSIER="${LINRJ_DOSSIER:-/opt/linrj}"
[ "$(id -u)" -eq 0 ] || { echo "ERREUR : à lancer en root." >&2; exit 1; }
[ -f "$DOSSIER/code/run.py" ] || { echo "ERREUR : LINRJ n'est pas dans $DOSSIER." >&2; exit 1; }
printf "Supprimer LINRJ, sa base et tous ses comptes ? Tapez OUI : "
read -r reponse
[ "$reponse" = "OUI" ] || { echo "Rien n'a été supprimé."; exit 0; }
if [ -d /run/systemd/system ]; then
    systemctl disable --quiet --now linrj 2>/dev/null || true
fi
rm -f /etc/systemd/system/linrj.service
mariadb -e "DROP DATABASE IF EXISTS linrj; DROP USER IF EXISTS 'linrj'@'localhost';"
rm -rf "$DOSSIER/code" "$DOSSIER/venv" "$DOSSIER/ssh"
rmdir "$DOSSIER" 2>/dev/null || true
userdel linrj 2>/dev/null || true
echo "LINRJ est désinstallé."
