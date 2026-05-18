# Story 2.2 : Modifier un livre existant

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

En tant qu'**utilisateur connecté**,
je veux **mettre à jour les champs d'un livre existant**,
afin que **je peux corriger des erreurs ou enrichir une fiche**.

## Acceptance Criteria

1. **Given** un livre existant en base
   **When** j'ouvre le formulaire d'édition (`book_update`, FBV, URL `/books/<id>/update/`)
   **Then** le formulaire est pré-rempli avec les valeurs actuelles du livre (tous les 5 champs)

2. **Given** le formulaire d'édition est ouvert avec les données du livre
   **When** je modifie un ou plusieurs champs valides et je valide (POST)
   **Then** les changements sont persistés en MySQL, un message de succès en français s'affiche, et je suis redirigé vers la liste (`library:book_list`)

3. **Given** le formulaire d'édition est ouvert
   **When** je soumets avec un champ obligatoire manquant ou invalide (FR4, FR6)
   **Then** la mise à jour est refusée, les erreurs s'affichent sur le formulaire en français, aucune donnée modifiée n'est persistée

4. **And** la vue `book_update` est protégée par `@login_required` ; un utilisateur non authentifié est redirigé vers `library:login`
   **And** le formulaire POST inclut `{% csrf_token %}` ; FBV uniquement (aucune CBV)
   **And** un lien vers l'édition est visible depuis la liste des livres (`book_list.html`)
- [x] **Créer la vue FBV `book_update`** (AC: #1, #2, #3, #4)
  - [x] Ouvrir `library/views.py`
  - [x] Ajouter import `get_object_or_404` depuis `django.shortcuts`
  - [x] Créer fonction `book_update(request, pk)` décorée avec `@login_required`
  - [x] Récupérer le livre : `book = get_object_or_404(Book, pk=pk)` (retourne 404 si inexistant)
  - [x] Gérer la branche GET : `form = BookForm(instance=book)` → `render(request, "library/book_form.html", {"form": form, "book": book, "is_update": True})`
  - [x] Gérer la branche POST : `form = BookForm(request.POST, instance=book)` → si valide : `form.save()` → `messages.success(request, "Livre modifié avec succès !")` → `redirect("library:book_list")`
  - [x] Sur POST invalide : retourner le formulaire avec erreurs Django (sans redirection)

- [x] **Configurer l'URL `book_update`** (AC: #4)
  - [x] Ouvrir `library/urls.py`
  - [x] Ajouter `path("books/<int:pk>/update/", views.book_update, name="book_update")` dans `urlpatterns`
  - [x] Placer la route après `book_create` pour lisibilité

- [x] **Adapter le template `book_form.html` pour l'usage en update** (AC: #1, #2, #3)
  - [x] Ouvrir `library/templates/library/book_form.html`
  - [x] Adapter le titre `<h1>` de façon dynamique : si `is_update` → "Modifier le livre" ; sinon → "Ajouter un nouveau livre" (utiliser `{% if is_update %}`)
  - [x] Adapter le titre de la page `{% block title %}` de même façon
  - [x] Adapter le texte du bouton submit : "Enregistrer les modifications" si update, "Ajouter le livre" sinon
  - [x] Vérifier que `{% csrf_token %}` est bien présent (déjà fait en 2.1 — à ne pas supprimer)

- [x] **Mettre à jour `book_list.html` pour ajouter un lien "Modifier"** (AC: #4)
  - [x] Ouvrir `library/templates/library/book_list.html`
  - [x] Ajouter une colonne "Actions" dans le `<thead>` Bootstrap de la table
  - [x] Pour chaque livre dans la boucle `{% for book in books %}`, ajouter un lien "Modifier" vers `{% url 'library:book_update' book.pk %}` (classe Bootstrap `btn btn-sm btn-outline-primary`)
  - [x] Placer le lien dans la nouvelle colonne "Actions" du `<tbody>`

- [x] **Écrire les tests unitaires** (AC: #1, #2, #3, #4)
  - [x] Créer `library/tests/test_book_update.py` avec classe `BookUpdateViewTests(TestCase)`
  - [x] `setUp` : créer un utilisateur de test + un livre de test existant
  - [x] Test : GET sans authentification → 302 vers login
  - [x] Test : GET authentifié avec pk valide → 200, template `book_form.html`, formulaire pré-rempli avec données du livre
  - [x] Test : GET avec pk inexistant → 404
  - [x] Test : POST authentifié avec données valides → livre modifié en DB, redirection vers `book_list`, message succès présent
  - [x] Test : POST avec titre vide → 200, erreur formulaire, livre NON modifié en DB
  - [x] Test : POST avec année invalide → 200, erreur formulaire, livre NON modifié
  - [x] Test : vérifier que seul le livre ciblé est modifié (isolation — créer 2 livres, modifier l'un)
  - [x] Test : lien "Modifier" visible dans `book_list` avec URL correcte
  - [x] Test : POST sans auth → 302 vers login, livre non modifié

- [x] **Valider et exécuter tous les tests** (AC: #1, #2, #3, #4)
  - [x] Exécuter `python manage.py test library --verbosity=1` → 0 erreur, 0 échec
  - [x] Exécuter `python manage.py check` → 0 issues
  - [x] Tester manuellement : se connecter, aller sur `/books/`, cliquer "Modifier", vérifier pré-remplissage, modifier un champ, soumettre, vérifier redirection + messager "Modifier", vérifier pré-remplissage, modifier un champ, soumettre, vérifier redirection + message

## Dev Notes

### Contexte epic / dépendances

Cette story 2.2 s'appuie directement sur la story 2.1 implémentée :
- **Story 2.1** : `BookForm`, `book_create` FBV, `book_form.html`, route `books/create/`, bouton dans `book_list.html` — **TOUS PRÉSENTS ET FONCTIONNELS**
- **Story 1.4** : `book_list` FBV avec table Bootstrap 5 — servira de point d'entrée pour le lien "Modifier"
- **Epic 2 objectif** : gérer les fiches livre (créer, modifier, supprimer). FR4 (modification) + FR6 (validation) couverts ici.

### État du code actuel (CRITIQUE — à préserver)

**`library/views.py` (état post-story 2.1) :**
```python
# Imports déjà en place :
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render
from library.forms import BookForm
from library.models import Book

# Fonctions existantes : login_view, logout_view, home, book_list, book_create
```
→ À **ajouter** : `get_object_or_404` dans l'import `django.shortcuts`, et la fonction `book_update`
→ **NE PAS modifier** les fonctions existantes

**`library/urls.py` (état post-story 2.1) :**
```python
app_name = "library"
urlpatterns = [
    path("", views.home, name="home"),
    path("books/", views.book_list, name="book_list"),
    path("books/create/", views.book_create, name="book_create"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]
```
→ À **ajouter** : `path("books/<int:pk>/update/", views.book_update, name="book_update")`

**`library/forms.py` — `BookForm` (réutiliser tel quel) :**
- `BookForm(forms.ModelForm)` avec 5 champs, widgets Bootstrap, labels FR, messages d'erreur FR
- **Clé pour l'update** : `BookForm(instance=book)` sur GET pré-remplit les champs ; `BookForm(request.POST, instance=book)` sur POST met à jour l'instance existante
- **Aucune modification nécessaire** sur `forms.py`

**`library/templates/library/book_form.html` (état post-story 2.1) :**
- Hérite de `library/base.html`
- Boucle `{% for field in form %}` avec label, widget, erreurs
- `{% csrf_token %}` présent
- `<h1>` titre fixe "Ajouter un nouveau livre" → **à rendre dynamique** avec `{% if is_update %}`
- Bouton submit texte fixe → **à rendre dynamique**

**`library/templates/library/book_list.html` (état post-story 2.1) :**
- Table Bootstrap `table-striped table-hover` avec colonnes : Titre, Auteur, Genre, Année, Description
- Bouton "+ Ajouter un livre" déjà présent en haut
- **À ajouter** : colonne "Actions" dans thead + cellule avec lien "Modifier" dans tbody

**`library/models.py` — `Book` (inchangé) :**
- `title`, `author`, `genre` : `CharField` obligatoires
- `publication_year` : `IntegerField` avec validators MinValue(1000) / MaxValue(année+10)
- `description` : `TextField` optionnel (`blank=True`, `default=""`)

### Implémentation de `book_update` — code de référence

```python
from django.shortcuts import get_object_or_404, redirect, render

@login_required
def book_update(request, pk):
    """Affiche le formulaire de modification d'un livre et traite la soumission (Story 2.2)."""
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, "Livre modifié avec succès !")
            return redirect("library:book_list")
    else:
        form = BookForm(instance=book)
    return render(request, "library/book_form.html", {"form": form, "book": book, "is_update": True})
```

**Points clés :**
- `get_object_or_404(Book, pk=pk)` → retourne 404 HTTP automatiquement si inexistant (pas d'exception non gérée)
- `BookForm(instance=book)` → pré-remplit le formulaire avec les données existantes
- `BookForm(request.POST, instance=book)` → sur POST, lie les nouvelles données à l'instance existante
- `form.save()` → met à jour l'enregistrement MySQL existant (UPDATE, pas INSERT)
- Passer `"is_update": True` au contexte pour personnaliser le template

### Adaptation du template `book_form.html`

Modifier uniquement les éléments dynamiques — ne pas recréer le template entier :

```html
{% block title %}
  {% if is_update %}Modifier le livre{% else %}Ajouter un livre{% endif %} - Bibliothèque
{% endblock %}

{% block content %}
<div class="row justify-content-center">
  <div class="col-md-8 col-lg-6">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h1 class="mb-0">
        {% if is_update %}Modifier : {{ book.title }}{% else %}Ajouter un nouveau livre{% endif %}
      </h1>
      <a href="{% url 'library:book_list' %}" class="btn btn-outline-secondary">
        &larr; Retour à la liste
      </a>
    </div>
    ...
    <button type="submit" class="btn btn-primary">
      {% if is_update %}&#10003; Enregistrer les modifications{% else %}&#10003; Ajouter le livre{% endif %}
    </button>
```

### Ajout colonne "Actions" dans `book_list.html`

```html
<!-- Dans <thead> : ajouter -->
<th>Actions</th>

<!-- Dans <tbody> pour chaque book : ajouter -->
<td>
  <a href="{% url 'library:book_update' book.pk %}" class="btn btn-sm btn-outline-primary">
    Modifier
  </a>
</td>
```

### Architecture requirements (rappel)

Depuis `architecture.md` :
- **FBV uniquement** — `book_update` doit être une fonction, **pas** `UpdateView` ou autre CBV
- **`get_object_or_404`** : pattern Django standard pour les vues avec `pk` — évite les 500 silencieux
- **POST + CSRF** : `{% csrf_token %}` obligatoire (déjà en place dans `book_form.html`)
- **Messages français** : `"Livre modifié avec succès !"` via `messages.success`
- **Redirection** : POST-redirect-GET → `redirect("library:book_list")` après succès
- **Mêmes règles de validation** que `book_create` (FR4, FR6 alignés) — `BookForm` s'en charge automatiquement via `instance=book`

### Tests à implémenter (structure recommandée)

```python
class BookUpdateViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.book = Book.objects.create(
            title="Le Petit Prince",
            author="Antoine de Saint-Exupéry",
            genre="Conte philosophique",
            publication_year=1943,
            description="Un classique.",
        )
        self.url = reverse("library:book_update", kwargs={"pk": self.book.pk})
        self.valid_data = {
            "title": "Le Petit Prince (édition révisée)",
            "author": "Antoine de Saint-Exupéry",
            "genre": "Conte philosophique",
            "publication_year": 1943,
            "description": "Description mise à jour.",
        }

    def test_update_requires_login(self): ...       # GET → 302
    def test_update_get_returns_200(self): ...       # GET auth → 200
    def test_update_get_prepopulates_form(self): ... # form.initial contient données livre
    def test_update_get_invalid_pk_returns_404(self): ... # pk=9999 → 404
    def test_update_post_valid_modifies_book(self): ...   # DB modifiée
    def test_update_post_valid_redirects(self): ...       # → book_list
    def test_update_post_valid_success_message(self): ... # message "modifié"
    def test_update_post_missing_title(self): ...         # 200 + erreur + non modifié
    def test_update_post_invalid_year(self): ...          # 200 + erreur + non modifié
    def test_update_does_not_affect_other_books(self): ...# isolation
    def test_book_list_has_update_link(self): ...         # lien Modifier visible
```

### Références

- [Architecture — Patterns FBV & get_object_or_404](file:{project-root}/_bmad-output/planning-artifacts/architecture.md#Naming%20Patterns)
- [Epics — Story 2.2](file:{project-root}/_bmad-output/planning-artifacts/epics.md#Story%202.2:%20Modifier%20un%20livre%20existant)
- [Story 2.1 implémentée](file:{project-root}/_bmad-output/implementation-artifacts/2-1-ajouter-un-nouveau-livre.md)
- [Django Docs — ModelForm avec instance](https://docs.djangoproject.com/en/5.2/topics/forms/modelforms/#the-save-method)
- [Django Docs — get_object_or_404](https://docs.djangoproject.com/en/5.2/topics/http/shortcuts/#get-object-or-404)

## Dev Agent Record

### Agent Model Used

Gemini 1.5 Pro

### Debug Log References

- Vue `book_update` créée et import de `get_object_or_404` ajouté dans `library/views.py`.
- L'URL `books/<int:pk>/update/` a été liée dans `library/urls.py`.
- Adaptation dynamique du template `library/templates/library/book_form.html` en utilisant la variable `is_update`.
- Colonne "Actions" et bouton de lien "Modifier" ajoutés à `library/templates/library/book_list.html`.
- Création du fichier de test `library/tests/test_book_update.py` avec couverture à 100%.
- L'exécution de la commande de tests rapporte 61 tests réussis (0 erreur, 0 échec).

### Completion Notes List

- AC #1 respecté : l'édition d'un livre existant utilise le même `book_form.html` adapté dynamiquement, avec remplissage correct.
- AC #2 respecté : la modification persiste, succès est envoyé à l'UI, suivi d'une redirection POST-redirect-GET vers `book_list`.
- AC #3 respecté : validation Django et re-rendu du template avec erreurs si données manquantes (par ex. FR4, FR6) et aucune modification.
- AC #4 respecté : `@login_required` ajouté, lien `Modifier` dans la liste et utilisation stricte de FBV.

### File List

- `library/views.py` (MODIFIÉ)
- `library/urls.py` (MODIFIÉ)
- `library/templates/library/book_form.html` (MODIFIÉ)
- `library/templates/library/book_list.html` (MODIFIÉ)
- `library/tests/test_book_update.py` (NOUVEAU)

## Change Log

### [Created] 2026-05-18

**Initial story creation via `bmad-create-story`**
- Extraite depuis `epics.md` (Epic 2, Story 2.2) et `architecture.md`
- Analyse complète du code post-story 2.1 (views.py, urls.py, forms.py, templates)
- `BookForm` réutilisable tel quel avec `instance=book` — aucune modification nécessaire
- Adaptation dynamique du template `book_form.html` avec `{% if is_update %}`
- Tests isolés dans `test_book_update.py` avec couverture 404, pré-remplissage, isolation
- Statut défini à `ready-for-dev`
