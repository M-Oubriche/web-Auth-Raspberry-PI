"""
Mini-Projet : Mini-serveur web d'authentification sur Raspberry Pi
Module : Systèmes Embarqués — LSI1 — FSTT
Année universitaire 2025-2026

Ce serveur Flask implémente :
  - Authentification par formulaire (login / mot de passe)
  - Hachage des mots de passe avec werkzeug (Exercice 3)
  - Ajout d'un troisième utilisateur "professeur" (Exercice 1)
  - Affichage de la date et heure de connexion (Exercice 2)
  - Protection contre la force brute — blocage après 3 tentatives (Exercice 4)
  - Stockage des utilisateurs dans un fichier JSON (Exercice 6 — Bonus)
"""

import json
import os
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

# ---------------------------------------------------------------------------
# Initialisation de l'application Flask
# ---------------------------------------------------------------------------
app = Flask(__name__)

# Clé secrète utilisée pour signer les cookies de session
app.secret_key = "changez-cette-cle-secrete"

# ---------------------------------------------------------------------------
# Exercice 6 (Bonus) : Chargement des utilisateurs depuis un fichier JSON
# au lieu d'un dictionnaire codé en dur
# ---------------------------------------------------------------------------
USERS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "users.json")


def charger_utilisateurs():
    """
    Charge les utilisateurs depuis le fichier users.json.
    Retourne un dictionnaire { "nom": "hash_du_mot_de_passe" }.
    """
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def sauvegarder_utilisateurs(users):
    """
    Sauvegarde le dictionnaire des utilisateurs dans users.json.
    """
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)


def initialiser_utilisateurs():
    """
    Au premier lancement, les mots de passe dans users.json sont en clair.
    Cette fonction les détecte et les remplace par leurs versions hachées.
    Ainsi, après le premier lancement, le fichier ne contient plus que des hash.
    """
    users = charger_utilisateurs()
    modifie = False
    for username, pwd in users.items():
        # Si le mot de passe ne commence pas par le préfixe de hash werkzeug,
        # c'est qu'il est encore en clair → on le hache
        if not pwd.startswith(("pbkdf2:", "scrypt:")):
            users[username] = generate_password_hash(pwd)
            modifie = True
    if modifie:
        sauvegarder_utilisateurs(users)
    return users


# Charger et hacher les mots de passe au démarrage
USERS = initialiser_utilisateurs()

# ---------------------------------------------------------------------------
# Exercice 4 : Protection contre la force brute
# Compteur de tentatives échouées par adresse IP
# ---------------------------------------------------------------------------
MAX_TENTATIVES = 3
tentatives_echouees = {}


# ===========================================================================
# ROUTES
# ===========================================================================

@app.route("/")
def index():
    """
    Route racine : redirige vers welcome si connecté, sinon vers login.
    """
    if session.get("user"):
        return redirect(url_for("welcome"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    """
    Page de connexion.
    - GET  : affiche le formulaire
    - POST : vérifie les identifiants (hash) côté serveur
    """
    error = None
    ip_client = request.remote_addr

    # Exercice 4 : vérifier si l'IP est bloquée
    if tentatives_echouees.get(ip_client, 0) >= MAX_TENTATIVES:
        error = (
            f"Trop de tentatives echouees ({MAX_TENTATIVES}). "
            "Acces temporairement bloque."
        )
        return render_template("login.html", error=error)

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        # Exercice 3 : vérification avec check_password_hash
        if username in USERS and check_password_hash(USERS[username], password):
            # Connexion réussie
            session["user"] = username
            # Exercice 2 : enregistrer la date/heure de connexion
            session["login_time"] = datetime.now().strftime("%d/%m/%Y a %H:%M:%S")
            # Réinitialiser le compteur
            tentatives_echouees.pop(ip_client, None)
            return redirect(url_for("welcome"))
        else:
            # Exercice 4 : incrémenter le compteur
            tentatives_echouees[ip_client] = tentatives_echouees.get(ip_client, 0) + 1
            restantes = MAX_TENTATIVES - tentatives_echouees[ip_client]
            if restantes > 0:
                error = (
                    f"Identifiants invalides. "
                    f"Il vous reste {restantes} tentative(s)."
                )
            else:
                error = (
                    f"Trop de tentatives echouees ({MAX_TENTATIVES}). "
                    "Acces temporairement bloque."
                )

    return render_template("login.html", error=error)


@app.route("/welcome")
def welcome():
    """
    Page d'accueil — accessible uniquement si authentifié.
    Exercice 2 : affiche la date/heure de connexion.
    """
    if not session.get("user"):
        return redirect(url_for("login"))
    return render_template(
        "welcome.html",
        user=session["user"],
        login_time=session.get("login_time", ""),
    )


@app.route("/logout")
def logout():
    """
    Déconnexion : efface la session et redirige vers login.
    """
    session.clear()
    return redirect(url_for("login"))


# ===========================================================================
# Point d'entrée
# ===========================================================================
if __name__ == "__main__":
    # host="0.0.0.0" : accessible depuis tout le réseau local
    # port=5000      : port d'écoute
    # debug=True     : mode développement
    # Pour le service systemd, mettre debug=False
    app.run(host="0.0.0.0", port=5000, debug=True)
