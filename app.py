
from flask import Flask, render_template_string, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-moi-secret")

USERNAME = os.environ.get("ADMIN_USER", "admin")
PASSWORD_HASH = generate_password_hash(
    os.environ.get("ADMIN_PASSWORD", "Kelyanti2026!")
)

HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kelyanti Hub</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#0b1020;color:white;font-family:Arial,sans-serif}
header{padding:24px;background:#111a30;border-bottom:1px solid #26334d}
h1{margin:0;color:#78a9ff}
main{max-width:950px;margin:35px auto;padding:15px}
.card{background:#151f35;padding:24px;border:1px solid #263957;border-radius:16px;margin-bottom:18px}
input{width:100%;padding:14px;margin:9px 0;background:#0b1020;color:white;border:1px solid #344565;border-radius:9px}
button{padding:13px 20px;background:#3678ed;color:white;border:0;border-radius:9px;cursor:pointer}
a{color:#8eb8ff;text-decoration:none}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:15px}
.error{color:#ff8585}
</style>
</head>
<body>
<header><h1>KELYANTI HUB</h1><p>Votre espace de gestion</p></header>
<main>
{% if not session.get('logged') %}
<div class="card">
<h2>Connexion</h2>
{% if error %}<p class="error">{{error}}</p>{% endif %}
<form method="post">
<input name="username" placeholder="Identifiant" required>
<input name="password" type="password" placeholder="Mot de passe" required>
<button>Se connecter</button>
</form>
</div>
{% else %}
<div class="card">
<h2>Bienvenue sur Kelyanti Hub</h2>
<p>Votre tableau de bord personnel.</p>
<div class="grid">
<div class="card"><h3>🎮 Minecraft</h3><p>Gestion du serveur</p></div>
<div class="card"><h3>⚡ Arduino</h3><p>Projets électroniques</p></div>
<div class="card"><h3>⚙️ Paramètres</h3><p>Configuration</p></div>
<div class="card"><h3>👤 Mon compte</h3><p>Compte administrateur</p></div>
</div>
<a href="/logout">Déconnexion</a>
</div>
{% endif %}
</main>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username == USERNAME and check_password_hash(PASSWORD_HASH, password):
            session["logged"] = True
            return redirect("/")
        error = "Identifiant ou mot de passe incorrect"
    return render_template_string(HTML, error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
