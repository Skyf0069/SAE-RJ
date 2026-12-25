(function () {
    'use strict';

    var el = function (id) { return document.getElementById(id); };
    var trajet = document.querySelector('.trajet').getAttribute('points').trim().split(' ');
    var boutons = Array.prototype.slice.call(document.querySelectorAll('#croix button'));
    var titreAffiche = null;
    var occupe = false;

    function afficher(e) {
        el('liaison').textContent = e.connecte ? 'Sonde connectée' : 'Sonde injoignable, reconnexion…';
        el('liaison').className = 'liaison' + (e.connecte ? ' ok' : '');
        el('sonde').setAttribute('cx', e.x);
        el('sonde').setAttribute('cy', -e.y);
        el('fait').setAttribute('points', trajet.slice(0, e.pas + 1).join(' '));
        el('pas').textContent = e.pas;
        var texte = e.message;
        if (!e.ouvert) {
            texte = e.partie === 'pause' ? 'Partie en pause.' : 'En attente du lancement de la partie.';
        } else if (e.bloque_s > 0) {
            texte = e.message + ' Commandes bloquées : ' + e.bloque_s + ' s.';
        }
        if (el('message').textContent !== texte) { el('message').textContent = texte; }
        el('message').className = 'message' + (e.alerte ? ' alerte' : '');
        var actif = e.connecte && e.ouvert && !e.enigme && !e.arrive && e.bloque_s === 0;
        boutons.forEach(function (b) { b.disabled = !actif || occupe || e.occupe; });
        el('croix').hidden = !!e.enigme || e.arrive;
        el('enigme').hidden = !e.enigme || !e.ouvert;
        if (e.enigme && titreAffiche !== e.enigme.titre + e.arret) {
            titreAffiche = e.enigme.titre + e.arret;
            el('enigme-titre').textContent = e.enigme.titre;
            el('enigme-texte').textContent = e.enigme.texte;
            el('code').value = '';
        }
    }

    function lire() {
        fetch('/etat').then(function (r) { return r.json(); }).then(afficher).catch(function () {
            el('liaison').textContent = 'Relais injoignable';
            el('liaison').className = 'liaison';
        }).then(function () { window.setTimeout(lire, 400); });
    }

    function envoyer(adresse, donnees) {
        occupe = true;
        return fetch(adresse, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(donnees)
        }).then(function (r) { return r.json(); }).then(function (r) {
            if (!r.ok) { el('message').textContent = r.message; }
        }).catch(function () {}).then(function () {
            window.setTimeout(function () { occupe = false; }, 700);
        });
    }

    boutons.forEach(function (b) {
        b.addEventListener('click', function () { envoyer('/commande', { direction: b.dataset.direction }); });
    });
    el('enigme').addEventListener('submit', function (evenement) {
        evenement.preventDefault();
        envoyer('/code', { code: el('code').value });
        el('code').select();
    });
    lire();
})();
