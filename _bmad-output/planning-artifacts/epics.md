---
stepsCompleted: [1, 2, 3, 4]
inputDocuments:
  - _bmad-output/planning-artifacts/prds/prd-APP_BMAD-2026-05-14/prd.md
  - _bmad-output/planning-artifacts/architecture.md
---

# APP_BMAD - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for APP_BMAD, decomposing the requirements from the PRD, UX Design if it exists, and Architecture requirements into implementable stories.

## Requirements Inventory

### Functional Requirements

FR1: L'utilisateur peut afficher l'ensemble des Livres enregistrés (UJ-1).

FR2: L'affichage inclut au minimum titre, auteur, genre, année de publication et description pour chaque Livre.

FR3: L'utilisateur peut créer un Livre avec titre, auteur, genre, année de publication et description (UJ-2).

FR4: L'utilisateur peut modifier tout champ d'un Livre existant (UJ-3).

FR5: L'utilisateur peut supprimer un Livre (UJ-4) avec une confirmation avant suppression définitive.

FR6: Le système rejette la création ou la mise à jour si des champs obligatoires MVP sont manquants ou manifestement invalides, avec retour utilisateur clair (message d'erreur).

FR7: L'utilisateur peut rechercher des Livres par correspondance sur titre et auteur (minimum brief).

FR8: La recherche MVP étend la correspondance à genre, année de publication et description (PRD-003).

FR9: Le résultat de recherche indique clairement l'absence de résultat lorsqu'aucun Livre ne correspond.

### NonFunctional Requirements

NFR1: Persistance — toutes les opérations CRUD sur les Livres persistent en base MySQL (alignement brief / PRD).

NFR2: Fiabilité — pas d'échec silencieux sur les scénarios de test manuels cibles ; retours utilisateur clairs en cas de données invalides (aligné FR6).

NFR3: Recherche vérifiable — comportement aligné sur les cas produit T1 (sous-chaîne du titre), T2 (extrait auteur / nom de famille dans le champ auteur), T3 (zéro résultat avec message adapté, FR9).

NFR4: Lisibilité du code — modèles, migrations et logique de recherche compréhensibles par le porteur (critère qualitatif brief).

NFR5: Périmètre technique MVP — pas d'API publique documentée ni de SPA comme livrable MVP ; pas d'application mobile native, multi-rôles avancé ni intégrations tierces (PRD §5).

NFR6: Délais — livrer le MVP (CRUD + recherche, données MySQL) dans un cycle de quelques semaines (objectif brief, non date calendaire imposée dans le PRD).

### Additional Requirements

- **Epic 1 / première story** : initialiser le dépôt selon le starter retenu — `venv`, `pip install Django==5.2.14` et `mysqlclient`, `django-admin startproject config .`, `manage.py startapp library`, configuration `DATABASES` MySQL (`utf8mb4`), puis modèle et migrations (architecture — Starter Template).

- Stack cible : **Django 5.2 LTS** (patch 5.2.14 documenté), **MySQL 8.0.46**, driver **`mysqlclient`** (repli **PyMySQL** si installation native bloquante sous Windows).

- Modèle métier : un seul modèle Django **`Book`** (table type `library_book`) avec champs alignés PRD ; migrations Django comme unique source de vérité schéma.

- **Authentification** : Option B — auth Django minimale ; vues métier (liste, CRUD, recherche) protégées par `@login_required` (FBV) ; pages login/logout ; MVP local (`runserver`), sessions Django par défaut, CSRF sur POST.

- **Vues** : exclusivement des **Function-Based Views (FBV)** pour tout le MVP — pas de CBV sauf changement de scope documenté.

- **Suppression** : page de confirmation + **POST uniquement** (interdiction suppression en GET).

- **Frontend** : **Django Template Language (DTL)** ; **Bootstrap 5 via CDN** dans `base.html` ; organisation `library/templates/library/...` ; URLs avec `app_name = "library"` et `{% url 'library:…' %}`.

- **Recherche** : paramètre GET **`q`** ; sémantique par défaut **`__icontains`** sur champs avec combinaisons **`Q`** (OU entre champs) pour T1–T3 ; documenter collation (ex. `utf8mb4_unicode_ci`) dans le README.

- **Secrets** : `SECRET_KEY`, identifiants MySQL via variables d'environnement ou `.env` gitignored ; fournir `.env.example` versionné.

- **Messages utilisateur** : en **français** ; `django.contrib.messages` pour succès ; validation via formulaires / `Model.clean()` avec messages clairs.

- **Tests** : arborescence `library/tests/` (`test_models.py`, `test_views.py`, …).

- **README** : installation, variables d'environnement, migrations, création superuser, lancement `runserver`, collation MySQL pour la recherche.

- **Observabilité MVP** : logs console, pas d'agrégation centralisée ; pas de Docker / CI obligatoires au MVP.

- **Ouvert à trancher en implémentation** : politique d'unicité des livres (doublons titre/auteur/année) — décision produit puis contrainte DB ou validation.

### UX Design Requirements

_Aucun document UX (`*ux*.md` ou index shardé) n'est présent dans `planning-artifacts` pour cette extraction. Les exigences d'interaction fines (confirmation suppression, présentation liste) sont couvertes côté PRD (FR5) et architecture (page de confirmation POST, Bootstrap). Ajouter une spec UX ultérieurement permettra de lister des UX-DR numérotés ici._

### FR Coverage Map

FR1: Epic 1 — Afficher la liste de tous les livres (catalogue).

FR2: Epic 1 — Afficher les cinq champs MVP pour chaque livre en liste.

FR3: Epic 2 — Créer une fiche livre avec les champs obligatoires.

FR4: Epic 2 — Modifier une fiche livre existante.

FR5: Epic 2 — Supprimer un livre après confirmation utilisateur.

FR6: Epic 2 — Rejeter création / mise à jour invalides avec messages clairs.

FR7: Epic 3 — Recherche par titre et auteur.

FR8: Epic 3 — Recherche étendue (genre, année, description).

FR9: Epic 3 — Message explicite lorsqu'aucun livre ne correspond.

## Epic List

### Epic 1: Se connecter et consulter son catalogue

L'utilisateur dispose d'une application web sécurisée reliée à MySQL ; après connexion, il voit la liste de ses livres (vide ou peuplée) avec les cinq champs attendus.

**FRs couverts:** FR1, FR2

### Epic 2: Gérer les fiches livre (créer, modifier, supprimer)

L'utilisateur enrichit et maintient sa bibliothèque : ajout, correction et suppression définitive avec validation et confirmation conformes au PRD.

**FRs couverts:** FR3, FR4, FR5, FR6

### Epic 3: Retrouver des livres par recherche

L'utilisateur trouve des livres via une requête sur les champs prévus ; il comprend immédiatement lorsqu'il n'y a aucun résultat.

**FRs couverts:** FR7, FR8, FR9

## Epic 1: Se connecter et consulter son catalogue

L'utilisateur dispose d'une application web sécurisée reliée à MySQL ; après connexion, il voit la liste de ses livres (vide ou peuplée) avec les cinq champs attendus.

### Story 1.1: Initialiser le projet Django et la connexion MySQL

As a développeur / apprenant,
I want un socle projet Django configuré pour MySQL avec secrets hors dépôt,
So that je peux exécuter les migrations et lancer l'application en local de façon reproductible.

**Acceptance Criteria:**

**Given** un dépôt sans projet Django ou une base MySQL vide prête à recevoir l'app
**When** je suis le README (venv, `pip install -r requirements.txt` avec Django 5.2.14 et mysqlclient ou repli documenté), je crée `.env` à partir de `.env.example` et je configure `DATABASES` (charset utf8mb4)
**Then** `python manage.py check` s'exécute sans erreur et la connexion DB est fonctionnelle après `migrate` sur le schéma minimal existant
**And** `.env` est ignoré par git, `.env.example` liste les clés sans secrets, `requirements.txt` et `.gitignore` sont cohérents avec l'architecture

### Story 1.2: Créer le modèle Book et les migrations initiales

As a utilisateur authentifié (futur),
I want que mes livres soient représentés par un modèle persistant aligné sur le PRD,
So that les données titre, auteur, genre, année et description existent en base avant toute interface métier.

**Acceptance Criteria:**

**Given** le projet et l'app `library` créés (structure conforme architecture)
**When** j'implémente le modèle `Book` avec champs `title`, `author`, `genre`, `publication_year`, `description` (snake_case Python, verbose_name français) et validators raisonnables pour l'année
**Then** `makemigrations` / `migrate` créent la table attendue (`library_book`) sans erreur
**And** aucune CBV n'est introduite ; le code reste lisible (NFR4)

### Story 1.3: Activer l'authentification Django et le squelette UI (Bootstrap)

As a utilisateur,
I want me connecter et me déconnecter avec une interface minimale cohérente,
So that seules les personnes authentifiées accèdent plus tard au catalogue.

**Acceptance Criteria:**

**Given** `django.contrib.auth` configuré (settings, URLs racine)
**When** j'ouvre la page de login, je saisis des identifiants valides (superuser ou utilisateur créé)
**Then** je suis redirigé vers une page d'accueil ou le catalogue selon le flux défini, et la déconnexion fonctionne
**And** `base.html` inclut Bootstrap 5 via CDN, navigation minimale, affichage des messages Django ; toutes les vues métier ultérieures utiliseront `@login_required` (FBV uniquement)

### Story 1.4: Afficher le catalogue des livres (liste)

As a utilisateur connecté,
I want voir tous mes livres avec leurs cinq champs,
So that je peux consulter ma bibliothèque même si elle est encore vide.

**Acceptance Criteria:**

**Given** au moins zéro livre en base
**When** j'accède à l'URL de la liste des livres (`book_list`, FBV, template sous `library/templates/library/`)
**Then** chaque ligne affiche titre, auteur, genre, année de publication et description (FR1, FR2)
**And** la vue est protégée par `@login_required` ; les URLs utilisent `app_name = "library"` et les templates `{% url 'library:…' %}` ; aucune suppression ni édition depuis cette story

## Epic 2: Gérer les fiches livre (créer, modifier, supprimer)

L'utilisateur enrichit et maintient sa bibliothèque : ajout, correction et suppression définitive avec validation et confirmation conformes au PRD.

### Story 2.1: Ajouter un nouveau livre

As a utilisateur connecté,
I want créer une fiche livre via un formulaire,
So that ma collection grandit avec des données valides.

**Acceptance Criteria:**

**Given** je suis sur le formulaire de création
**When** je soumets tous les champs obligatoires valides
**Then** le livre est enregistré en MySQL, un message de succès s'affiche en français et je suis redirigé de façon cohérente (ex. liste)
**And** si un champ obligatoire manque ou est invalide (FR6), la création est refusée et les erreurs sont visibles sur le formulaire ; POST inclut `{% csrf_token %}` ; FBV uniquement

### Story 2.2: Modifier un livre existant

As a utilisateur connecté,
I want mettre à jour les champs d'un livre,
So that je peux corriger des erreurs ou enrichir une fiche.

**Acceptance Criteria:**

**Given** un livre existant
**When** j'ouvre le formulaire d'édition, je modifie un ou plusieurs champs et je valide
**Then** les changements sont persistés et un message de succès confirme l'opération en français
**And** les mêmes règles de validation que la création s'appliquent (FR4, FR6) ; pas de CBV ; CSRF sur POST

### Story 2.3: Supprimer un livre avec confirmation

As a utilisateur connecté,
I want confirmer avant de supprimer définitivement un livre,
So that je n'efface pas une fiche par accident.

**Acceptance Criteria:**

**Given** un livre existant
**When** je demande la suppression, une page de confirmation affiche les informations clés du livre
**Then** la suppression effective n'a lieu que sur POST dédié (interdiction DELETE/effacement via GET seul) ; après succès, redirection avec message en français
**And** le livre n'existe plus en base ; le flux respecte FR5 et les patterns architecture (page confirmation + POST)

## Epic 3: Retrouver des livres par recherche

L'utilisateur trouve des livres via une requête sur les champs prévus ; il comprend immédiatement lorsqu'il n'y a aucun résultat.

### Story 3.1: Rechercher des livres et gérer l'absence de résultats

As a utilisateur connecté,
I want saisir une requête et voir les livres correspondants ou un message clair si aucun ne correspond,
So that je retrouve rapidement un ouvrage (T1–T3 PRD).

**Acceptance Criteria:**

**Given** des livres en base (y compris jeux de test pour T1–T3)
**When** je soumets une recherche avec le paramètre GET `q` sur la vue recherche FBV (`BookSearchForm` ou équivalent)
**Then** les résultats utilisent `__icontains` et `Q` sur les cinq champs avec OU entre champs (architecture), couvrant au minimum titre et auteur (FR7) et l'extension genre, année, description (FR8)
**And** si aucun livre ne correspond, l'interface indique explicitement l'absence de résultat (FR9, T3) ; les cas T1 (sous-chaîne titre) et T2 (portion auteur / nom de famille) sont vérifiables manuellement
**And** le README documente la sémantique de recherche et la collation MySQL retenue ; la vue est protégée par `@login_required` ; FBV uniquement ; NFR3 satisfait dans la limite des tests manuels produit

---

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue
