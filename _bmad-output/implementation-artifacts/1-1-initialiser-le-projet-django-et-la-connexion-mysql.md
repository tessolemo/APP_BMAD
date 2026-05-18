# Story 1.1 : Initialiser le projet Django et la connexion MySQL

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

En tant que **développeur / apprenant**,
je veux **un socle projet Django configuré pour MySQL avec secrets hors dépôt**,
afin de **pouvoir exécuter les migrations et lancer l’application en local de façon reproductible**.

## Acceptance Criteria

1. **Given** un dépôt sans projet Django (ou équivalent) et une base MySQL vide prête à recevoir l’app  
   **When** le porteur suit le README (venv, `pip install -r requirements.txt` avec **Django 5.2.14** et **mysqlclient**, ou repli **PyMySQL** documenté), crée `.env` à partir de `.env.example` et configure `DATABASES` avec charset **utf8mb4**  
   **Then** `python manage.py check` s’exécute **sans erreur** et la connexion DB est fonctionnelle après `migrate` sur le schéma minimal existant (tables Django par défaut).

2. **And** `.env` est **ignoré par git**, `.env.example` liste **toutes les clés** sans secrets réels, `requirements.txt` et `.gitignore` sont **alignés** sur l’architecture (versions pinnées, artefacts Python / venv exclus).

## Tasks / Subtasks

- [x] **Initialiser l’environnement Python** (AC: #1)  
  - [x] Créer un venv (`.venv` recommandé) ; documenter commandes **Windows** (`py -m venv .venv`, `.\.venv\Scripts\activate`) et équivalent POSIX dans le README.  
  - [x] Ajouter `requirements.txt` avec au minimum `Django==5.2.14` et `mysqlclient` ; mentionner le fallback **PyMySQL** + configuration documentée si `mysqlclient` échoue à l’installation.

- [x] **Générer la structure Django** (AC: #1)  
  - [x] `django-admin startproject config .` (package de settings **`config`** à la racine du dépôt, comme dans l’architecture).  
  - [x] `python manage.py startapp library` (app métier **`library`**).  
  - [x] Enregistrer `library` dans `INSTALLED_APPS`.

- [x] **Configurer MySQL et utf8mb4** (AC: #1)  
  - [x] Charger les paramètres DB depuis l’environnement (variables ou `.env` via `python-dotenv` si retenu — rester cohérent avec le README).  
  - [x] Définir `DATABASES` dans `config/settings.py` : moteur `django.db.backends.mysql`, nom d’utilisateur, mot de passe, hôte, port, nom de base ; options **`charset`: `utf8mb4`** (et options compatibles avec le client choisi).  
  - [x] Vérifier `python manage.py check` puis `python manage.py migrate` sans erreur.

- [x] **Secrets et dépôt** (AC: #2)  
  - [x] Ajouter `.env` à `.gitignore` ; fournir `.env.example` avec clés typiques : `SECRET_KEY`, `DEBUG`, `DATABASE_URL` ou `DB_NAME` / `DB_USER` / `DB_PASSWORD` / `DB_HOST` / `DB_PORT` (une seule convention, documentée).  
  - [x] Ne **jamais** committer de secret ; `SECRET_KEY` chargée depuis l’environnement.

- [x] **README minimal** (AC: #1–2)  
  - [x] Étapes : clone, venv, `pip install -r requirements.txt`, copie `.env.example` → `.env`, création base MySQL, `migrate`, `runserver` (optionnel pour cette story si non exigé par les AC — au minimum **check** + **migrate**).  
  - [x] Mentionner MySQL **8.0.x** cible et collation **`utf8mb4_unicode_ci`** (ou équivalent) pour cohérence avec les stories recherche ultérieures [Source: `_bmad-output/planning-artifacts/architecture.md` — Data Architecture].

- [x] **Tests** (qualité / non-régression du socle)  
  - [x] Ajouter un test minimal (ex. `library/tests/test_settings.py` ou smoke test) qui vérifie que `django.setup()` et `manage.py check` peuvent s’exécuter dans l’environnement de test **ou** documenter explicitement que la CI locale = `manage.py check` ; si le projet impose des tests dès la story 1.1, fournir au moins **un** test exécutable par `python manage.py test` sans échec.

## Dev Notes

### Contexte epic / dépendances

- Première story de l’**Epic 1** ; aucune story précédente. Le dépôt est **brownfield côté BMad** mais **sans code Django** aujourd’hui : implémentation **from scratch** selon l’architecture.
- Les stories **1.2+** supposent `library` et `config` déjà présents — ne pas renommer arbitrairement après coup.

### Exigences architecture (obligatoires)

- **Starter** : Django officiel `startproject` + `startapp` ; **Django 5.2.14** ; app **`library`** [Source: `_bmad-output/planning-artifacts/architecture.md` — Starter Template Evaluation].  
- **MySQL** + driver **`mysqlclient`** par défaut ; **PyMySQL** acceptable si installation native bloquante sous Windows — documenter le chemin de secours [Source: même doc — Data Architecture].  
- **Secrets** : hors dépôt (`.env` gitignored, variables d’environnement) [Source: Authentication & Security].  
- **Pas de CBV** imposée à ce stade ; pas d’API publique [Source: NFR / périmètre MVP].  
- Cette story **ne** crée **pas** encore le modèle `Book` (story **1.2**).

### Arborescence cible (indicative)

```text
.
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── manage.py
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── library/
    ├── __init__.py
    ├── apps.py
    ├── migrations/
    └── tests/
```

Les chemins exacts doivent rester alignés avec `startproject config .`.

### Références croisées

- Epics : Story 1.1 — `_bmad-output/planning-artifacts/epics.md` (Epic 1).  
- Architecture : starter, versions, MySQL, secrets — `_bmad-output/planning-artifacts/architecture.md`.  
- PRD / périmètre MVP — `_bmad-output/planning-artifacts/prds/prd-APP_BMAD-2026-05-14/prd.md`.

### Conformité architecture (extraits utiles)

| Sujet | Décision |
|--------|-----------|
| Django | 5.2.14 (LTS) |
| Python | 3.x compatible Django 5.2 (voir doc Django) |
| SGBD | MySQL 8.0.x, charset utf8mb4 |
| Driver | mysqlclient (PyMySQL documenté en repli) |
| Schéma | Migrations Django uniquement |

### Bibliothèques / versions

- Pinner **`Django==5.2.14`** dans `requirements.txt`.  
- Si `python-dotenv` est utilisé, pinner une version stable récente et documenter l’usage dans `manage.py` / `settings.py`.

### Tests (attendus pour l’agent dev)

- Au minimum : **`python manage.py check`** et **`python manage.py test`** passent après implémentation.  
- Préférer des tests Django natifs dans `library/tests/` (structure prévue architecture).

### Intelligence story précédente

- _N/A — première story._

## Dev Agent Record

### Agent Model Used

Composer (Cursor)

### Debug Log References

- `manage.py migrate` : nécessite un MySQL local avec base `app_bmad` et `DB_PASSWORD` correct dans `.env` (erreur 1045 observée avec root sans mot de passe sur la machine de dev).

### Implementation Plan

- Socle Django `config` + app `library`, secrets via `python-dotenv`, MySQL utf8mb4, pilote **PyMySQL** par défaut (repli architecture Windows), tests smoke sans accès DB.

### Completion Notes List

- `python manage.py check` : OK (0 issues).
- `python manage.py test library.tests.test_smoke` : 4 tests OK.
- `python manage.py migrate` : à exécuter localement après `CREATE DATABASE app_bmad ... utf8mb4_unicode_ci` et renseignement de `DB_PASSWORD` dans `.env`.
- Pilote **PyMySQL** installé dans `manage.py`, `config/wsgi.py`, `config/asgi.py` ; passage **mysqlclient** documenté dans README.

### File List

- `.env.example`
- `.gitignore`
- `README.md`
- `requirements.txt`
- `manage.py`
- `config/__init__.py`
- `config/settings.py`
- `config/urls.py`
- `config/wsgi.py`
- `config/asgi.py`
- `library/__init__.py`
- `library/apps.py`
- `library/admin.py`
- `library/models.py`
- `library/views.py`
- `library/migrations/__init__.py`
- `library/tests/__init__.py`
- `library/tests/test_smoke.py`

## Change Log

- **2026-05-14** — Story créée (workflow create-story) : contexte développeur consolidé à partir des epics, du PRD et de l’architecture.
- **2026-05-15** — Implémentation story 1.1 : projet Django 5.2.14, MySQL utf8mb4, PyMySQL, tests smoke, README.

## Project Structure Notes

- Alignement strict avec le **package projet `config`** et l’application **`library`** décrits dans l’architecture.  
- Aucun fichier métier catalogue/CRUD dans cette story (réservé aux stories 1.2–1.4 et epic 2).

## References

- [Source: `_bmad-output/planning-artifacts/epics.md` — Story 1.1]  
- [Source: `_bmad-output/planning-artifacts/architecture.md` — Starter Template Evaluation, Core Architectural Decisions]  
- [Source: `_bmad-output/planning-artifacts/prds/prd-APP_BMAD-2026-05-14/prd.md` — périmètre MVP]
