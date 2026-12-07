#!/bin/sh
# preparer-serveur.sh : prépare une machine suivie par LINRJ (SAÉ 3.02)
#
# À lancer EN ROOT sur la machine à suivre (ex. serveur2) :
#   sh preparer-serveur.sh "ssh-ed25519 AAAA... linrj-collecte" [type_partition_2]
#
#   1er argument : la clé PUBLIQUE de collecte (contenu de diskstat_key.pub,
#                  générée sur la machine application).
#   2e argument  : type de la 2e partition de test : ext3 (défaut), vfat ou ext2.
#
# Ce que fait le script (mêmes étapes que sur serveur1, voir SUIVI.md) :
#   1. installe dosfstools, sauvegarde /etc/fstab
#   2. crée 2 partitions de test (fichiers images montés en boucle) :
#        /srv/d1.img -> /data1 (ext4, 200 Mo)   /srv/d2.img -> /data2 (type choisi, 100 Mo)
#      les déclare dans /etc/fstab, les monte et les remplit un peu
#   3. crée le compte dédié diskstat (sans mot de passe, sans sudo)
#   4. installe la commande forcée /home/diskstat/bin/filtre.sh (propriété root)
#   5. autorise la clé avec command="...filtre.sh",restrict
# Il peut être relancé sans danger : ce qui existe déjà n'est pas refait.

set -eu

CLE="${1:-}"
TYPE2="${2:-ext3}"

erreur() { echo "ERREUR : $*" >&2; exit 1; }

[ "$(id -u)" -eq 0 ] || erreur "à lancer en root (su -)."
case "$CLE" in
    ssh-ed25519\ *|ssh-rsa\ *|ecdsa-sha2-*) ;;
    *) erreur "1er argument : la clé publique, entre guillemets (\"ssh-ed25519 AAAA... linrj-collecte\")." ;;
esac
case "$TYPE2" in
    ext2|ext3|vfat) ;;
    *) erreur "type de la 2e partition : ext3, ext2 ou vfat (reçu : $TYPE2)." ;;
esac

echo "== 1. Outils et sauvegarde de /etc/fstab"
apt-get update -qq && apt-get install -y -qq dosfstools >/dev/null
[ -f /etc/fstab.bak ] || cp /etc/fstab /etc/fstab.bak

echo "== 2. Partitions de test"
mkdir -p /srv /data1 /data2
# partition fichier taille_Mo type point_de_montage
partition() {
    if [ ! -f "$1" ]; then
        dd if=/dev/zero of="$1" bs=1M count="$2" status=none
        case "$3" in
            vfat) mkfs.vfat "$1" >/dev/null ;;
            *)    "mkfs.$3" -F -q "$1" ;;
        esac
    fi
    grep -q "^$1 " /etc/fstab || echo "$1 $4 $3 loop,nofail 0 0" >> /etc/fstab
}
partition /srv/d1.img 200 ext4 /data1
partition /srv/d2.img 100 "$TYPE2" /data2
systemctl daemon-reload
mount -a
[ -f /data1/test.bin ] || dd if=/dev/zero of=/data1/test.bin bs=1M count=50 status=none
[ -f /data2/test.bin ] || dd if=/dev/zero of=/data2/test.bin bs=1M count=20 status=none

echo "== 3. Compte dédié diskstat"
id diskstat >/dev/null 2>&1 || adduser --disabled-password --comment "" diskstat >/dev/null

echo "== 4. Commande forcée filtre.sh"
mkdir -p /home/diskstat/bin
cat > /home/diskstat/bin/filtre.sh <<'FIN'
#!/bin/sh
# filtre.sh : commande forcée du compte de collecte « diskstat » (SAÉ 3.02, LINRJ)
refuser() {
    echo "LINRJ : commande refusée" >&2
    exit 1
}
cmd="$SSH_ORIGINAL_COMMAND"
case "$cmd" in
    "" | *[!A-Za-z0-9\ ._/-]*) refuser ;;
esac
if [ "$cmd" = "cat /etc/fstab" ]; then
    exec cat /etc/fstab
fi
set -f
set -- $cmd
[ "$1" = "df" ] && [ "$2" = "-k" ] || refuser
shift 2
for point in "$@"; do
    case "$point" in
        /*) ;;
        *) refuser ;;
    esac
done
exec env LC_ALL=C df -kP -- "$@"
FIN
chown -R root:root /home/diskstat/bin
chmod 755 /home/diskstat/bin /home/diskstat/bin/filtre.sh

echo "== 5. Clé autorisée (verrouillée sur filtre.sh)"
mkdir -p /home/diskstat/.ssh
echo "command=\"/home/diskstat/bin/filtre.sh\",restrict $CLE" > /home/diskstat/.ssh/authorized_keys
chown -R diskstat:diskstat /home/diskstat/.ssh
chmod 700 /home/diskstat/.ssh
chmod 600 /home/diskstat/.ssh/authorized_keys

echo
echo "== Terminé sur $(hostname). Vérification :"
tail -2 /etc/fstab
df -k /data1 /data2
ls -l /home/diskstat/bin/filtre.sh /home/diskstat/.ssh/authorized_keys
