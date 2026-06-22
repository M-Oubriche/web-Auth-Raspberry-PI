**½ Module : Systèmes Embarqués** 

**MINI-PROJET Mini-serveur web d'authentification sur Raspberry Pi** 

Année universitaire 2025 – 2026 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

## **Objectifs pédagogiques** 

_À l'issue de ce MINI-PROJET, l'étudiant sera capable de :_ 

- _générer une image Linux adaptée au Raspberry Pi 3 et au Pi 4, puis l'installer sur une carte microSD ;_ 

- _configurer et démarrer le Raspberry Pi en mode « sans écran » (headless) via SSH et Wi-Fi ;_ 

- _mettre en place un environnement Python isolé (environnement virtuel) sur la cible embarquée ;_ 

- _développer un petit serveur web avec le framework Flask (logique back-end, routes, sessions) ;_ 

- _implémenter une authentification simple (page de login, vérification, page « Welcome ») ;_ 

- _déployer l'application et la rendre accessible depuis le réseau local ;_ 

- _identifier les premières bonnes pratiques de sécurité (hachage des mots de passe)._ 

|**Matériel et logiciels nécessaires**|**Matériel et logiciels nécessaires**|
|---|---|
|||
|**Élément**|**Spécification**|
|Carte|Raspberry Pi 3 (Model B/B+) ou Raspberry Pi 4|
|Alimentation|Pi 3 : 5 V / 2,5 A (micro-USB) — Pi 4 : 5 V / 3 A (USB-C)|
|Stockage|Carte microSD ≥ 16 Go, classe 10 (32 Go recommandé)|
|Réseau|Wi-Fi ou câble Ethernet (le PC et le Pi sur le même réseau)|
|Poste de travail|PC sous Windows / macOS / Linux avec lecteur de carte SD|
|Logiciel PC|Raspberry Pi Imager (gratuit, officiel) + un client SSH|
|Composants électroniques|AUCUN — ce MINI-PROJET est 100 % logiciel|



Page 2 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

## **1. Introduction et contexte** 

## **1.1 Linux embarqué et Raspberry Pi** 

Un système embarqué est un système informatique dédié à une fonction précise, intégré dans un produit plus large. Le Linux embarqué désigne l'utilisation du noyau Linux sur ce type de cible : il offre un système multitâche complet (pile réseau, gestion de fichiers, pilotes, services) tout en restant adaptable à des ressources limitées. 

Le Raspberry Pi est une carte de la taille d'une carte de crédit embarquant un processeur ARM, de la mémoire vive, des interfaces (USB, HDMI, GPIO, Wi-Fi). C'est une plateforme idéale pour s'initier au Linux embarqué : assez puissante pour faire tourner une distribution complète, mais suffisamment proche du « bare metal » pour aborder le démarrage, les services et le déploiement. 

## **1.2 Deux approches pour « générer un Linux »** 

Construire le système Linux d'une cible embarquée peut se faire de deux façons. Il est important de bien situer ce MINI-PROJET par rapport à ces deux familles : 

||||
|---|---|---|
|**Approche**|**Principe**|**Quand l'utiliser**|
|Distribution prête à l'emploi<br>(Raspberry Pi OS)|Une image Linux complète, déjà<br>compilée, que l'on écrit sur la carte SD<br>avec un outil graphique.|Prototypage rapide, applicatif riche<br>(Python, services), apprentissage.<br>→ Approche de CE MINI-PROJET.|
|Construction sur mesure<br>(Buildroot / Yocto)|On compile soi-même un système<br>minimal et optimisé, paquet par<br>paquet, pour la cible.|Produits industriels, image<br>minimale, contrôle total, sécurité<br>durcie. → Vu dans les MINI-PROJET<br>Buildroot du module.|
||||
|ℹ**NOTE — Positionnement de ce MINI-PROJET**<br>Nous utilisons ici Raspberry Pi OS, une distribution dérivée de Debian, pour « générer »<br>rapidement un système Linux fonctionnel et fiable pour le Pi 3 et le Pi 4. L'objectif est de pouvoir<br>se concentrer sur le cycle complet : système → réseau → application. La construction d'une<br>image personnalisée avec Buildroot fait l'objet des MINI-PROJET dédiés du module.|||
||||



## **1.3 L'application à réaliser** 

Vous allez créer un mini-serveur web local qui : 

- affiche une page de connexion (nom d'utilisateur + mot de passe) ; 

- vérifie les identifiants saisis côté serveur ; 

- autorise ou refuse l'accès en conséquence ; 

- affiche une page « Welcome » lorsque l'utilisateur est authentifié. 

Le schéma ci-dessous illustre le flux de l'application : le navigateur dialogue avec le serveur `Flask` hébergé sur le Raspberry Pi. 

Page 3 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

_Figure 1 — Flux d'authentification du mini-serveur web_ 

## **2. Partie 1 — Générer et installer le système Linux** 

Dans cette partie, vous allez préparer une carte microSD contenant un système Linux prêt à démarrer sur Raspberry Pi 3 ou Pi 4, configuré pour un usage « sans écran » (headless). 

## **2.1 Pi 3 ou Pi 4 : quelle architecture ?** 

Le Pi 3 comme le Pi 4 possèdent un processeur ARM 64 bits. On recommande aujourd'hui la version 64 bits de Raspberry Pi OS pour les deux. Les différences pratiques sont les suivantes : 

|**Caractéristique**|**Raspberry Pi 3**|**Raspberry Pi 4**|
|---|---|---|
|CPU|Quad-core Cortex-A53 @ 1,2–1,4<br>GHz|Quad-core Cortex-A72 @ 1,5 GHz|
|RAM|1 Go|2 / 4 / 8 Go|
|Architecture|ARM  (ARMv8)|ARM  (ARMv8)|
|Alimentation|micro-USB 5 V / 2,5 A|USB-C 5 V / 3 A|
|Sortie vidéo|HDMI plein format|2× micro-HDMI|
|OS recommandé|Raspberry Pi OS (64 bits)|Raspberry Pi OS (64 bits)|



✓ **ASTUCE — Image complète ou « Lite » ?** 

Pour un serveur sans écran, la variante Raspberry Pi OS Lite (sans bureau graphique) est plus légère et démarre plus vite. Si vous débutez et souhaitez un bureau, choisissez la version complète : la suite du MINI-PROJET reste identique. 

## **2.2 Installer Raspberry Pi Imager** 

1. Sur votre PC, téléchargez l'outil officiel `Raspberry Pi Imager` depuis : 

`htMini-Projets://www.raspberrypi.com/software/` 

Page 4 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

2. Installez puis lancez l'application. Insérez la carte microSD dans le lecteur du PC. 

⚠ **ATTENTION — L'écriture efface tout** 

Le flashage efface intégralement la carte microSD. Vérifiez que vous sélectionnez bien la bonne carte et sauvegardez vos données au préalable. 

## **2.3 Choisir l'appareil, l'OS et le stockage** 

Dans Raspberry Pi Imager, trois choix successifs apparaissent : 

1. Choisir l'appareil : sélectionnez `Raspberry Pi 3` ou `Raspberry Pi 4` selon votre carte. L'outil filtre alors les OS compatibles. 

2. Choisir l'OS : `Raspberry Pi OS (64-bit)` (ou « Raspberry Pi OS Lite (64-bit) » pour la version sans bureau). 

3. Choisir le stockage : sélectionnez votre carte microSD. 

## **2.4 Pré-configurer le démarrage « sans écran » (headless)** 

Avant d'écrire la carte, l'Imager propose un assistant de personnalisation. C'est l'étape clé : elle évite d'avoir à brancher écran et clavier sur le Pi. Renseignez : 

||||
|---|---|---|
|**Paramètre**|**Valeur conseillée**|**Rôle**|
|Nom d'hôte (hostname)|raspberrypi|Nom du Pi sur le réseau → raspberrypi.local|
|Nom d'utilisateur|pi (ou votre choix)|Aucun compte par défaut n'existe : il faut le<br>créer|
|Mot de passe|un mot de passe fort|Identifiants de connexion SSH|
|Wi-Fi (SSID + clé)|votre réseau|Connexion sans fil au premier démarrage|
|Pays Wi-Fi|MA (Maroc)|Conformité des canaux radio|
|Activer SSH|Oui (mot de passe)|Accès distant en ligne de commande|
|Fuseau / clavier|Africa/Casablanca|Localisation du système|
||||
|ℹ**NOTE — Plus de compte « pi/raspberry » par défaut**<br>Pour des raisons de sécurité, Raspberry Pi OS ne fournit plus d'utilisateur par défaut et SSH est<br>désactivé d'origine. Vous DEVEZ donc définir l'utilisateur, le mot de passe et activer SSH dans cet<br>assistant, sinon le démarrage headless échouera.|||
||||



1. Validez l'écriture (« Écrire / Write »). L'opération dure quelques minutes (écriture + vérification). 

2. À la fin, éjectez proprement la carte et insérez-la dans le Raspberry Pi. 

## **2.5 Premier démarrage et connexion SSH** 

1. Insérez la carte dans le Pi, branchez le câble réseau si vous utilisez l'Ethernet, puis l'alimentation. Le Pi démarre automatiquement. 

2. Patientez 2 à 3 minutes au premier démarrage (le système s'auto-configure et redémarre parfois une fois). 

3. Depuis le terminal de votre PC, connectez-vous en SSH (remplacez `pi` par votre utilisateur) : 

Page 5 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

```
Terminal (PC)
```

```
ssh pi@raspberrypi.local
```

Si `raspberrypi.local` n'est pas résolu, utilisez l'adresse IP du Pi (trouvée sur l'interface de votre box/routeur), par exemple : 

```
Terminal (PC)
```

```
ssh pi@192.168.1.42
```

4. Acceptez l'empreinte de la clé (tapez `yes` ) puis saisissez votre mot de passe. Vous obtenez l'invite du Pi : 

```
pi@raspberrypi:~ $
```

## **2.6 Mettre à jour le système** 

Une fois connecté au Pi, mettez la distribution à jour : 

```
Terminal (Raspberry Pi)
```

```
sudo apt update
sudo apt full-upgrade -y
```

✔ **POINT DE CONTRÔLE — Vérifiez votre progression** 

Avant de continuer, assurez-vous que : 

- le Pi démarre et est joignable en SSH ; 

- la commande `uname -m` renvoie `aarch64` (système 64 bits) ; 

- la commande `hostname -I` affiche bien une adresse IP locale. 

## **3. Partie 2 — Développer l'application Flask** 

Flask est un micro-framework web en Python. Il permet de définir des _routes_ (URL) associées à des fonctions Python qui renvoient des pages HTML. C'est l'outil idéal pour notre mini-serveur d'authentification. 

## **3.1 Créer le dossier de projet et l'environnement virtuel** 

⚠ **ATTENTION — Pip nécessite un environnement virtuel** 

Depuis Raspberry Pi OS « Bookworm », l'installation de paquets Python directement sur le système est bloquée (erreur `externally-managed-environment` ). Il faut donc créer un 

environnement virtuel (venv) — c'est aussi une bonne pratique d'isolation des dépendances. 

Sur le Pi (en SSH), créez le projet, l'environnement virtuel, puis installez Flask : 

```
Terminal (Raspberry Pi)
```

```
sudo apt install -y python3-venv python3-full
mkdir ~/webauth && cd ~/webauth
python3 -m venv venv
source venv/bin/activate
pip install Flask
```

Page 6 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

Une fois l'environnement activé, l'invite est précédée de `(venv)` . Pour le quitter plus tard, tapez `deactivate` . 

## **3.2 Structure du projet** 

Organisez le dossier de la manière suivante. Flask cherche par convention les pages dans templates/ et les fichiers statiques (CSS) dans static/ : 

```
webauth/
├── venv/                (environnement virtuel)
├── app.py               (logique du serveur)
├── templates/
│   ├── login.html       (page de connexion)
│   └── welcome.html     (page d'accueil)
└── static/
    └── style.css        (feuille de style)
```

Créez les sous-dossiers : 

```
Terminal (Raspberry Pi)
```

```
mkdir -p ~/webauth/templates ~/webauth/static
```

✓ **ASTUCE — Éditer les fichiers sur le Pi** 

En SSH, utilisez l'éditeur `nano` , par exemple : `nano ~/webauth/app.py` . Collez le code, puis enregistrez avec Ctrl+O, Entrée, et quittez avec Ctrl+X. 

## **3.3 Le code du serveur — app.py** 

Ce fichier définit les routes `/login` , `/welcome` et `/logout` . La vérification des identifiants se fait côté serveur, et l'état de connexion est conservé dans une _session_ signée. 

```
app.py
```

```
from flask import Flask, render_template, request, redirect, url_for, session
app = Flask(__name__)
# Clé secrète utilisée pour signer les cookies de session
app.secret_key = "changez-cette-cle-secrete"
# Base d'utilisateurs (à des fins pédagogiques uniquement)
USERS = {
    "admin": "admin123",
    "etudiant": "fstt2026",
}
@app.route("/")
def index():
    if session.get("user"):
        return redirect(url_for("welcome"))
    return redirect(url_for("login"))
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
```

Page 7 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

```
        password = request.form.get("password", "")
        if username in USERS and USERS[username] == password:
            session["user"] = username
            return redirect(url_for("welcome"))
        else:
            error = "Identifiants invalides. Veuillez reessayer."
    return render_template("login.html", error=error)
@app.route("/welcome")
def welcome():
    if not session.get("user"):
        return redirect(url_for("login"))
    return render_template("welcome.html", user=session["user"])
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))
if __name__ == "__main__":
    # host=0.0.0.0 : accessible depuis tout le reseau local
    app.run(host="0.0.0.0", port=5000, debug=True)
```

## **3.4 La page de connexion — templates/login.html** 

```
templates/login.html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Connexion</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
  <div class="card">
    <h1>Connexion</h1>
    {% if error %}
      <p class="error">{{ error }}</p>
    {% endif %}
    <form method="POST" action="{{ url_for('login') }}">
      <label for="username">Nom d'utilisateur</label>
      <input type="text" id="username" name="username" required>
      <label for="password">Mot de passe</label>
      <input type="password" id="password" name="password" required>
      <button type="submit">Se connecter</button>
    </form>
  </div>
</body>
</html>
```

## **3.5 La page d'accueil — templates/welcome.html** 

```
templates/welcome.html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
```

Page 8 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

```
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Bienvenue</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
  <div class="card">
    <h1>Bienvenue, {{ user }} !</h1>
    <p>Vous etes authentifie avec succes sur le serveur Raspberry Pi.</p>
    <a class="btn" href="{{ url_for('logout') }}">Se deconnecter</a>
  </div>
</body>
</html>
```

## **3.6 La feuille de style — static/style.css** 

Cette feuille de style donne une apparence soignée aux deux pages (facultatif mais recommandé) : 

```
static/style.css
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: Arial, sans-serif;
  background: #0f2027;
  display: flex; justify-content: center; align-items: center;
  min-height: 100vh;
}
.card {
  background: #ffffff; padding: 32px; border-radius: 12px;
  width: 320px; text-align: center;
  box-shadow: 0 10px 30px rgba(0,0,0,0.3);
}
h1 { color: #1f3864; margin-bottom: 20px; }
label { display: block; text-align: left; margin: 12px 0 4px; font-size: 14px; }
input { width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 6px; }
button, .btn {
  margin-top: 20px; width: 100%; padding: 10px;
  background: #2e75b6; color: #fff; border: none; border-radius: 6px;
  cursor: pointer; font-size: 15px; text-decoration: none; display: inline-block;
}
button:hover, .btn:hover { background: #1f3864; }
.error { color: #c0392b; margin-bottom: 10px; font-size: 14px; }
```

## **3.7 Lancer et tester l'application** 

Depuis le dossier du projet, avec l'environnement virtuel activé : 

```
Terminal (Raspberry Pi)
cd ~/webauth
source venv/bin/activate
python app.py
```

Flask affiche alors quelque chose comme : 

- `Running on all addresses (0.0.0.0)` 

- `Running on htMini-Projet://127.0.0.1:5000` 

- `Running on htMini-Projet://192.168.1.42:5000` 

- ✔ **POINT DE CONTRÔLE — Test rapide** 

Page 9 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

Depuis un navigateur sur le PC (même réseau), ouvrez `htMini-` 

`Projet://raspberrypi.local:5000` ou `htMini-Projet://<IP-du-Pi>:5000` . Testez : 

- identifiants `admin` / `admin123` → la page « Welcome » doit s'afficher ; 

- identifiants erronés → un message d'erreur doit apparaître. 

## **4. Partie 3 — Déploiement et accès réseau** 

## **4.1 Rendre le serveur accessible sur le réseau** 

Dans `app.py` , le paramètre `host="0.0.0.0"` indique à Flask d'écouter sur toutes les interfaces réseau du Pi, et non uniquement en local. C'est ce qui permet d'accéder au serveur depuis un autre appareil du réseau. 

Pour connaître l'adresse IP du Pi : 

```
Terminal (Raspberry Pi)
hostname -I
```

Accédez ensuite au serveur depuis n'importe quel appareil du réseau (PC, téléphone) à l'adresse `htMini-Projet://<IP-du-Pi>:5000` . 

## **4.2 Lancer le serveur automatiquement au démarrage (service systemd)** 

Tant que le serveur est lancé manuellement, il s'arrête dès que vous fermez la session SSH. Pour qu'il démarre automatiquement avec le Pi et redémarre en cas de panne, on crée un service systemd. 

1. Créez le fichier de service : 

```
Terminal (Raspberry Pi)
```

```
sudo nano /etc/systemd/system/webauth.service
```

2. Saisissez le contenu suivant (remplacez `pi` par votre nom d'utilisateur) : 

```
webauth.service
```

```
[Unit]
Description=Mini serveur web d'authentification Flask
After=network-online.target
Wants=network-online.target
```

```
[Service]
User=pi
WorkingDirectory=/home/pi/webauth
ExecStart=/home/pi/webauth/venv/bin/python /home/pi/webauth/app.py
Restart=always
```

```
[Install]
WantedBy=multi-user.target
```

3. Activez et démarrez le service : 

```
Terminal (Raspberry Pi)
sudo systemctl daemon-reload
sudo systemctl enable webauth.service
```

Page 10 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

```
sudo systemctl start webauth.service
sudo systemctl status webauth.service
```

✓ **ASTUCE — Désactiver le mode debug en service** 

Pour un déploiement en service, mettez `debug=False` dans `app.run(...)` . Le mode debug est pratique en développement mais ne doit pas rester actif en production. 

✔ **POINT DE CONTRÔLE — Validation finale** 

Redémarrez le Pi puis vérifiez, depuis un autre appareil, que la page de connexion répond sans avoir relancé quoi que ce soit manuellement. Le déploiement est alors complet. 

## **5. Partie 4 — Pour aller plus loin : sécuriser l'authentification** 

La version actuelle stocke les mots de passe en clair dans le code : c'est acceptable pour comprendre la mécanique, mais inacceptable en pratique. Voici la première amélioration de sécurité à apporter. 

## **5.1 Hacher les mots de passe** 

La bibliothèque `werkzeug` (installée avec Flask) fournit des fonctions de hachage. On ne stocke jamais le mot de passe, mais son empreinte : 

```
app.py (extrait amélioré)
from werkzeug.security import generate_password_hash, check_password_hash
# On stocke des empreintes, jamais les mots de passe en clair
USERS = {
    "admin":    generate_password_hash("admin123"),
    "etudiant": generate_password_hash("fstt2026"),
}
# Verification lors du login :
if username in USERS and check_password_hash(USERS[username], password):
    session["user"] = username
    return redirect(url_for("welcome"))
```

## ⛔ **SÉCURITÉ — Bonnes pratiques de sécurité** 

- Définir une `secret_key` longue et aléatoire (jamais codée en dur dans un dépôt public). 

- Ne jamais stocker de mots de passe en clair : toujours une empreinte (hash + sel). 

- • Limiter le nombre de tentatives de connexion (protection contre la force brute). 

- Servir l'application derrière HTMINI-PROJETS et un serveur de production (ex. `gunicorn` + `nginx` ) plutôt que le serveur de développement de Flask. 

Page 11 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

## **6. Dépannage (problèmes fréquents)** 

||||
|---|---|---|
|**Symptôme**|**Cause probable**|**Solution**|
|raspberrypi.local introuvable|mDNS non résolu sur le<br>réseau/PC|Utiliser l'adresse IP du Pi (interface de la box,<br>ou hostname -I)|
|SSH : Connection refused|Le Pi n'a pas fini de démarrer /<br>SSH non activé|Attendre 1–2 min ; vérifier que SSH a bien été<br>activé dans l'Imager|
|Le Pi ne rejoint pas le Wi-Fi|Mauvais code pays ou SSID/clé<br>erronés|Re-flasher avec le bon pays (MA) ; sinon<br>brancher en Ethernet|
|error: externally-managed-<br>environment|pip hors environnement virtuel|Activer le venv : source venv/bin/activate<br>avant pip install|
|Page inaccessible depuis le<br>PC|Serveur en 127.0.0.1 ou pare-<br>feu|Vérifier host="0.0.0.0" ; utiliser htMini-<br>Projet://<IP>:5000|
|TemplateNotFound:<br>login.html|Mauvaise arborescence|Les pages doivent être dans le dossier<br>templates/|
|Host key warning après re-<br>flash|Nouvelle empreinte de la carte|ssh-keygen -R raspberrypi.local puis se<br>reconnecter|



## **7. Questions et exercices d'approfondissement** 

## **7.1 Questions de compréhension** 

- Q1. Quelle est la différence entre utiliser Raspberry Pi OS et construire une image avec Buildroot ? Donnez un cas d'usage pour chacune. 

- Q2. Pourquoi le paramètre `host="0.0.0.0"` est-il nécessaire pour accéder au serveur depuis un autre appareil ? 

- Q3. À quoi sert l'environnement virtuel Python ? Quel problème résout-il sur Raspberry Pi OS récent ? 

- Q4. Qu'est-ce qu'une _session_ Flask et pourquoi la `secret_key` est-elle importante ? 

Q5. Pourquoi ne faut-il jamais stocker les mots de passe en clair ? 

## **7.2 Exercices pratiques** 

1. Ajoutez un troisième utilisateur et testez sa connexion. 

2. Modifiez la page « Welcome » pour afficher la date et l'heure de connexion. 

3. Implémentez le hachage des mots de passe (Partie 5) et vérifiez que la connexion fonctionne toujours. 

4. Ajoutez un compteur de tentatives échouées et bloquez après 3 essais. 

5. Transformez le serveur en service systemd et démontrez qu'il survit à un redémarrage du Pi. 

6. Bonus : déplacez la base d'utilisateurs dans un fichier (JSON ou SQLite) au lieu du dictionnaire codé en dur. 

Page 12 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

Mini-Projet — Mini-serveur web d'authentification (Raspberry Pi) 

LSI1 — FSTT 

## **8. Livrables et grille d'évaluation** 

## **8.1 Livrables attendus** 

- Une démonstration réelle du mini-projet 

- Un compte rendu (PDF) décrivant les étapes réalisées, avec captures d'écran : connexion SSH, page de login, page Welcome, message d'erreur. 

- Le code source du projet ( `app.py` , `templates/` , `static/` ). 

- Les réponses aux questions de compréhension (section 7.1). 

## **Annexe — Aide-mémoire des commandes** 

|||
|---|---|
|**Commande**|**Rôle**|
|ssh user@raspberrypi.local|Se connecter au Pi en SSH|
|hostname -I|Afficher l'adresse IP du Pi|
|uname -m|Vérifier l'architecture (aarch64 = 64 bits)|
|sudo apt update && sudo apt full-upgrade -y|Mettre à jour le système|
|python3 -m venv venv|Créer un environnement virtuel|
|source venv/bin/activate|Activer l'environnement virtuel|
|deactivate|Quitter l'environnement virtuel|
|pip install Flask|Installer Flask (dans le venv)|
|python app.py|Lancer le serveur Flask|
|sudo systemctl status webauth|État du service de déploiement|
|sudo reboot|Redémarrer le Raspberry Pi|



Page 13 / 13 

½ Module Systèmes Embarqués & Linux Embarqué 

