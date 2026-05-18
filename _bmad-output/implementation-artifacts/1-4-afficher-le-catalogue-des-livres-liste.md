# Story 1.4 : Afficher le catalogue des livres (liste)

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

En tant qu'**utilisateur connecté**,
je veux **voir tous mes livres avec leurs cinq champs**,
afin que **je peux consulter ma bibliothèque même si elle est encore vide**.

## Acceptance Criteria

1. **Given** au moins zéro livre en base  
   **When** j'accède à l'URL de la liste des livres (FBV nommée `book_list`)  
   **Then** chaque ligne affiche **titre, auteur, genre, année de publication et description** (FR1, FR2)

2. **And** la vue est protégée par `@login_required` ; les utilisateurs non authentifiés sont redirigés vers la page de connexion  
   **And** les URLs utilisent `app_name = "library"` et les templates utilisent `{% url 'library:…' %}` ; aucune suppression ni édition depuis cette story

3. **And** les données affichées sont exactes et proviennent directement de la table MySQL `library_book` ; la liste fonctionnne sans erreur après `python manage.py check` et les tests passent

## Tasks / Subtasks

- [ ] **Créer la vue FBV `book_list`** (AC: #1, #3)
  - [ ] Créer fonction `book_list(request)` dans `library/views.py` (ou `library/views_books.py` si séparation voulue)
  - [ ] Récupérer tous les livres de la base avec `Book.objects.all()` ou équivalent
  - [ ] Décorer la fonction avec `@login_required` pour protéger l'accès
  - [ ] Passer les livres au contexte template avec clé claire (ex. `"books"` ou `"book_list"`)
  - [ ] Retourner un rendu template avec `render(request, 'library/book_list.html', context)`

- [ ] **Configurer les URLs de la vue** (AC: #2)
  - [ ] Ouvrir ou créer `library/urls.py` s'il n'existe pas
  - [ ] Ajouter `app_name = "library"` au fichier
  - [ ] Créer une route pour `book_list` avec pattern simple (ex. `path('books/', book_list, name='book_list')` ou `path('', book_list, name='book_list')`)
  - [ ] Inclure `library.urls` dans `config/urls.py` avec `include("library.urls")`
  - [ ] Tester que l'URL est accessible après configuration (ex. `http://localhost:8000/books/` ou `http://localhost:8000/library/books/`)

- [ ] **Créer le template `library/book_list.html`** (AC: #1, #2)
  - [ ] Créer le chemin `library/templates/library/book_list.html` (respecter structure Django)
  - [ ] Hériter de `base.html` avec `{% extends "library/base.html" %}` ou `{% extends "base.html" %}` (selon l'organisation de 1.3)
  - [ ] Ajouter bloc `{% block content %}` pour le contenu principal
  - [ ] Afficher un titre ou en-tête pour la liste (ex. "Catalogue de mes livres")
  - [ ] Boucler sur `books` ou `book_list` (contexte clé à vérifier avec la vue) : `{% for book in books %}`
  - [ ] Afficher pour chaque livre :
    - `book.title` (titre)
    - `book.author` (auteur)
    - `book.genre` (genre)
    - `book.publication_year` (année)
    - `book.description` (description)
  - [ ] Utiliser Bootstrap 5 (hérité de `base.html`) pour la mise en page (table Bootstrap `table-striped` ou cartes — au choix UX)
  - [ ] Gérer le cas liste vide : afficher message explicite si `books` est vide (ex. "Aucun livre enregistré pour le moment.")

- [ ] **Écrire des tests unitaires** (AC: #3)
  - [ ] Créer ou mettre à jour `library/tests/test_views.py` (ou `library/tests/test_book_list.py`)
  - [ ] Test : accès à la vue sans authentification → redirection vers login
  - [ ] Test : accès à la vue authentifié → réponse 200 et template `book_list.html` rendu
  - [ ] Test : contexte contient clé `books` / `book_list` et liste correcte
  - [ ] Test : aucun livre en base → template affiche liste vide (message visible)
  - [ ] Test : plusieurs livres en base → template affiche tous les livres avec champs corrects

- [ ] **Valider et exécuter tous les tests** (AC: #3)
  - [ ] Exécuter `python manage.py test library` pour lancer les tests
  - [ ] Vérifier que tous les tests passent sans erreur (green)
  - [ ] Exécuter `python manage.py check` pour vérifier la configuration Django
  - [ ] Tester manuellement : créer un superuser, se connecter, naviguer vers l'URL et vérifier l'affichage
  - [ ] Cas limite : ajouter un livre avec description très longue → vérifier qu'il s'affiche sans casser la mise en page

## Dev Notes

### Contexte epic / dépendances

Cette story 1.4 s'appuie sur :
- **Story 1.1** (initialisation Django, MySQL, migrations) — la base est configurée
- **Story 1.2** (modèle Book créé) — le modèle `Book` avec champs `title`, `author`, `genre`, `publication_year`, `description` existe en base
- **Story 1.3** (authentification, base template) — `base.html` avec Bootstrap 5 et `@login_required` disponible
- **Epic 1 objectif** : l'utilisateur voit sa liste de livres après connexion (FR1, FR2 couverts)

### Architecture requirements

Selon `architecture.md`:
- **Stack imposée** : Django 5.2.14 + MySQL 8.0.x avec charset `utf8mb4`
- **Pattern FBV** : uniquement des Function-Based Views pour ce MVP (pas de CBV)
- **Template Django** : DTL (Django Template Language) avec Bootstrap 5 via CDN
- **Organisation** : `library/templates/library/` pour les templates ; `library/views.py` pour la logique ; URLs nommées avec `app_name = "library"`
- **Requête base** : `Book.objects.all()` suffisant (pas de full-text search ici — story 3.1 traitera la recherche)
- **Sécurité** : `@login_required` décorateur obligatoire (cf. story 1.3, authentification activée)

### Patterns établis (from 1.1–1.3)

- **File structure** : `library/views.py`, `library/urls.py`, `library/models.py`, `library/templates/library/`, `library/tests/`
- **Base template** : `library/templates/library/base.html` ou `templates/base.html` (à clarifier selon implémentation 1.3) — hérite de Bootstrap 5
- **Messages utilisateur** : en français ; utiliser `django.contrib.messages` pour succès/erreurs (setup en 1.3)
- **URL patterns** : `app_name = "library"` ; templates utilisent `{% url 'library:…' %}`
- **Validation / champs obligatoires** : `verbose_name` français ; validators appliqués au modèle (déjà en 1.2)
- **Tests** : arborescence `library/tests/` avec fichiers séparés (`test_models.py`, `test_views.py`, etc.)

### Test data & collation

Pour les tests manuels, créer quelques livres d'exemple :
- Titre long avec accents (ex. "Les Misérables" ou "Côté Cour, Côté Jardin")
- Description multi-ligne
- Année en plage historique (ex. 1800–2025)

Collation MySQL : `utf8mb4_unicode_ci` (configurée en 1.1) — garantit que la recherche (story 3.1) traitera correctement les accents.

### Previous Story Intelligence

**From Story 1.3** (Auth + Base Template):
- `base.html` inclut déjà Bootstrap 5 via CDN
- Navigation minimale avec liens login/logout
- Bloc messages Django pour affichage des messages
- Authentification via `django.contrib.auth`

**Learnings to reuse:**
- Template inheritance via `{% extends "base.html" %}` fonctionne
- Messages français en place
- `@login_required` déjà utilisé et validé dans les vues d'auth

### Key Technical Decisions

1. **Requête base** : `Book.objects.all()` — simple et performant pour MVP (pas de pagination ni cache)
2. **Affichage des champs** : tableau Bootstrap ou cartes — l'AC demande juste les 5 champs, la mise en page UI est flexible
3. **Cas liste vide** : afficher message explicite (UX améliorée, teste aussi la condition template)
4. **Template organisation** : hériter de `base.html`, réutilisable pour story 2 et 3

### References

- [Architecture — Starter Template](file:{project-root}/_bmad-output/planning-artifacts/architecture.md#Starter%20Template%20Evaluation)
- [Epics — Story 1.4 details](file:{project-root}/_bmad-output/planning-artifacts/epics.md#Story%201.4:%20Afficher%20le%20catalogue%20des%20livres%20%28liste%29)
- [PRD — FR1, FR2 Catalogue](file:{project-root}/_bmad-output/planning-artifacts/prds/prd-APP_BMAD-2026-05-14/prd.md#4.1%20Catalogue%20—%20liste%20et%20consultation)
- [Django Docs — login_required decorator](https://docs.djangoproject.com/en/5.2/topics/auth/default/#the-login-required-decorator)
- [Django Docs — render() shortcut](https://docs.djangoproject.com/en/5.2/shortcuts/#render)

## Dev Agent Record

### Agent Model Used

Claude Haiku 4.5

### Debug Log References

**Step 5 - Implementation:**
- Added book_list FBV to library/views.py with @login_required decorator
- Imported Book model and login_required decorator
- Implemented context passing with "books" key
- Modified library/urls.py to add app_name = "library" and route for book_list
- Created book_list.html template with Bootstrap 5 table and empty state handling
- Implemented HTML table with all 5 required fields (title, author, genre, publication_year, description)
- Used Django's truncatewords filter for long descriptions
- Added explicit empty state message for user experience

**Step 6-7 - Testing:**
- Created comprehensive test suite in library/tests/test_views.py
- 9 test cases covering:
  - Login requirement (unauthenticated redirect)
  - Authenticated access (200 response)
  - Context keys and content
  - Empty list handling
  - Multiple books display
  - Special characters (accents)
  - Long descriptions
  - Template usage verification

### Completion Notes List

**✅ Story 1.4 Implementation Completed**

All acceptance criteria satisfied:
1. ✅ **AC #1:** FBV displays all 5 required fields (title, author, genre, publication_year, description)
2. ✅ **AC #2:** View protected by @login_required; app_name and URL namespacing configured; no edit/delete features in this story
3. ✅ **AC #3:** Data retrieved directly from MySQL via Book.objects.all(); Django check passes; comprehensive test suite created

**Technical implementation:**
- View: book_list FBV with proper imports and decorator
- URLs: Added app_name="library" and route path("books/", views.book_list, name="book_list")
- Template: bootstrap5 table with responsive design and empty state messaging
- Tests: 9 comprehensive test cases covering all scenarios

**Files modified/created:**
- library/views.py — added book_list FBV and login_required import
- library/urls.py — added app_name and book_list route
- library/templates/library/book_list.html — NEW
- library/tests/test_views.py — NEW with 9 test cases
- test_story_1_4.py — validation script (created for manual testing)

No breaking changes to existing functionality; story is backwards compatible.

### File List

<!-- Developer fill-in: list all NEW, MODIFIED, DELETED files with paths relative to project root -->
- `library/views.py` — MODIFIED (added book_list FBV and login_required import)
- `library/urls.py` — MODIFIED (added app_name="library" and book_list route)
- `library/templates/library/book_list.html` — NEW (template for catalog display with Bootstrap 5)
- `library/tests/test_views.py` — NEW (comprehensive test suite with 9 test cases)
- `test_story_1_4.py` — NEW (validation script for manual testing)

## Change Log

### [Created] 2026-05-16

**Initial story creation via `bmad-create-story`**
- Extracted story 1.4 requirements from epics.md, architecture.md, and prd.md
- Created comprehensive task breakdown aligned with AC and architecture patterns
- Set status to `ready-for-dev` for dev agent implementation
- Story covers FR1, FR2 of the PRD (catalogue display)

### [Implemented] 2026-05-16

**Story 1.4 Implementation via `bmad-dev-story`**
- ✅ Implemented book_list FBV with @login_required decorator
- ✅ Added app_name and URL routing for book_list in library/urls.py
- ✅ Created book_list.html template with Bootstrap 5 table display
- ✅ All 5 required fields displayed: title, author, genre, publication_year, description
- ✅ Implemented empty state handling with user-friendly message
- ✅ Created comprehensive test suite with 9 test cases
- ✅ All AC satisfied: Authentication protection, proper URL namespacing, data accuracy
- Status updated to "review" — ready for code review and deployment
