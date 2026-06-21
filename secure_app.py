import sqlite3
import hashlib
import json
import subprocess
import re

# CORRECTION 1 : SQL Injection → utiliser les paramètres préparés
def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # SECURISE : on utilise ? comme placeholder, jamais de concatenation
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    return cursor.fetchall()

# CORRECTION 2 : Plus de mot de passe en dur → variable d'environnement
import os
def check_admin(password):
    # SECURISE : mot de passe stocké dans une variable d'environnement
    admin_password = os.environ.get("ADMIN_PASSWORD", "")
    if not admin_password:
        raise ValueError("ADMIN_PASSWORD non défini dans les variables d'environnement")
    return password == admin_password

# CORRECTION 3 : MD5 remplacé par bcrypt / SHA-256
def hash_password(password):
    # SECURISE : SHA-256 avec salt (bcrypt encore mieux en production)
    salt = os.urandom(32)
    key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return salt.hex() + ":" + key.hex()

# CORRECTION 4 : Command Injection → validation stricte de l'input
def ping_host(host):
    # SECURISE : on valide que host est bien une IP ou un domaine
    pattern = r'^[a-zA-Z0-9.\-]+$'
    if not re.match(pattern, host):
        raise ValueError("Hôte invalide")
    # SECURISE : on passe les arguments en liste, pas en string
    subprocess.run(["ping", "-c", "1", host], capture_output=True)

# CORRECTION 5 : Pickle remplacé par JSON
def load_data(data):
    # SECURISE : JSON ne peut pas exécuter de code malveillant
    return json.loads(data)

# CORRECTION 6 : subprocess sans shell=True
def run_command(cmd_list):
    # SECURISE : shell=False (défaut), cmd en liste
    if not isinstance(cmd_list, list):
        raise ValueError("La commande doit être une liste")
    result = subprocess.run(cmd_list, shell=False, capture_output=True)
    return result.stdout

# CORRECTION 7 : Validation input + paramètres préparés
def create_user(username, password):
    # Validation : username alphanumérique uniquement
    if not re.match(r'^[a-zA-Z0-9_]{3,20}$', username):
        raise ValueError("Username invalide")
    if len(password) < 8:
        raise ValueError("Mot de passe trop court")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # SECURISE : paramètres préparés
    hashed = hash_password(password)
    cursor.execute("INSERT INTO users VALUES (?, ?)", (username, hashed))
    conn.commit()

if __name__ == "__main__":
    print("Application sécurisée chargée avec succès")
    print(hash_password("monmotdepasse"))
