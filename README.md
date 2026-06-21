# CodeAlpha_SecureCodingReview

## Description
Secure Code Review - CodeAlpha Cyber Security Internship Task 3.
Audit de sécurité d'une application Python vulnérable avec correction de toutes les failles.

## Failles identifiées et corrigées

| # | Faille | Sévérité | Correction |
|---|--------|----------|------------|
| 1 | SQL Injection | 🔴 High | Paramètres préparés (?) |
| 2 | Hardcoded Password | 🟠 Low | Variable d'environnement |
| 3 | MD5 (algorithme cassé) | 🔴 High | PBKDF2-SHA256 avec salt |
| 4 | Command Injection (os.system) | 🔴 High | subprocess en liste + validation |
| 5 | Pickle dangereux | 🟡 Medium | JSON à la place |
| 6 | subprocess shell=True | 🔴 High | shell=False |
| 7 | Pas de validation input | 🟡 Medium | Regex + longueur minimale |

## Outils utilisés
- **Bandit** : analyse statique Python
- **Inspection manuelle** : review ligne par ligne

## Fichiers
- `vulnerable_app.py` : code original avec 9 failles
- `secure_app.py` : code corrigé et sécurisé
- `rapport_vulnerabilites.txt` : rapport bandit avant correction
- `rapport_secure.txt` : rapport bandit après correction

## Usage
```bash
pip install bandit
bandit -r vulnerable_app.py
bandit -r secure_app.py
```

## Auteur
<Ton Nom> — CodeAlpha Cyber Security Internship
