# APP_BMAD — Bibliothèque personnelle (MVP Django)

Application web **Django 5.2.14** + **MySQL 8.0.x** (charset **utf8mb4**, collation recommandée **`utf8mb4_unicode_ci`** pour la recherche ultérieure).

## Prérequis

- **Python 3.10+** (compatible Django 5.2, voir [documentation Django](https://docs.djangoproject.com/en/stable/faq/install/#what-python-version-can-i-use-with-django))
- **MySQL 8.0.x** avec une base vide créée pour l’application (ex. `CREATE DATABASE app_bmad CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;`)

## Installation (Windows)

```powershell
cd APP_BMAD
py -m venv .venv
.\.venv\Scripts\activate
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
copy .env.example .env
# Éditer .env : SECRET_KEY, DB_*
```

## Installation (Linux / macOS)

```bash
cd APP_BMAD
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
# Éditer .env : SECRET_KEY, DB_*
```

## Vérification et migrations

```bash
python manage.py check
python manage.py migrate
```

## Lancer le serveur de développement

```bash
python manage.py createsuperuser   # une première fois
python manage.py runserver
```

Interface d’admin : <http://127.0.0.1:8000/admin/>

## Tests

```bash
python manage.py test
```

## Pilote MySQL : **PyMySQL** (défaut) et `mysqlclient` (optionnel)

- Ce dépôt épingle **`PyMySQL`** dans `requirements.txt` : installation **sans compilation**, pratique sous Windows et Python récents.
- **`pymysql.install_as_MySQLdb()`** est appelé au démarrage dans `manage.py`, `config/wsgi.py` et `config/asgi.py` **avant** tout import Django utilisant la base (requis pour que l’ORM voie le module `MySQLdb`).
- Pour passer à **`mysqlclient`** (recommandé en production si l’environnement le permet) :
  1. Installez `mysqlclient` (wheel ou build outils C).
  2. Retirez les trois blocs `import pymysql` / `install_as_MySQLdb()` cités ci-dessus.
  3. Retirez `PyMySQL` de `requirements.txt` si vous n’en avez plus besoin.

Les variables `DB_*` restent identiques ; le moteur Django reste `django.db.backends.mysql`.

## Structure

- `config/` — projet Django (settings, URLs racine).
- `library/` — application métier (modèles et vues dans les stories suivantes).

## Recherche (Story 3.1)

La fonctionnalité de recherche, intégrée à la liste des livres (`/books/`), permet de chercher dans les champs **titre, auteur, genre, année de publication et description**. 
- Elle utilise le paramètre GET `q` et l'opérateur ORM `__icontains`.
- Pour que la recherche soit insensible à la casse et aux accents, il est recommandé de configurer la base de données MySQL avec le charset `utf8mb4` et la collation `utf8mb4_unicode_ci` (ou `utf8mb4_0900_ai_ci` sur MySQL 8+).

## Fichiers sensibles

- **`.env`** : ignoré par git ; contient `SECRET_KEY` et identifiants MySQL.
- **`.env.example`** : modèle sans secrets, versionné.
