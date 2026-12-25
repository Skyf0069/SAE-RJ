#!/bin/sh
# autoriser-collecte.sh : autorise LINRJ à lire l'occupation des disques d'une VRAIE machine.
#
# À lancer EN ROOT sur la machine à suivre, avec filtre.sh dans le même dossier :
#   sh autoriser-collecte.sh "ssh-ed25519 AAAA... linrj-collecte"
#
# La clé publique est affichée à la fin de installer.sh (machine application).
# Différence avec preparer-serveur.sh : aucune partition de test n'est créée et
# /etc/fstab n'est pas modifié. Peut être relancé sans danger.

set -eu
CLE="${1:-}"
ICI="$(cd "$(dirname "$0")" && pwd)"
MAISON=/home/diskstat

erreur() { echo "ERREUR : $*" >&2; exit 1; }
[ "$(id -u)" -eq 0 ] || erreur "à lancer en root (su -, ou sudo)."
[ -f "$ICI/filtre.sh" ] || erreur "filtre.sh doit être dans le même dossier que ce script."
case "$CLE" in
    ssh-ed25519\ *|ssh-rsa\ *|ecdsa-sha2-*) ;;
    *) erreur "donnez la clé publique entre guillemets." ;;
esac
command -v sshd >/dev/null || [ -x /usr/sbin/sshd ] || erreur "installez d'abord openssh-server."

# Compte dédié : pas de mot de passe (connexion par clé seulement), pas de sudo.
id diskstat >/dev/null 2>&1 || useradd --create-home --home-dir "$MAISON" --shell /bin/sh diskstat
usermod -p '*' diskstat   # aucun mot de passe possible, mais compte non verrouillé pour SSH

# Le filtre appartient à root : le compte diskstat ne peut pas le changer.
install -d -o root -g root -m 755 "$MAISON/bin"
install -o root -g root -m 755 "$ICI/filtre.sh" "$MAISON/bin/filtre.sh"

install -d -o diskstat -g diskstat -m 700 "$MAISON/.ssh"
echo "command=\"$MAISON/bin/filtre.sh\",restrict $CLE" > "$MAISON/.ssh/authorized_keys"
chown diskstat:diskstat "$MAISON/.ssh/authorized_keys"
chmod 600 "$MAISON/.ssh/authorized_keys"

echo "Terminé sur $(hostname). LINRJ peut lire /etc/fstab et df -k, et rien d'autre."
