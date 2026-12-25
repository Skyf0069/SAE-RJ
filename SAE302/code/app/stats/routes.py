"""Pages des statistiques : choix des machines, puis occupation des disques."""
from concurrent.futures import ThreadPoolExecutor

from flask import Blueprint, render_template, request

from app.auth.droits import CONSULTATION, privilege_requis
from app.choix_collecte import collecte
from app.models import MontageSuivi, Serveur

bp = Blueprint("stats", __name__, url_prefix="/stats")


@bp.route("/")
@privilege_requis(CONSULTATION)
def index():
    """Affiche la liste des machines à cocher."""
    return render_template("stats_choix.html", serveurs=Serveur.liste())


@bp.route("/resultat")
@privilege_requis(CONSULTATION)
def resultat():
    """Interroge les machines cochées et affiche leurs partitions suivies."""
    choisis = set(request.args.getlist("serveur", type=int))
    machines = [s for s in Serveur.liste() if s.id in choisis]
    if not machines:
        return render_template("stats_choix.html", serveurs=Serveur.liste(),
                               erreur="Choisissez au moins une machine."), 400

    demandes = [(s.nom, s.ip, [m.point for m in MontageSuivi.de_serveur(s.id)])
                for s in machines]
    outil = collecte()
    # Les machines sont interrogées en même temps : une machine éteinte
    # ne fait pas attendre les autres.
    with ThreadPoolExecutor(max_workers=8) as equipe:
        blocs = list(equipe.map(lambda d: interroger(outil, *d), demandes))
    return render_template("stats.html", blocs=blocs, choisis=sorted(choisis))


def interroger(outil, nom, ip, points):
    """Demande les statistiques d'une machine et note ce qui n'a pas marché."""
    bloc = {"nom": nom, "ip": ip, "points": points, "lignes": [],
            "non_montes": [], "injoignable": False}
    if points:
        try:
            bloc["lignes"] = outil.statistiques(ip, points)
        except outil.ServeurInjoignable:
            bloc["injoignable"] = True
            return bloc
        recus = [ligne["point"] for ligne in bloc["lignes"]]
        bloc["non_montes"] = [p for p in points if p not in recus]
    return bloc
