#!/bin/sh
# filtre.sh : commande forcée du compte de collecte « diskstat » (SAÉ 3.02, LINRJ)
#
# Placé dans authorized_keys :  command="/home/diskstat/bin/filtre.sh",restrict ssh-ed25519 AAAA...
# Quelle que soit la commande demandée par le client SSH, sshd lance CE script
# et met la commande demandée dans $SSH_ORIGINAL_COMMAND (comme au TP5 de R202).
# Seules deux commandes de lecture sont autorisées :
#   cat /etc/fstab
#   df -k [point ...]        (points de montage absolus, ex. /data1 /home)
# Tout le reste est refusé.

refuser() {
    echo "LINRJ : commande refusée" >&2
    exit 1
}

cmd="$SSH_ORIGINAL_COMMAND"

# 1. Caractères autorisés uniquement : lettres, chiffres, espace, . _ / -
#    => refuse ; | & $ ` < > ( ) * ? guillemets, retours à la ligne, etc.
case "$cmd" in
    "" | *[!A-Za-z0-9\ ._/-]*) refuser ;;
esac

# 2. cat /etc/fstab, exactement
if [ "$cmd" = "cat /etc/fstab" ]; then
    exec cat /etc/fstab
fi

# 3. df -k suivi de points de montage absolus
set -f              # pas d'expansion de motifs
set -- $cmd         # découpe la commande en mots
[ "$1" = "df" ] && [ "$2" = "-k" ] || refuser
shift 2
for point in "$@"; do
    case "$point" in
        /*) ;;
        *) refuser ;;
    esac
done
# LC_ALL=C : titres en anglais et format stable ; -P : une ligne par partition
exec env LC_ALL=C df -kP -- "$@"
