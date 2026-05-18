# Story 2.1 : Ajouter un nouveau livre

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

En tant qu'**utilisateur connecté**,
je veux **créer une fiche livre via un formulaire**,
afin que **ma collection grandit avec des données valides**.

## Acceptance Criteria

1. **Given** je suis sur le formulaire de création (`book_create`, FBV, template `library/book_create.html` ou `book_form.html`)
   **When** je soumets tous les champs obligatoires valides (titre, auteur, genre, année, description)
   **Then** le livre est enregistré en MySQL (table `library_book`), un message de succès en français s'affiche, et je suis redirigé vers la liste (`library:book_list`)

2. **Given** je suis sur le formulaire de création
   **When** je soumets le formulaire avec un champ obligatoire manquant ou invalide (ex. titre vide, année hors plage)
   **Then** la création est refusée, les erreurs de validation s'affichent sur le formulaire en français, aucune donnée n'est persistée

3. **And** la vue `book_create` est protégée par `@login_required` ; un utilisateur non authentifié est redirigé vers `library:login`
   **And** le formulaire POST inclut `{% csrf_token %}` ; aucune CBV n'est utilisée
   **And** un lien vers la création est visible depuis la liste des livres (`book_list.html`)

## Tasks / Subtasks

- [x] **Créer `BookForm` dans `library/forms.py`** (AC: #1, #2)
  - [x] Créer ou ouvrir `library/forms.py` (fichier probablement absent — à créer)
  - [x] Importer `forms` depuis Django et le modèle `Book`
  - [x] Déclarer `class BookForm(forms.ModelForm)` avec `Meta` → `model = Book`, `fields = ['title', 'author', 'genre', 'publication_year', 'description']`
  - [x] Personnaliser les `labels` en français (Titre, Auteur, Genre, Année de publication, Description)
  - [x] Ajouter des `widgets` Bootstrap (`forms.TextInput`, `forms.NumberInput`, `forms.Textarea` avec `class: form-control`)
  - [x] Messages d'erreur personnalisés en français via `error_messages` dans Meta

- [x] **Créer la vue FBV `book_create`** (AC: #1, #2, #3)
  - [x] Ouvrir `library/views.py`
  - [x] Importer `BookForm` depuis `library.forms`
  - [x] Créer fonction `book_create(request)` décorée avec `@login_required`
  - [x] Gérer les deux branches : `GET` → formulaire vide ; `POST` → valider et sauvegarder
  - [x] Sur POST valide : `form.save()` → `messages.success(request, "Livre ajouté avec succès !")` → `redirect("library:book_list")`
  - [x] Sur POST invalide : retourner le formulaire avec les erreurs Django
  - [x] Sur GET : `form = BookForm()` → `render(request, "library/book_form.html", {"form": form})`

- [x] **Créer le template `library/book_form.html`** (AC: #1, #2, #3)
  - [x] Créer `library/templates/library/book_form.html`
  - [x] Hériter de `{% extends "library/base.html" %}`
  - [x] Ajouter `{% block title %}Ajouter un livre - Bibliothèque{% endblock %}`
  - [x] Ajouter `{% block content %}` avec titre `<h1>` et card Bootstrap
  - [x] Formulaire HTML `<form method="post">` avec `{% csrf_token %}`
  - [x] Boucle `{% for field in form %}` avec label, widget, erreurs et help_text
  - [x] Affichage `{{ form.non_field_errors }}` pour les erreurs globales
  - [x] Bouton Submit Bootstrap + lien Annuler vers `library:book_list`

- [x] **Configurer l'URL `book_create`** (AC: #3)
  - [x] Ouvrir `library/urls.py`
  - [x] Ajouter `path("books/create/", views.book_create, name="book_create")` dans `urlpatterns`

- [x] **Mettre à jour `book_list.html` pour ajouter le lien "Ajouter un livre"** (AC: #3)
  - [x] Remplacer le `<h1>` seul par un `div` flex avec titre + bouton "+ Ajouter un livre"
  - [x] Lien Bootstrap `btn btn-success` pointant vers `{% url 'library:book_create' %}`

- [x] **Écrire les tests unitaires** (AC: #1, #2, #3)
  - [x] Créer `library/tests/test_book_create.py` avec classe `BookCreateViewTests`
  - [x] 20 tests couvrant : auth GET/POST, formulaire vide, création valide, persistance champs, redirection, message succès, description optionnelle, titre/auteur/genre manquants, année < 1000 / > max / non numérique, formulaire entièrement vide, lien depuis book_list, accents, vérification liste

- [x] **Valider et exécuter tous les tests** (AC: #1, #2, #3)
  - [x] 48 tests exécutés — 0 erreur — 0 échec ✅
  - [x] `python manage.py check` : 0 issues silenced ✅
  - [x] Correction bonus : `LOGIN_URL`/`LOGIN_REDIRECT_URL` dans `settings.py` (namespace `library:`) et `test_auth.py` alignés

## Dev Notes

### Contexte epic / dépendances

Cette story 2.1 s'appuie sur les acquis de l'Epic 1 :
- **Story 1.1** : Django configuré, MySQL connecté, `.env` en place
- **Story 1.2** : modèle `Book` avec les 5 champs (title, author, genre, publication_year, description) et validators (MinValueValidator 1000, MaxValueValidator année+10)
- **Story 1.3** : auth Django active, `@login_required` fonctionnel, `base.html` avec Bootstrap 5
- **Story 1.4** : `book_list` FBV implémentée et testée ; URL `library:book_list` disponible

**Epic 2 objectif** : permettre à l'utilisateur de gérer sa bibliothèque (créer, modifier, supprimer). Cette story 2.1 introduit la création (FR3, FR6 du PRD).

### État du code actuel (à préserver)

D'après l'analyse de l'implémentation des stories 1.x :

**`library/views.py` (état actuel) :**
- Fonctions présentes : `login_view`, `logout_view`, `home`, `book_list`
- Imports déjà en place : `messages`, `authenticate`, `login`, `logout`, `login_required`, `AuthenticationForm`, `redirect`, `render`, `Book`
- À **ajouter** (ne pas modifier les fonctions existantes) : import `BookForm`, fonction `book_create`

**`library/urls.py` (état actuel) :**
- `app_name = "library"`
- Routes existantes : `""` (home), `"books/"` (book_list), `"login/"`, `"logout/"`
- À **ajouter** : `"books/create/"` (book_create)

**`library/templates/library/book_list.html` (état actuel) :**
- Table Bootstrap 5 avec les 5 champs
- Pas de lien vers la création — à ajouter (bouton "Ajouter un livre")
- Template hérite de `library/base.html`

**`library/templates/library/base.html` :**
- Bootstrap 5 via CDN (bootstrap@5.3.0)
- Navigation : lien home, login/logout selon état auth
- Bloc `{% block content %}` pour le contenu
- Messages Django affichés en blocs `alert`

**`library/models.py` — modèle `Book` :**
```python
class Book(models.Model):
    title = models.CharField(max_length=255, verbose_name="Titre")
    author = models.CharField(max_length=255, verbose_name="Auteur")
    genre = models.CharField(max_length=100, verbose_name="Genre")
    publication_year = models.IntegerField(
        verbose_name="Année de publication",
        validators=[MinValueValidator(1000), MaxValueValidator(datetime.datetime.now().year + 10)]
    )
    description = models.TextField(verbose_name="Description", blank=True, default="")
    class Meta:
        ordering = ["-id"]
```
→ `description` est `blank=True` donc optionnel — le formulaire doit respecter ça.

### Architecture requirements

Selon `architecture.md` :
- **FBV uniquement** — aucune CBV (`CreateView`, `FormView`, etc.) — INTERDICTION ABSOLUE
- **`ModelForm`** : utiliser `BookForm(forms.ModelForm)` dans `library/forms.py`
- **Validation** : via formulaires ET modèle ; `form.add_error()` si besoin de validation côté vue ; `Model.clean()` en secours
- **Messages** : `django.contrib.messages` ; textes en **français** ; message de succès après création réussie
- **CSRF** : `{% csrf_token %}` obligatoire dans le formulaire POST
- **Redirection** : après succès → `redirect("library:book_list")` (pattern POST-redirect-GET)
- **Bootstrap 5 CDN** : déjà inclus dans `base.html` ; utiliser les classes `form-control`, `btn btn-primary`, `is-invalid`, etc.
- **Templates** : chemin `library/templates/library/book_form.html` ; héritage `{% extends "library/base.html" %}`
- **URLs** : `app_name = "library"` déjà configuré ; utiliser `{% url 'library:book_create' %}`

### Patterns à réutiliser (depuis stories 1.x)

- **Vue login_view** comme modèle de FBV avec GET/POST branching :
  ```python
  def book_create(request):
      if request.method == "POST":
          form = BookForm(request.POST)
          if form.is_valid():
              form.save()
              messages.success(request, "Livre ajouté avec succès !")
              return redirect("library:book_list")
      else:
          form = BookForm()
      return render(request, "library/book_form.html", {"form": form})
  ```
- **Décorateur** `@login_required` sur toutes les vues métier (comme `book_list`)
- **Template inheritance** : `{% extends "library/base.html" %}` + `{% block content %}` (comme `book_list.html`, `login.html`)
- **Tests** : pattern `BookListViewTests` comme référence ; classe `BookCreateViewTests` avec `setUp` créant un utilisateur

### Gestion des erreurs et messages

- **Succès** : `messages.success(request, "Livre ajouté avec succès !")` → le message apparaît dans `base.html` (bloc messages déjà en place)
- **Erreurs de validation** : affichées par Django dans le template via `{{ field.errors }}` et/ou `{{ form.non_field_errors }}`
- **Classes Bootstrap** : pour afficher les erreurs, on peut utiliser la classe `is-invalid` sur les inputs et `invalid-feedback` sur les messages d'erreur

### Exemple de template `book_form.html` recommandé

```html
{% extends "library/base.html" %}
{% block title %}Ajouter un livre - Bibliothèque{% endblock %}
{% block content %}
<div class="row justify-content-center">
  <div class="col-md-8">
    <h1 class="mb-4">Ajouter un nouveau livre</h1>
    <form method="post">
      {% csrf_token %}
      {% for field in form %}
        <div class="mb-3">
          <label for="{{ field.id_for_label }}" class="form-label">{{ field.label }}</label>
          {{ field }}  {# widget avec class form-control via BookForm.Meta.widgets #}
          {% if field.errors %}
            <div class="invalid-feedback d-block">{{ field.errors }}</div>
          {% endif %}
        </div>
      {% endfor %}
      <button type="submit" class="btn btn-primary">Ajouter</button>
      <a href="{% url 'library:book_list' %}" class="btn btn-secondary ms-2">Annuler</a>
    </form>
  </div>
</div>
{% endblock %}
```

### Fichier `library/forms.py` — à créer

Ce fichier n'existe pas encore. Le créer avec :

```python
"""Formulaires métier pour l'application Library."""
from django import forms
from library.models import Book


class BookForm(forms.ModelForm):
    """Formulaire de création et modification d'un Livre."""

    class Meta:
        model = Book
        fields = ['title', 'author', 'genre', 'publication_year', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'genre': forms.TextInput(attrs={'class': 'form-control'}),
            'publication_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
```

### Tests à implémenter (exemples de code)

```python
class BookCreateViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.url = reverse("library:book_create")
        self.valid_data = {
            "title": "Le Petit Prince",
            "author": "Antoine de Saint-Exupéry",
            "genre": "Conte philosophique",
            "publication_year": 1943,
            "description": "Un classique de la littérature française.",
        }

    def test_create_requires_login(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)

    def test_create_get_authenticated(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "library/book_form.html")

    def test_create_post_valid(self):
        self.client.login(username="testuser", password="testpass123")
        response = self.client.post(self.url, self.valid_data)
        self.assertEqual(Book.objects.count(), 1)
        self.assertRedirects(response, reverse("library:book_list"))

    def test_create_post_missing_title(self):
        self.client.login(username="testuser", password="testpass123")
        data = self.valid_data.copy()
        data["title"] = ""
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Book.objects.count(), 0)
        self.assertFormError(response, "form", "title", "Ce champ est obligatoire.")
```

### Références

- [Architecture — Patterns FBV](file:{project-root}/_bmad-output/planning-artifacts/architecture.md#Naming%20Patterns)
- [Architecture — Validation & Messages](file:{project-root}/_bmad-output/planning-artifacts/architecture.md#Process%20Patterns)
- [Epics — Story 2.1](file:{project-root}/_bmad-output/planning-artifacts/epics.md#Story%202.1:%20Ajouter%20un%20nouveau%20livre)
- [Django Docs — ModelForm](https://docs.djangoproject.com/en/5.2/topics/forms/modelforms/)
- [Django Docs — messages framework](https://docs.djangoproject.com/en/5.2/ref/contrib/messages/)
- [Django Docs — login_required](https://docs.djangoproject.com/en/5.2/topics/auth/default/#the-login-required-decorator)

## Dev Agent Record

### Agent Model Used

Claude Sonnet 4.6 (Thinking)

### Debug Log References

- `library/forms.py` créé (nouveau) — `BookForm` avec widgets Bootstrap et messages d'erreur FR
- `library/views.py` modifié — ajout import `BookForm` + vue `book_create` FBV avec `@login_required`
- `library/templates/library/book_form.html` créé — héritage `base.html`, boucle champs, erreurs, CSRF
- `library/urls.py` modifié — ajout route `books/create/` → `book_create`
- `library/templates/library/book_list.html` modifié — bouton "+ Ajouter un livre" ajouté
- `library/tests/test_book_create.py` créé — 20 tests unitaires
- **Correction bonus** : `config/settings.py` `LOGIN_URL`/`LOGIN_REDIRECT_URL` corrigés en `library:login` / `library:home` (bug pre-existant story 1.3 qui causait 4 erreurs de test)
- `library/tests/test_auth.py` corrigé — `reverse("login")` → `reverse("library:login")` etc.
- Résultat final : **48 tests — 0 erreur — 0 échec ✅**

### Completion Notes List

✅ **AC #1** — Création valide : `BookForm` + `book_create` FBV → `form.save()` → `messages.success` FR → `redirect("library:book_list")`
✅ **AC #2** — Validation erreurs : champs obligatoires manquants et année hors plage → 200 + erreurs Django affichées, 0 livre créé
✅ **AC #3** — Protection `@login_required`, `{% csrf_token %}` présent, FBV uniquement, bouton lien depuis `book_list`
✅ **Bonus** — Correction `LOGIN_URL` namespace (bug pre-existant), 48/48 tests verts

### File List

- `library/forms.py` — NOUVEAU (BookForm avec widgets Bootstrap et labels/messages FR)
- `library/views.py` — MODIFIÉ (import BookForm ajouté, vue book_create FBV ajoutée)
- `library/templates/library/book_form.html` — NOUVEAU (formulaire création livre Bootstrap 5)
- `library/urls.py` — MODIFIÉ (route books/create/ ajoutée)
- `library/templates/library/book_list.html` — MODIFIÉ (bouton + Ajouter un livre ajouté)
- `library/tests/test_book_create.py` — NOUVEAU (20 tests unitaires BookCreateViewTests)
- `config/settings.py` — MODIFIÉ (LOGIN_URL et LOGIN_REDIRECT_URL corrigés avec namespace library:)
- `library/tests/test_auth.py` — MODIFIÉ (reverse() corrigés avec namespace library:)

## Change Log

### [Created] 2026-05-18

**Initial story creation via `bmad-create-story`**
- Extraite depuis `epics.md` (Epic 2, Story 2.1) et `architecture.md`
- Analyse de l'état réel du code (stories 1.1–1.4 implémentées)
- Contexte complet pour création de `library/forms.py` (BookForm) et vue `book_create` (FBV)
- Patterns de tests fournis, erreurs de validation FR6 couvertes
- Statut défini à `ready-for-dev`
