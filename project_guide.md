# 🍓 Mini-Projet : Serveur Web d'Authentification sur Raspberry Pi

## Guide Complet — Expliqué Simplement

---

## 📌 Résumé du Projet

> **En une phrase :** Vous allez installer Linux sur un Raspberry Pi, puis y déployer un petit site web (Flask/Python) qui demande un login et un mot de passe, et affiche "Bienvenue" si les identifiants sont corrects.

```mermaid
flowchart LR
    A["🖥️ Navigateur\n(votre PC)"] -->|"HTTP Request\nhttp://IP-du-Pi:5000"| B["🍓 Raspberry Pi\nServeur Flask"]
    B -->|"Page Login"| A
    A -->|"POST username + password"| B
    B -->|"Vérification"| C{"Identifiants\ncorrects ?"}
    C -->|"✅ Oui"| D["Page Welcome"]
    C -->|"❌ Non"| E["Erreur → Retry"]
```

---

## 🧩 Division du Travail

Le projet se divise en **deux volets indépendants** qui peuvent être préparés **en parallèle** :

| Volet | Ce qu'il faut faire | Qui / Où |
|-------|---------------------|----------|
| **🅰 Raspberry Pi (Hardware/OS)** | Flasher l'OS, configurer le Wi-Fi/SSH, démarrer le Pi, mettre à jour, créer le venv | Sur le Pi physique + carte SD |
| **🅱 Software (Code)** | Écrire `app.py`, les templates HTML, le CSS | Sur votre PC (éditeur de code) |

> [!TIP]
> **Stratégie rapide :** Pendant qu'une personne du trinôme prépare la carte SD et configure le Pi (**Volet A**), les autres peuvent écrire tout le code sur PC (**Volet B**). Une fois le Pi prêt, on copie les fichiers et on lance !

---

## ⏱️ Estimation du Temps

| Étape | Durée estimée |
|-------|---------------|
| Flasher la carte SD | 5–10 min |
| Premier démarrage + SSH | 5 min |
| Mise à jour du système | 10–15 min |
| Installation venv + Flask | 5 min |
| Écriture du code (app.py + templates + CSS) | 15–20 min |
| Test & débogage | 10 min |
| Service systemd | 10 min |
| Hachage mots de passe (bonus) | 10 min |
| **Total** | **~1h – 1h30** |

---

---

# 🅰 VOLET RASPBERRY PI (Hardware / OS)

> Tout ce qui se passe **sur le Pi physique** ou avec la carte SD.

---

## Étape A1 — Télécharger & Installer Raspberry Pi Imager

1. Sur votre **PC**, allez sur : [https://www.raspberrypi.com/software/](https://www.raspberrypi.com/software/)
2. Téléchargez **Raspberry Pi Imager** pour votre OS (Windows/macOS/Linux)
3. Installez-le et lancez-le
4. Insérez votre **carte microSD** (≥ 16 Go) dans le lecteur du PC

> [!WARNING]
> Le flashage **efface TOUT** sur la carte SD. Sauvegardez vos données avant !

---

## Étape A2 — Flasher l'OS sur la carte SD

Dans Raspberry Pi Imager, faites ces 3 choix :

| Choix | Que sélectionner |
|-------|------------------|
| **1. Appareil** | `Raspberry Pi 3` ou `Raspberry Pi 4` (selon votre carte) |
| **2. OS** | `Raspberry Pi OS (64-bit)` — ou la version **Lite** (sans bureau, plus légère) |
| **3. Stockage** | Votre carte microSD |

---

## Étape A3 — Configuration Headless (CRITIQUE ⚠️)

**Avant de cliquer "Écrire"**, l'Imager propose un écran de personnalisation (icône ⚙️). **C'est l'étape la plus importante** — elle permet de démarrer le Pi **sans écran ni clavier** :

| Paramètre | Valeur à mettre | Pourquoi |
|-----------|-----------------|----------|
| **Nom d'hôte** | `raspberrypi` | Pour y accéder via `raspberrypi.local` |
| **Nom d'utilisateur** | `pi` (ou votre choix) | Il n'y a PAS de compte par défaut ! |
| **Mot de passe** | Un mot de passe fort | Pour se connecter en SSH |
| **Wi-Fi SSID** | Le nom de votre réseau Wi-Fi | Pour que le Pi se connecte automatiquement |
| **Wi-Fi Password** | Le mot de passe de votre Wi-Fi | — |
| **Pays Wi-Fi** | `MA` (Maroc) | Réglage des canaux radio |
| **Activer SSH** | ✅ Oui (avec mot de passe) | Accès distant en ligne de commande |
| **Fuseau horaire** | `Africa/Casablanca` | — |

> [!CAUTION]
> Si vous oubliez de configurer SSH et l'utilisateur ici, **le démarrage headless échouera** et vous devrez re-flasher la carte !

Cliquez **"Écrire / Write"** → Attendez la fin (écriture + vérification) → **Éjectez proprement** la carte.

---

## Étape A4 — Premier Démarrage du Pi

1. Insérez la carte microSD dans le Raspberry Pi
2. Branchez le câble Ethernet (si vous n'utilisez pas le Wi-Fi)
3. Branchez l'alimentation → le Pi démarre automatiquement
4. **Attendez 2–3 minutes** (le premier démarrage est plus long, il se reconfigure et peut redémarrer seul)

---

## Étape A5 — Connexion SSH depuis votre PC

Ouvrez un terminal (PowerShell sur Windows, Terminal sur macOS/Linux) :

```bash
ssh pi@raspberrypi.local
```

> Si `raspberrypi.local` ne fonctionne pas, trouvez l'IP du Pi sur l'interface de votre routeur/box, puis :
> ```bash
> ssh pi@192.168.1.XX
> ```

- Tapez `yes` pour accepter l'empreinte de clé
- Entrez votre mot de passe

✅ **Vous devez voir :**
```
pi@raspberrypi:~ $
```

### 🔍 Vérifications rapides :
```bash
uname -m          # Doit afficher : aarch64
hostname -I       # Doit afficher une adresse IP (ex: 192.168.1.42)
```

---

## Étape A6 — Mise à jour du système

```bash
sudo apt update
sudo apt full-upgrade -y
```

> ⏳ Cela peut prendre **10–15 minutes** selon la connexion internet.

---

## Étape A7 — Créer l'environnement Python & installer Flask

```bash
# Installer les outils nécessaires
sudo apt install -y python3-venv python3-full

# Créer le dossier du projet
mkdir ~/webauth && cd ~/webauth

# Créer l'environnement virtuel Python
python3 -m venv venv

# Activer l'environnement virtuel
source venv/bin/activate

# Installer Flask
pip install Flask
```

✅ **Vous devez voir** `(venv)` au début de votre invite de commande :
```
(venv) pi@raspberrypi:~/webauth $
```

### Créer l'arborescence du projet :
```bash
mkdir -p ~/webauth/templates ~/webauth/static
```

L'arborescence finale doit être :
```
~/webauth/
├── venv/                  ← environnement virtuel (déjà créé)
├── app.py                 ← code serveur (à créer - Volet B)
├── templates/
│   ├── login.html         ← page de connexion (à créer - Volet B)
│   └── welcome.html       ← page d'accueil (à créer - Volet B)
└── static/
    └── style.css          ← styles CSS (à créer - Volet B)
```

> [!NOTE]
> À ce stade, le Pi est **prêt** à recevoir le code. Passez au **Volet B** pour le code, puis revenez ici pour les étapes A8+.

---

## Étape A8 — Copier les fichiers du Volet B sur le Pi

**Option 1 — Éditer directement sur le Pi avec `nano` :**
```bash
nano ~/webauth/app.py
# Collez le code, puis Ctrl+O → Entrée → Ctrl+X
```

**Option 2 — Copier depuis votre PC avec `scp` :**
```bash
# Depuis votre PC (PowerShell/Terminal)
scp app.py pi@raspberrypi.local:~/webauth/
scp templates/login.html pi@raspberrypi.local:~/webauth/templates/
scp templates/welcome.html pi@raspberrypi.local:~/webauth/templates/
scp static/style.css pi@raspberrypi.local:~/webauth/static/
```

---

## Étape A9 — Lancer & Tester

```bash
cd ~/webauth
source venv/bin/activate
python app.py
```

✅ Flask affiche :
```
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.1.XX:5000
```

### Test depuis votre PC :
Ouvrez un navigateur et allez à : `http://raspberrypi.local:5000` ou `http://<IP-du-Pi>:5000`

| Test | Résultat attendu |
|------|------------------|
| Login avec `admin` / `admin123` | ✅ Page "Bienvenue, admin !" |
| Login avec `etudiant` / `fstt2026` | ✅ Page "Bienvenue, etudiant !" |
| Login avec des identifiants faux | ❌ Message d'erreur |
| Clic sur "Se déconnecter" | ↩️ Retour à la page de login |

---

## Étape A10 — Déploiement en Service Systemd

Pour que le serveur **démarre automatiquement** au boot du Pi (et survive à la fermeture de SSH) :

### 1. Créer le fichier de service :
```bash
sudo nano /etc/systemd/system/webauth.service
```

### 2. Coller ce contenu :
```ini
[Unit]
Description=Mini serveur web d'authentification Flask
After=network-online.target
Wants=network-online.target

[Service]
User=pi
WorkingDirectory=/home/pi/webauth
ExecStart=/home/pi/webauth/venv/bin/python /home/pi/webauth/app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

> [!IMPORTANT]
> Remplacez `pi` par votre nom d'utilisateur si vous en avez choisi un différent !

### 3. Activer et démarrer :
```bash
sudo systemctl daemon-reload
sudo systemctl enable webauth.service
sudo systemctl start webauth.service
sudo systemctl status webauth.service
```

### 4. Vérification finale :
```bash
sudo reboot
```
Attendez 2 min, puis depuis votre PC ouvrez `http://<IP-du-Pi>:5000` → Le site doit être accessible **sans avoir lancé quoi que ce soit manuellement** ✅

---

---

# 🅱 VOLET SOFTWARE (Code)

> Tout le code à écrire. Vous pouvez le préparer **sur votre PC** pendant que le Pi est en cours de configuration.

---

## Étape B1 — `app.py` (Le Serveur Flask)

C'est le cœur de l'application. Il gère :
- Les **routes** (URLs : `/`, `/login`, `/welcome`, `/logout`)
- La **vérification** des identifiants
- Les **sessions** (pour savoir si l'utilisateur est connecté)

### Version simple (mots de passe en clair — pour commencer) :

```python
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
    """Redirige vers welcome si connecté, sinon vers login."""
    if session.get("user"):
        return redirect(url_for("welcome"))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    """Affiche le formulaire de login et vérifie les identifiants."""
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username in USERS and USERS[username] == password:
            session["user"] = username
            return redirect(url_for("welcome"))
        else:
            error = "Identifiants invalides. Veuillez reessayer."
    return render_template("login.html", error=error)

@app.route("/welcome")
def welcome():
    """Page d'accueil — accessible uniquement si authentifié."""
    if not session.get("user"):
        return redirect(url_for("login"))
    return render_template("welcome.html", user=session["user"])

@app.route("/logout")
def logout():
    """Déconnexion — efface la session."""
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    # host=0.0.0.0 : accessible depuis tout le réseau local
    app.run(host="0.0.0.0", port=5000, debug=True)
```

> [!NOTE]
> **Comment ça marche :**
> - `@app.route("/login")` → quand quelqu'un visite `/login`, Flask appelle la fonction `login()`
> - `request.form` → récupère les données du formulaire HTML
> - `session["user"]` → stocke l'utilisateur connecté dans un cookie signé
> - `host="0.0.0.0"` → le serveur écoute sur toutes les interfaces réseau (pas seulement localhost)

---

## Étape B2 — `templates/login.html` (Page de Connexion)

```html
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

> **Explication :**
> - `{{ url_for('static', filename='style.css') }}` → Flask génère automatiquement le bon chemin vers le CSS
> - `{% if error %}` → affiche le message d'erreur seulement s'il y en a un
> - `method="POST"` → envoie les données du formulaire de manière sécurisée (pas dans l'URL)

---

## Étape B3 — `templates/welcome.html` (Page de Bienvenue)

```html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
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

---

## Étape B4 — `static/style.css` (Feuille de Style)

```css
* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: Arial, sans-serif;
  background: #0f2027;
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
}

.card {
  background: #ffffff;
  padding: 32px;
  border-radius: 12px;
  width: 320px;
  text-align: center;
  box-shadow: 0 10px 30px rgba(0,0,0,0.3);
}

h1 {
  color: #1f3864;
  margin-bottom: 20px;
}

label {
  display: block;
  text-align: left;
  margin: 12px 0 4px;
  font-size: 14px;
}

input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 6px;
}

button, .btn {
  margin-top: 20px;
  width: 100%;
  padding: 10px;
  background: #2e75b6;
  color: #fff;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 15px;
  text-decoration: none;
  display: inline-block;
}

button:hover, .btn:hover {
  background: #1f3864;
}

.error {
  color: #c0392b;
  margin-bottom: 10px;
  font-size: 14px;
}
```

---

## Étape B5 — Version Améliorée avec Hachage des Mots de Passe 🔒

> [!IMPORTANT]
> C'est la **Partie 4** du sujet. Remplacez la version simple de `app.py` par cette version pour plus de sécurité. `werkzeug` est déjà installé avec Flask, pas besoin d'installer quoi que ce soit de plus.

```python
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "changez-cette-cle-secrete"

# On stocke des EMPREINTES (hash), jamais les mots de passe en clair
USERS = {
    "admin":    generate_password_hash("admin123"),
    "etudiant": generate_password_hash("fstt2026"),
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
        password = request.form.get("password", "")
        # check_password_hash compare le mot de passe saisi avec le hash stocké
        if username in USERS and check_password_hash(USERS[username], password):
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
    # Pour le service systemd, mettre debug=False
    app.run(host="0.0.0.0", port=5000, debug=True)
```

> **Différences clés :**
> - `generate_password_hash("admin123")` → transforme le mot de passe en une empreinte irréversible
> - `check_password_hash(hash, password)` → vérifie si un mot de passe correspond à un hash
> - Même si quelqu'un vole le code, il ne voit **jamais** les vrais mots de passe

---

---

# 📋 Checklist Globale — Ordre d'Exécution

Voici l'ordre **optimal** pour réaliser le projet le plus rapidement possible :

```mermaid
gantt
    title Planning du Mini-Projet
    dateFormat X
    axisFormat %s min

    section 🅰 Raspberry Pi
    Flasher la carte SD           :a1, 0, 10
    Premier démarrage + SSH       :a2, 10, 15
    Mise à jour système           :a3, 15, 30
    Venv + Flask                  :a4, 30, 35
    Copier les fichiers           :a5, 35, 40
    Tester l'application          :a6, 40, 50
    Service systemd               :a7, 50, 60

    section 🅱 Software (en parallèle)
    Écrire app.py                 :b1, 0, 15
    Écrire login.html             :b2, 15, 20
    Écrire welcome.html           :b3, 20, 25
    Écrire style.css              :b4, 25, 30
    Ajouter le hachage            :b5, 30, 35
```

### ✅ Checklist pas à pas :

- [ ] **A1.** Télécharger & installer Raspberry Pi Imager
- [ ] **A2.** Flasher Raspberry Pi OS 64-bit sur la carte SD
- [ ] **A3.** Configurer headless (utilisateur, SSH, Wi-Fi) — **NE PAS OUBLIER !**
- [ ] **A4.** Insérer la carte, brancher le Pi, attendre 2-3 min
- [ ] **A5.** Se connecter en SSH (`ssh pi@raspberrypi.local`)
- [ ] **A6.** Vérifier `uname -m` → `aarch64` et `hostname -I` → IP
- [ ] **A7.** Mettre à jour le système (`sudo apt update && sudo apt full-upgrade -y`)
- [ ] **A8.** Installer python3-venv et créer l'environnement virtuel
- [ ] **A9.** Installer Flask (`pip install Flask`)
- [ ] **A10.** Créer l'arborescence (`mkdir -p templates static`)
- [ ] **B1.** Écrire `app.py` (version simple ou avec hachage)
- [ ] **B2.** Écrire `templates/login.html`
- [ ] **B3.** Écrire `templates/welcome.html`
- [ ] **B4.** Écrire `static/style.css`
- [ ] **A11.** Copier les fichiers sur le Pi (ou les éditer avec `nano`)
- [ ] **A12.** Lancer `python app.py` et tester depuis le navigateur du PC
- [ ] **A13.** Créer le service systemd
- [ ] **A14.** Redémarrer le Pi et vérifier que le site est accessible automatiquement
- [ ] **B5.** Implémenter le hachage des mots de passe (version améliorée)

---

# 🔧 Dépannage Rapide

| Problème | Cause | Solution |
|----------|-------|----------|
| `raspberrypi.local` introuvable | mDNS non résolu | Utiliser l'IP directement (trouvée sur le routeur) |
| SSH : `Connection refused` | Pi pas encore prêt / SSH désactivé | Attendre 2 min ; re-flasher avec SSH activé |
| Pi ne rejoint pas le Wi-Fi | Mauvais SSID/mot de passe/pays | Re-flasher avec les bons paramètres (pays = MA) |
| `externally-managed-environment` | pip hors du venv | Faire `source venv/bin/activate` avant `pip install` |
| Page inaccessible depuis le PC | Serveur en 127.0.0.1 | Vérifier `host="0.0.0.0"` dans `app.py` |
| `TemplateNotFound: login.html` | Fichiers mal placés | Vérifier que les HTML sont dans `templates/` |
| Host key warning après re-flash | Nouvelle clé SSH | `ssh-keygen -R raspberrypi.local` puis reconnecter |

---

# 📝 Réponses aux Questions de Compréhension (Section 7.1)

### Q1. Différence entre Raspberry Pi OS et Buildroot ?

| | Raspberry Pi OS | Buildroot |
|---|---|---|
| **Principe** | Image Linux complète prête à l'emploi | Construction sur mesure, paquet par paquet |
| **Cas d'usage** | Prototypage rapide, projets pédagogiques, apps Python | Produits industriels, image minimale, sécurité renforcée |
| **Avantage** | Simple, rapide, tous les outils inclus | Contrôle total, taille minimale |

### Q2. Pourquoi `host="0.0.0.0"` ?

Par défaut, Flask écoute sur `127.0.0.1` (localhost uniquement = seulement accessible depuis le Pi lui-même). Avec `host="0.0.0.0"`, Flask écoute sur **toutes les interfaces réseau** du Pi, ce qui le rend accessible depuis d'autres appareils sur le même réseau (votre PC, téléphone, etc.).

### Q3. À quoi sert l'environnement virtuel Python ?

L'environnement virtuel (`venv`) **isole** les paquets Python du projet du reste du système. Sur Raspberry Pi OS récent (Bookworm), l'installation de paquets avec `pip` directement sur le système est **bloquée** (`externally-managed-environment`). Le venv résout ce problème et permet d'installer Flask et ses dépendances sans conflits.

### Q4. Session Flask et `secret_key` ?

Une **session** Flask est un mécanisme qui stocke des informations sur l'utilisateur (ex: `session["user"] = "admin"`) dans un cookie signé côté client. La `secret_key` est utilisée pour **signer cryptographiquement** ce cookie : sans elle, n'importe qui pourrait falsifier les données de session et se faire passer pour un utilisateur authentifié.

### Q5. Pourquoi ne pas stocker les mots de passe en clair ?

Si un attaquant accède au code ou à la base de données, il obtient directement tous les mots de passe. Avec le **hachage**, seule l'empreinte (irréversible) est stockée. Même en cas de fuite, les mots de passe originaux restent protégés. De plus, les utilisateurs réutilisent souvent les mêmes mots de passe sur plusieurs sites — un vol en clair aurait des conséquences en cascade.

---

# 📸 Livrables à Préparer

Pour le compte rendu (PDF), n'oubliez pas les captures d'écran de :

1. ✅ Connexion SSH réussie au Pi
2. ✅ Résultat de `uname -m` et `hostname -I`
3. ✅ Page de login dans le navigateur
4. ✅ Message d'erreur avec de mauvais identifiants
5. ✅ Page "Welcome" après authentification réussie
6. ✅ Service systemd actif (`sudo systemctl status webauth`)
7. ✅ Le code source complet (`app.py`, templates, CSS)
8. ✅ Les réponses aux questions de compréhension
