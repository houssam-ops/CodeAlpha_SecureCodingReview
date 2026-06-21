import sqlite3
import os
import hashlib
import pickle
import subprocess

# VULNERABILITE 1 : SQL Injection
def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # DANGEREUX : on colle directement l'input dans la requête SQL
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchall()

# VULNERABILITE 2 : Mot de passe en clair dans le code (Hardcoded password)
def check_admin(password):
    admin_password = "admin123"  # DANGEREUX : mot de passe visible dans le code
    if password == admin_password:
        return True
    return False

# VULNERABILITE 3 : MD5 pour hasher les mots de passe (algorithme cassé)
def hash_password(password):
    # DANGEREUX : MD5 est obsolète et facilement cassable
    return hashlib.md5(password.encode()).hexdigest()

# VULNERABILITE 4 : Command Injection
def ping_host(host):
    # DANGEREUX : l'input utilisateur est passé directement dans une commande système
    os.system("ping -c 1 " + host)

# VULNERABILITE 5 : Deserialisation dangereuse
def load_data(data):
    # DANGEREUX : pickle peut exécuter du code malveillant
    return pickle.loads(data)

# VULNERABILITE 6 : Subprocess avec shell=True
def run_command(cmd):
    # DANGEREUX : shell=True permet l'injection de commandes
    result = subprocess.run(cmd, shell=True, capture_output=True)
    return result.stdout

# VULNERABILITE 7 : Pas de validation d'input
def create_user(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # DANGEREUX : aucune validation, SQL injection possible
    cursor.execute("INSERT INTO users VALUES ('" + username + "', '" + password + "')")
    conn.commit()

if __name__ == "__main__":
    print(get_user("admin"))
    print(check_admin("admin123"))
    print(hash_password("monmotdepasse"))
    ping_host("google.com")

