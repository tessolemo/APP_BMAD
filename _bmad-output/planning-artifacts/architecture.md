---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
inputDocuments:
  - _bmad-output/planning-artifacts/prds/prd-APP_BMAD-2026-05-14/prd.md
workflowType: 'architecture'
project_name: 'APP_BMAD'
user_name: 'tresordev'
date: '2026-05-14'
lastStep: 8
status: 'complete'
completedAt: '2026-05-14'
---

# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

## Project Context Analysis

### Requirements Overview

**Functional Requirements:**

Les FR du PRD structurent une application **mono-bibliothèque** centrée sur l’entité **Livre** :

- **Lecture / catalogue (FR-1, FR-2)** : liste de tous les livres avec affichage des cinq champs MVP (titre, auteur, genre, année, description). Implique une **vue liste** (ou équivalent) et une couche de **présentation** sans imposer encore le pattern UI précis.
- **Création (FR-3)** et **mise à jour (FR-4)** : formulaires ou flux équivalents avec persistance ; impact sur **couche modèle Django**, **validation**, **messages d’erreur** (FR-6).
- **Suppression (FR-5)** : suppression définitive **après confirmation** ; à préciser côté UX (dialogue vs page) mais contrainte fonctionnelle claire.
- **Recherche (FR-7 à FR-9)** : critères sur les cinq champs ; résultats vides **explicitement signalés**. La **sémantique** (sous-chaîne, casse, accents — cf. tests T1–T3) est un point de décision **architecture / implémentation**, pas entièrement figée par le PRD.

**Non-Functional Requirements:**

- **Persistance** : données en **MySQL** pour toutes les opérations CRUD (alignement brief / PRD).
- **Fiabilité** : pas d’échec silencieux sur les scénarios de test manuels visés ; retours utilisateur clairs en cas de données invalides (FR-6).
- **Recherche** : comportement vérifiable contre les cas produit **T1–T3** (sous-chaîne titre, extrait auteur / nom de famille, zéro résultat avec message).
- **Qualité secondaire** : code (modèles, migrations, recherche) **lisible** pour le porteur — favorise des choix simples et explicites.
- **Hors MVP explicite** : pas d’API publique documentée ni de SPA comme livrable MVP ; pas de mobile natif, multi-rôles avancé, intégrations tierces, etc. (réduit la surface d’intégration et de sécurité pour v1).

**Scale & Complexity:**

- **Primary domain** : application web **Django**, rendu **côté serveur**, avec persistance **MySQL** et un **domaine métier minimal** (principalement le modèle Livre et les vues associées).
- **Complexity level** : **faible à moyenne** — MVP pédagogique borné ; pas d’exigences temps réel, pas de multi-tenant ni conformité réglementaire détaillée dans le périmètre actuel.
- **Estimated architectural components** : couche **modèle + migrations** ; **vues / URLs** (liste, CRUD, recherche) ; **formulaires / validation** ; **couche persistance** (ORM → MySQL) ; éventuellement **couche requête recherche** (Q objects, recherche full-text ou équivalent selon décisions) ; **templates** ; configuration **settings / déploiement** à cadrer si environnement non strictement local.

### Technical Constraints & Dependencies

- Stack imposée par le périmètre produit : **Django + MySQL** pour le MVP.
- Interface **web classique** rendue serveur (pas de prescription SPA dans le livrable MVP).
- Questions ouvertes impactant l’architecture sans être résolues dans le seul PRD chargé : **authentification** (compte vs environnement de confiance), **hébergement** (local vs exposé), **règles d’unicité** des livres, détail du **mécanisme de confirmation** de suppression.

### Cross-Cutting Concerns Identified

- **Validation** : cohérence modèle / formulaires, champs obligatoires, règles sur l’**année** (entier plausible — hypothèses PRD).
- **Recherche** : définition unique de la sémantique pour satisfaire les tests d’acceptation et éviter les divergences entre agents ou itérations.
- **Suppression et intégrité** : confirmation utilisateur + comportement transactionnel standard Django/DB.
- **Évolution** : garde-fous pour ne pas introduire **auth multi-utilisateur**, **API publique** ou **SPA** sans changement de scope explicite.

## Starter Template Evaluation

### Primary Technology Domain

Application web **Django** avec rendu **côté serveur** (templates) et persistance **MySQL**, conformément au PRD MVP (CRUD + recherche sur le modèle Livre).

### Starter Options Considered

1. **Projet Django officiel (`django-admin startproject`)** — socle minimal documenté par le projet Django ; pas de surcouche imposée ; idéal pour un MVP pédagogique et pour que les agents d’implémentation suivent la structure canonique (`manage.py`, package de settings, `urls.py`, apps métier séparées).
2. **[Cookiecutter Django](https://github.com/cookiecutter/cookiecutter-django)** — génère une base « prod » très structurée (nombreux modules et options) ; utile si l’objectif devient déploiement complexe multi-services ; **surdimensionné** pour le périmètre actuel.
3. **Templates communautaires MySQL-only** — en général **moins maintenus** que l’écosystème officiel ; non retenu pour éviter la dette de gabarit.

### Selected Starter: Django officiel (`startproject` + `startapp`)

**Rationale for Selection:**

- Alignement direct avec le **PRD** (Django + MySQL + interface web classique).
- **Moins de décisions imposées** par un template tiers : le document d’architecture pourra tracer explicitement les choix (recherche, auth, validations).
- **LTS** : utilisation recommandée de **Django 5.2 LTS** (patch **5.2.14** vérifié sur [Download Django](https://www.djangoproject.com/download/) en mai 2026) pour stabilité et fenêtre de support ; possibilité d’opter pour **6.0.5** si la série est fixée explicitement.

**Initialization Command:**

```bash
py -m venv .venv
.\.venv\Scripts\activate
py -m pip install --upgrade pip
py -m pip install "Django==5.2.14" mysqlclient
django-admin startproject config .
py manage.py startapp library
```

*(Remplace `library` par le nom d’app validé en implémentation ; configure `DATABASES` dans `config/settings.py` pour MySQL après création de la base.)*

**Architectural Decisions Provided by Starter:**

**Language & Runtime:** Python 3.x compatible Django 5.2 (voir la [FAQ des versions Python](https://docs.djangoproject.com/en/stable/faq/install/#what-python-version-can-i-use-with-django) pour la série choisie).

**Styling Solution:** Aucune — à définir en UI (CSS minimal, framework CSS, etc.) ; hors cœur du starter officiel.

**Build Tooling:** `pip` + environnement virtuel ; pas de bundler front imposé (cohérent avec rendu serveur).

**Testing Framework:** Aucun par défaut — ajout possible de `pytest-django` ou tests Django natifs dans les stories suivantes.

**Code Organization:** Package projet (`config` dans l’exemple) + applications Django modulaires ; URLs racine + apps.

**Development Experience:** `manage.py runserver`, migrations `makemigrations` / `migrate`, shell Django.

**Note:** L’initialisation du dépôt avec ces commandes doit être la **première story d’implémentation** effective (création du projet, dépendances, connexion MySQL).

## Core Architectural Decisions

### Data Architecture

| Élément | Décision | Version / détail | Rationale |
|--------|-----------|------------------|-----------|
| SGBD cible | **MySQL** | **8.0.46** (sortie documentée le **2026-04-21** — [notes de version MySQL 8.0.46](https://dev.mysql.com/doc/relnotes/mysql/8.0/en/news-8-0-46.html)) | Alignement PRD + version explicitement choisie ; noter que la branche 8.0 arrive en fin de cycle : prévoir une montée vers **MySQL 8.4 LTS** hors MVP si déploiement long terme. |
| Modèle métier MVP | **Un seul modèle Django `Book`** (table dédiée) | Champs PRD : titre, auteur, genre, année, description | Pas d’exemplaires ni relations complexes au MVP ; simplifie migrations et recherche. |
| Validation | **Couches Django** : contraintes / `validators` sur le modèle, `Model.clean()` si besoin, **`ModelForm`** (ou `Form`) pour les messages utilisateur (FR-6) | — | Cohérent avec « validation Django partout » et avec les retours d’erreur exigés par le PRD. |
| Schéma & DDL | **Migrations Django uniquement** | `makemigrations` / `migrate` versionnés dans le dépôt | Source de vérité unique du schéma ; pas de scripts DDL parallèles non synchronisés. |
| Cache applicatif | **Aucun** au MVP | — | Périmètre pédagogique borné ; pas de besoin de performance exprimé nécessitant Redis/Memcached. |
| Encodage / collation | **`utf8mb4`** (charset et collation compatibles) | À fixer dans `DATABASES['OPTIONS']` / création de base | Accents et caractères complets dans les champs texte (recherche FR-7–8, descriptions). |

**Driver Python ↔ MySQL :** conserver **`mysqlclient`** comme option par défaut (déjà prévu à l’init) ; **`PyMySQL`** acceptable en secours si l’installation native est bloquante sous Windows.

**Implications pour l’implémentation :** `ENGINE=InnoDB`, clé primaire Django par défaut ; indexation pour la recherche (index simples ou full-text) à traiter dans les décisions d’implémentation / patterns (étape suivante du workflow).

### Authentication & Security

| Élément | Décision | Détail | Rationale |
|--------|-----------|--------|-----------|
| Authentification MVP | **Option B — Django auth minimale** | Compte(s) utilisateur Django ; vues métier (liste, CRUD, recherche) protégées par **`@login_required`** (FBV) ou **`LoginRequiredMixin`** (CBV) ; page de login / logout Django standard ou templates projet. | Prépare un passage futur vers hébergement exposé sans refonte majeure ; mieux qu’une app ouverte sans garde-fou si la machine n’est plus strictement « solo ». |
| Périmètre déploiement actuel | **MVP local** | `runserver` ou serveur WSGI local ; pas d’exposition Internet requise pour valider le périmètre PRD. | Décision explicite du porteur ; réduit la pression TLS / durcissement réseau immédiat tout en gardant l’auth applicative. |
| Sessions | **Session Django par défaut** | Cookie de session ; en local, configurer `SESSION_COOKIE_SECURE=False` (adapté sans HTTPS). | Cohérent avec l’auth Django classique ; à réviser si passage HTTPS. |
| CSRF | **Obligatoire sur les flux mutants** | `{% csrf_token %}` sur formulaires POST (création, édition, suppression confirmée). | Attendu Django ; protection standard contre CSRF sur mutations. |
| Secrets & configuration | **Hors dépôt** | `SECRET_KEY`, identifiants MySQL via **variables d’environnement** ou **`.env` ignoré par git** (`python-dotenv` ou équivalent). | Évite les fuites de secrets ; prêt pour un déploiement ultérieur. |
| TLS / en-têtes sécurisés | **Hors périmètre immédiat** (MVP local) | Documenter pour v2 : `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_HSTS_SECONDS`, etc., lorsque l’app sera servie en HTTPS. | Aligné sur « local pour l’instant » ; ne pas oublier la bascule si exposition publique. |
| Menaces hors MVP PRD | — | Pas d’API publique, pas de multi-tenant avancé : surface d’attaque réduite au périmètre web classique + base locale / réseau de confiance. | Rappel du PRD §5 pour éviter l’« scope creep » sécurité. |

### API & Communication Patterns

| Élément | Décision | Détail | Rationale |
|--------|-----------|--------|-----------|
| API publique | **Aucune** au MVP | Pas de REST/GraphQL documentée ; pas d’OpenAPI / versioning d’API. | Conforme au PRD (hors périmètre MVP). |
| Modèle d’interaction | **HTTP classique** | Navigateur ↔ vues Django (HTML) ; formulaires POST pour mutations ; redirections après succès. | Rendu serveur MVP ; pas de SPA livrable. |
| Documentation d’intégration | **N/A (pas d’API)** | Documenter plutôt le **README** : installation, variables d’environnement, migrations, compte admin. | Utile aux humains et aux agents sans créer une fausse « couche API ». |
| Gestion des erreurs | **Mécanismes Django** | `messages` pour retours utilisateur ; erreurs de validation sur formulaires (FR-6) ; pages **404/500** projet ou templates Django par défaut selon niveau de finition choisi. | Cohérent stack Django ; pas de format JSON d’erreur nécessaire sans API. |
| Rate limiting | **Non requis** au MVP local | — | Mono-utilisateur, pas d’exposition Internet dans le périmètre actuel. |
| Inter-services | **Aucun** | Monolithe Django + MySQL uniquement. | Pas de microservices ni files dans le MVP. |

### Frontend Architecture

| Élément | Décision | Détail | Rationale |
|--------|-----------|--------|-----------|
| Moteur de templates | **Django Template Language (DTL)** | Pas de Jinja2 sauf décision ultérieure explicite. | Standard Django ; aligné rendu serveur MVP. |
| Organisation des templates | **Par application** | Chemins du type `library/templates/library/...` ; possibilité d’un **`templates/`** global pour `base.html`, navigation, blocs communs. | Lisibilité et isolation par domaine métier. |
| Fichiers statiques | **`django.contrib.staticfiles`** | Répertoires `static/` par app ou dossier commun ; `collectstatic` documenté pour toute bascule hors `DEBUG`. | Mécanisme Django standard ; compatible Bootstrap servi via CDN pour le CSS principal. |
| CSS / UI | **Bootstrap 5 via CDN** | Lien vers la distribution officielle (feuille `bootstrap.min.css` + bundle JS Bootstrap **uniquement si** un composant l’exige, sinon privilégier HTML + classes) ; en production future, envisager **SRI** (`integrity=`) et hébergement local des assets. | Choix explicite du porteur : UI cohérente avec peu de CSS maison. |
| Suppression (FR-5) | **POST avec page de confirmation** | Vue dédiée affichant la fiche + formulaire POST (ou `DeleteView` avec confirmation) ; **interdire la suppression en GET**. | Satisfait la confirmation avant suppression ; bonnes pratiques HTTP. |
| JavaScript | **Vanilla uniquement si besoin** | Pas de framework front (pas de livrable SPA MVP). | Conforme au PRD ; limiter la dette JS. |
| État / routing front | **N/A (serveur)** | « Routing » = `urls.py` Django ; pas de state manager côté client. | Architecture monolithique classique. |

### Infrastructure & Deployment

| Élément | Décision | Détail | Rationale |
|--------|-----------|--------|-----------|
| Exécution MVP | **`python manage.py runserver`** | `DEBUG=True` acceptable en local avec garde-fous habituels (pas d’exposition). | Choix explicite du porteur ; simplicité maximale pour l’apprentissage. |
| Conteneurisation | **Pas de Docker** au MVP | Pas de `Dockerfile` / `compose` obligatoires ; réévaluation possible hors MVP. | Réduit la surface d’outillage ; cohérent avec MVP local. |
| CI/CD | **Aucune pipeline** au MVP | Pas de GitHub Actions / GitLab CI requis pour valider le périmètre PRD. | Hors besoin exprimé ; ajout ultérieur possible. |
| Configuration | **Variables d’environnement uniquement** (fichiers **hors dépôt**) | `.env` ignoré par git + chargement via `python-dotenv` ou équivalent ; pas de secrets dans `settings.py` versionné. | Aligné avec la section sécurité ; prêt pour un futur déploiement. |
| Observabilité | **Logs console** | `LOGGING` minimal ou défaut Django orienté stdout/stderr ; pas d’agrégation centralisée. | Suffisant pour MVP local mono-utilisateur. |
| Sauvegardes / BCP | **Hors code MVP** | Recommandation : dumps MySQL manuels si les données deviennent importantes. | Hors périmètre livrable code ; responsabilité environnement. |
| Hébergement distant | **Reporté** | Quand exposition publique : TLS, `ALLOWED_HOSTS`, durcissement `SECURE_*`, éventuellement serveur WSGI + reverse proxy. | Déjà noté en auth/sécurité ; rappel pour éviter l’oubli. |

### Decision Priority Analysis

**Décisions critiques (bloquent ou risquent de bloquer l’implémentation si ambiguës) :**

- Stack **Django 5.2 LTS** + **MySQL 8.0.46** + driver **`mysqlclient`** (repli **PyMySQL** documenté).
- Modèle unique **`Book`** + **migrations Django** comme seule source de vérité schéma.
- **Auth Django minimale** + vues métier protégées ; **MVP local** (`runserver`, logs console).
- **Pas d’API publique** ; communication **HTTP + templates + formulaires**.
- **Bootstrap 5 CDN** + **DTL** + **suppression POST** avec confirmation.

**Décisions importantes (facettent fortement l’architecture) :**

- **`utf8mb4`** et collation cohérente pour la recherche texte / accents.
- **Validation** répartie modèle + formulaires pour FR-6.
- **Staticfiles** et organisation **templates par app**.

**Décisions reportées (post-MVP ou hors périmètre actuel) :**

- **TLS / en-têtes sécurisés**, durcissement cookies, **CI/CD**, **Docker**, **observabilité avancée**.
- **MySQL 8.4 LTS** (ou au-delà) si cycle de vie > fin de branche 8.0.
- Sémantique fine de **recherche** (accents, casse, index full-text) — à figer dans les **patterns d’implémentation** (étape 5) pour éviter les divergences entre agents.

### Decision Impact Analysis

**Séquence d’implémentation suggérée :**

1. Initialiser le projet (venv, Django, app métier, `settings` + `.env`, connexion **MySQL 8.0.46** / `utf8mb4`).
2. Définir le modèle **`Book`**, contraintes et validators ; **migrations** initiales.
3. Configurer **auth** (utilisateur, URLs login/logout, gabarits minimaux) et protéger les vues métier.
4. Implémenter **liste** et **CRUD** (formulaires, templates Bootstrap, messages, erreurs FR-6).
5. Implémenter **recherche** avec sémantique alignée sur les tests T1–T3 du PRD.
6. Finaliser **suppression** : page de confirmation + **POST** uniquement.
7. **README** : variables d’environnement, commandes migrate, création superuser, lancement `runserver`.

**Dépendances transverses :**

- L’**auth** conditionne toutes les vues métier (garde-fou commun).
- La **recherche** dépend du schéma `Book` et des index / requêtes choisis.
- Les **formulaires** et la **validation** partagent les mêmes règles que le modèle (éviter la duplication contradictoire).
- **Bootstrap CDN** impose une cohérence de layout dans les templates de base (`base.html`).

## Implementation Patterns & Consistency Rules

### Pattern Categories Defined

**Critical Conflict Points Identified :**  
Zones où des agents pourraient diverger sans règles explicites : **nommage Python / base**, **organisation des fichiers**, **URLs et noms de vues**, **choix FBV vs CBV**, **sémantique de recherche**, **langue des messages UI**, **erreurs et messages Django**, **emplacement des tests**, **static / templates**.

### Naming Patterns

**Database Naming Conventions :**

- Suivre les **conventions Django / ORM** : modèle **`Book`** → table générée du type **`library_book`** (snake_case, préfixe d’application). Ne pas renommer les tables à la main hors migrations.
- Champs modèle en **`snake_case`** côté Python (ex. `title`, `author`, `genre`, `publication_year`, `description`) avec **`verbose_name`** et libellés de formulaire **en français** pour l’affichage utilisateur (vocabulaire PRD).
- Clé primaire : **`id`** (BigAutoField par défaut) sauf contrainte documentée ailleurs.

**API Naming Conventions :**

- **N/A** — pas d’API REST/GraphQL au MVP. Les routes exposées sont des **chemins URL Django** uniquement.

**Code Naming Conventions :**

- **PEP 8** : modules et fonctions en **`snake_case`** ; classes en **`PascalCase`** (`Book`, `BookForm`).
- **Vues : exclusivement des Function-Based Views (FBV)** pour **toute** l’application MVP — **interdiction des Class-Based Views (CBV)** sauf changement de scope documenté dans ce fichier. Exemples de noms : `book_list`, `book_create`, `book_update`, `book_delete`, `book_search`, `book_confirm_delete`.
- Formulaires : `BookForm`, `BookSearchForm`, etc.
- URLs : `name` en **`snake_case`** (`book_list`, `book_create`, …).
- Templates : `book_list.html`, `book_form.html`, `book_confirm_delete.html`, `book_search.html`, etc., sous `library/templates/library/`.

### Structure Patterns

**Project Organization :**

- Package projet (ex. `config/`) : `settings.py`, `urls.py`, `wsgi.py`, `asgi.py`.
- App métier (ex. `library/`) : `models.py`, `forms.py`, `views.py` (FBV uniquement), `urls.py`, `admin.py`, dossiers `templates/library/`, `static/library/` si besoin.
- Dossier **`templates/`** à la racine du repo **optionnel** pour `base.html` et navigation commune.
- Tests : dossier **`library/tests/`** avec fichiers séparés (`test_models.py`, `test_views.py`, …) — **ne pas** disperser les tests hors de cet arbre sans mise à jour de ce document.

**File Structure Patterns :**

- **`README.md`** à la racine (installation, `.env`, migrations, superuser, `runserver`, collation MySQL pour la recherche).
- **`.env.example`** versionné (sans secrets) ; **`.env`** ignoré par git.

### Format Patterns

**API Response Formats :**

- **N/A**. Réponses **HTML** ; erreurs de validation dans les gabarits via `{{ form.errors }}` et **`django.contrib.messages`**.

**Data Exchange Formats :**

- Recherche : paramètre GET unique **`q`** sur l’URL de recherche (`?q=...`).
- Sémantique par défaut : **`__icontains`** sur les champs du modèle avec combinaisons **`Q`** (OU entre champs) pour correspondre au comportement attendu des tests T1–T3 du PRD, sauf décision contraire **écrite ici**.
- **Collation** : documenter dans le README la collation réelle (ex. **`utf8mb4_unicode_ci`**) pour que tous les agents partagent la même hypothèse sur **casse / accents**.

### Communication Patterns

**Event System Patterns :**

- **N/A** — pas de bus d’événements applicatif ni de WebSockets au MVP.

**State Management Patterns :**

- **N/A côté client** ; état porté par **session** (auth), **messages**, et **redirects** après POST réussi.

### Process Patterns

**Error Handling Patterns :**

- Validation : **`form.add_error`** et / ou `Model.clean()` avec messages **utilisateur en français**.
- Succès : `messages.success` (ou `info`) + **redirect** cohérent (ex. liste après création / suppression — **choisir un parcours et le réutiliser**).
- Pages **404 / 500** : soit défaut Django en MVP, soit templates projet **centralisés** ; éviter les doublons de handlers ad hoc.

**Loading State Patterns :**

- **N/A** au MVP (pas d’AJAX long obligatoire).

### Enforcement Guidelines

**All AI Agents MUST :**

- Implémenter **uniquement des FBV** ; **aucune** `View`, `ListView`, `CreateView`, etc.
- Respecter le **modèle `Book`** et le périmètre champs PRD sans renommage implicite.
- Utiliser **POST + `{% csrf_token %}`** pour toute mutation, y compris **suppression confirmée**.
- Déclarer `app_name = "library"` dans `library/urls.py` et utiliser **`{% url 'library:…' %}`** dans les templates.
- Ne pas introduire **SPA**, **DRF**, **API publique**, ni dépendances front lourdes hors **Bootstrap CDN** défini dans `base.html`.

**Pattern Enforcement :**

- Revues ciblées : recherche `ListView|CreateView|UpdateView|DeleteView` dans le code ; cohérence des `name=` d’URL et des templates.
- Toute dérogation doit être **consignée** dans ce document ou dans une story référencée.

### Pattern Examples

**Good Examples :**

- `path("books/", views.book_list, name="book_list")` + `library/templates/library/book_list.html`.
- Suppression : vue `GET` affiche la confirmation ; vue `POST` exécute `book.delete()` puis `redirect("library:book_list")`.

**Anti-Patterns :**

- `BookListView` ou autre CBV.
- Suppression déclenchée par **GET**.
- SQL brut hors migrations / ORM sans justification documentée.
- Messages utilisateur **mélangés** FR/EN sans convention ; convention MVP : **français** pour l’UI.

## Project Structure & Boundaries

### Complete Project Directory Structure

```
APP_BMAD/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── .env                        # non versionné — secrets locaux
├── manage.py
├── config/
│   ├── __init__.py
│   ├── settings.py             # ou package settings/ si scindé plus tard
│   ├── urls.py                 # include library.urls
│   ├── wsgi.py
│   └── asgi.py
├── templates/
│   └── base.html               # squelette HTML : Bootstrap 5 CDN, nav, messages
├── library/
│   ├── __init__.py
│   ├── apps.py
│   ├── admin.py                # enregistrement optionnel Book pour debug admin
│   ├── models.py               # modèle Book + validators
│   ├── forms.py                # BookForm, BookSearchForm, etc.
│   ├── views.py                # FBV uniquement (liste, CRUD, recherche, confirmation suppression)
│   ├── urls.py                 # app_name = "library"
│   ├── migrations/
│   │   └── __init__.py
│   ├── templates/
│   │   └── library/
│   │       ├── book_list.html
│   │       ├── book_form.html
│   │       ├── book_confirm_delete.html
│   │       └── book_search.html
│   ├── static/
│   │   └── library/            # réservé si assets propres (souvent vide au MVP CDN)
│   └── tests/
│       ├── __init__.py
│       ├── test_models.py
│       └── test_views.py
└── _bmad-output/               # hors runtime app — artefacts BMad (existant repo)
```

### Architectural Boundaries

**API Boundaries :** aucune surface HTTP JSON publique ; seules les **vues Django** et le **routeur `urls.py`** exposent des pages HTML.

**Component Boundaries :** pas de composants SPA ; **templates DTL** + **FBV** ; réutilisation via **`{% include %}`** ou **`{% extends %}`** uniquement.

**Service Boundaries :** pas de microservices ; logique métier dans **vues** et **modèle** ; si extraction (ex. `library/services/search.py`), **documenter le chemin** dans ce fichier pour éviter la dispersion.

**Data Boundaries :** **MySQL** via **Django ORM** uniquement ; schéma **`library_book`** piloté par **migrations** ; pas d’accès DB parallèle non migré.

### Requirements to Structure Mapping

| Zone PRD | FR / UJ | Fichiers / modules principaux |
|-----------|---------|-------------------------------|
| Catalogue | FR-1, FR-2, UJ-1 | `library/views.py` (`book_list`), `library/templates/library/book_list.html` |
| Création | FR-3, UJ-2 | `book_create` + `book_form.html` + `BookForm` |
| Mise à jour | FR-4, UJ-3 | `book_update` + `book_form.html` |
| Suppression | FR-5, UJ-4 | confirmation + `POST` (FBV) + `book_confirm_delete.html` |
| Validation | FR-6 | `forms.py` + `models.py` |
| Recherche | FR-7–9, UJ-5 | `book_search` + `BookSearchForm` + `book_search.html` ; paramètre GET `q` |

**Cross-cutting :**

- **Auth** : URLs / templates `django.contrib.auth` sous préfixe dans `config/urls.py` ; **`@login_required`** sur toutes les FBV métier dans `library/views.py`.
- **Messages / CSRF** : `base.html` + formulaires dans les templates `library/`.

### Integration Points

**Internal Communication :** navigateur → **URLconf** → **FBV** → **forms / models** → **MySQL** ; réponses **HTML** + **redirect** + **`messages`**.

**External Integrations :** **Bootstrap CDN** comme dépendance front externe ; pas d’autres SaaS imposés au MVP.

**Data Flow :** POST → validation → `save()` / `delete()` → redirect ; recherche GET `q` → queryset → template.

### File Organization Patterns

**Configuration :** secrets dans **`.env`** ; `settings.py` lit l’environnement ; **`.env.example`** liste les clés sans valeurs.

**Source :** métier livre sous **`library/`** ; URLs racine dans **`config/urls.py`**.

**Tests :** **`library/tests/`** (modèle, vues, recherche).

**Assets :** CSS principal via **CDN** dans `base.html` ; `static/library/` pour compléments locaux éventuels.

### Development Workflow Integration

**Development Server :** `python manage.py runserver` depuis la racine `APP_BMAD/`.

**Build Process :** pas de bundler ; `pip install -r requirements.txt` ; `migrate` avant premier run.

**Deployment Structure :** hors MVP ; structure Django standard compatible futur WSGI + `collectstatic` si besoin.

## Architecture Validation Results

### Coherence Validation ✅

**Decision Compatibility :** La stack **Django 5.2 LTS** + **MySQL 8.0.46** + **`mysqlclient`** (repli PyMySQL documenté) est cohérente. **Auth Django** + sessions + CSRF s’alignent avec les formulaires POST et la suppression confirmée. **Pas d’API** évite les tensions avec le rendu serveur pur. **Bootstrap CDN** + **DTL** + **FBV** forment une pile homogène.

**Pattern Consistency :** Les conventions de nommage, l’interdiction des CBV, les URL nommées `library:…`, le paramètre `q` et `__icontains` + `Q` sont **alignées** avec les décisions « données » et « recherche ».

**Structure Alignment :** L’arborescence `config/` + `library/` + `templates/base.html` **porte** auth, CRUD, recherche et tests sans chevauchement ambigu.

### Requirements Coverage Validation ✅

**Epic/Feature Coverage :** pas d’epics chargés comme entrées ; couverture assurée via **FR / UJ** du PRD référencé.

**Functional Requirements Coverage :** FR-1 à FR-9 adressés architecturalement (liste, détail champs, CRUD, validation, recherche multi-champs, message zéro résultat, confirmation suppression).

**Non-Functional Requirements Coverage :** persistance MySQL, fiabilité des mutations (pas de DELETE GET), lisibilité du code (patterns simples), périmètre hors API/SPA respecté. Performance « grand public » **non** ciblée au MVP (local, pas de cache) — **acceptable** pour le périmètre pédagogique.

### Implementation Readiness Validation ✅

**Decision Completeness :** versions **Django** et **MySQL** ancrées sur sources officielles lors des étapes précédentes ; choix d’infra local documenté.

**Structure Completeness :** arbre de projet **concret** avec fichiers clés et dossier tests.

**Pattern Completeness :** points de conflit agents traités (FBV, URLs, templates, recherche, langue UI, anti-patterns DELETE GET).

### Gap Analysis Results

- **Important :** politique d’**unicité** des livres (doublons titre/auteur/année) — **à trancher côté produit** puis refléter en contrainte DB ou validation.
- **Nice-to-have :** **pytest-django** ou couverture CI si le scope s’élargit ; index / full-text MySQL si la recherche devient critique en volume.

### Validation Issues Addressed

Aucun **blocage critique** ouvert à la clôture de cette validation ; les écarts ci-dessus sont **poursuivables** pendant l’implémentation sans invalider l’architecture.

### Architecture Completeness Checklist

**Requirements Analysis**

- [x] Project context thoroughly analyzed
- [x] Scale and complexity assessed
- [x] Technical constraints identified
- [x] Cross-cutting concerns mapped

**Architectural Decisions**

- [x] Critical decisions documented with versions
- [x] Technology stack fully specified
- [x] Integration patterns defined
- [x] Performance considerations addressed

**Implementation Patterns**

- [x] Naming conventions established
- [x] Structure patterns defined
- [x] Communication patterns specified
- [x] Process patterns documented

**Project Structure**

- [x] Complete directory structure defined
- [x] Component boundaries established
- [x] Integration points mapped
- [x] Requirements to structure mapping complete

### Architecture Readiness Assessment

**Overall Status:** READY FOR IMPLEMENTATION

**Confidence Level:** high

**Key Strengths:** périmètre MVP **étroit** ; stack **standard Django** ; règles **FBV** et **POST** claires ; mapping **FR → fichiers** explicite.

**Areas for Future Enhancement:** TLS et en-têtes sécurisés ; CI ; Docker ; évolution MySQL **8.4 LTS** ; API seulement si le scope change.

### Implementation Handoff

**AI Agent Guidelines :**

- Appliquer **strictement** ce document et le PRD chargé.
- Respecter **FBV**, **POST** pour mutations, **`library:`** dans les URLs de templates.
- Ne pas introduire **DRF/SPA/API publique** sans changement de scope.

**First Implementation Priority :** commandes d’init documentées dans **Starter Template Evaluation** (`venv`, `pip install Django==5.2.14`, `mysqlclient`, `startproject`, `startapp library`), puis modèle **`Book`** et première migration.
