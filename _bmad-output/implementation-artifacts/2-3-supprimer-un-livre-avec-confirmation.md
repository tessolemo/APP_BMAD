# Story 2.3 : Supprimer un livre avec confirmation

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

En tant qu'**utilisateur connecté**,
je veux **pouvoir supprimer un livre de ma collection avec une étape de confirmation**,
afin d'**éviter toute suppression accidentelle d'une fiche livre**.

## Acceptance Criteria

1. **Given** un livre existant
   **When** je clique sur "Supprimer" depuis la liste des livres
   **Then** je suis redirigé vers une page de confirmation dédiée (GET `books/<id>/delete/`) affichant le titre du livre et me demandant de confirmer l'action

2. **Given** je suis sur la page de confirmation de suppression
   **When** je confirme la suppression (POST)
   **Then** le livre est définitivement supprimé de la base de données (MySQL), un message de succès en français s'affiche, et je suis redirigé vers la liste des livres (`library:book_list`)

3. **Given** je suis sur la page de confirmation de suppression
   **When** je clique sur "Annuler"
   **Then** aucune suppression n'est effectuée et je suis redirigé vers la liste des livres (`library:book_list`)

4. **And** la vue de suppression est protégée par `@login_required` (les accès anonymes sont redirigés vers `login`)
   **And** la suppression s'effectue obligatoirement via une requête POST avec un `{% csrf_token %}` (pas de suppression directe via GET)
   **And** une tentative d'accès à la suppression d'un ID inexistant renvoie une erreur 404

## Tasks / Subtasks

- [x] **Créer la vue FBV `book_delete`** (AC: #1, #2, #3, #4)
  - [x] Ouvrir `library/views.py`
  - [x] Créer la fonction `book_delete(request, pk)` décorée avec `@login_required`
  - [x] Récupérer le livre avec `book = get_object_or_404(Book, pk=pk)`
  - [x] Gérer la branche POST : `book.delete()` → `messages.success(request, "Livre supprimé avec succès.")` → `redirect("library:book_list")`
  - [x] Gérer la branche GET : `render(request, "library/book_confirm_delete.html", {"book": book})`

- [x] **Configurer l'URL `book_delete`** (AC: #1)
  - [x] Ouvrir `library/urls.py`
  - [x] Ajouter `path("books/<int:pk>/delete/", views.book_delete, name="book_delete")` dans `urlpatterns`

- [x] **Créer le template de confirmation `book_confirm_delete.html`** (AC: #1, #2, #3, #4)
  - [x] Créer le fichier `library/templates/library/book_confirm_delete.html`
  - [x] Hériter de `library/base.html` et définir le bloc `title` ("Confirmer la suppression")
  - [x] Dans `block content`, afficher un titre "Supprimer le livre" et un message d'alerte (Bootstrap `alert alert-warning`) "Êtes-vous sûr de vouloir supprimer le livre '{{ book.title }}' ?"
  - [x] Créer un `<form method="post">` contenant `{% csrf_token %}`
  - [x] Ajouter un bouton de soumission `btn btn-danger` ("Confirmer la suppression")
  - [x] Ajouter un lien d'annulation `btn btn-secondary` pointant vers `{% url 'library:book_list' %}`

- [x] **Mettre à jour `book_list.html` avec le bouton Supprimer** (AC: #1)
  - [x] Ouvrir `library/templates/library/book_list.html`
  - [x] Dans la colonne "Actions" (déjà créée en Story 2.2), ajouter à côté de "Modifier" un lien "Supprimer" vers `{% url 'library:book_delete' book.pk %}`
  - [x] Utiliser la classe Bootstrap `btn btn-sm btn-outline-danger` pour ce bouton

- [x] **Écrire les tests unitaires** (AC: #1, #2, #3, #4)
  - [x] Créer `library/tests/test_book_delete.py` avec la classe `BookDeleteViewTests(TestCase)`
  - [x] `setUp` : créer un utilisateur de test et un livre
  - [x] Test : GET sans auth → redirection login (302)
  - [x] Test : GET avec un ID valide → 200, template `book_confirm_delete.html` utilisé, contexte contient le livre
  - [x] Test : GET avec un ID invalide → 404
  - [x] Test : POST sans auth → redirection login (302), livre non supprimé
  - [x] Test : POST avec ID valide → livre supprimé (count=0), redirection vers `book_list`, message de succès présent
  - [x] Test : bouton Supprimer visible dans `book_list` avec la bonne URL

- [x] **Valider et exécuter tous les tests**
  - [x] Lancer `python manage.py test library` et vérifier que tout est au vert
  - [x] Lancer `python manage.py check`
  - [x] Tester manuellement : navigation vers `/books/`, clic sur Supprimer, annulation (vérifier retour liste sans suppression), clic sur Supprimer puis confirmation (vérifier suppression DB et message).

## Dev Notes

### Contexte architectural
- **Pattern FBV** : Aucune vue de classe (`DeleteView`) autorisée, tout en fonctions de vues (conformément à l'Architecture).
- **Protection CSRF** : Une suppression ne doit jamais se faire via une requête GET (ex: clic sur un lien `href`). Un lien GET doit amener sur un formulaire qui, lui, fait le POST de suppression. C'est sécurisé contre les attaques CSRF et c'est exactement ce que demande l'AC #4.
- **Messages utilisateurs** : Utilisation de `django.contrib.messages` en français (ex: "Livre supprimé avec succès.").

### Code existant pertinent
- `get_object_or_404` est déjà importé dans `library/views.py`.
- Le fichier `library/templates/library/book_list.html` a déjà la colonne `<th>Actions</th>`.
- Les routes `book_list`, `book_create`, `book_update` existent dans `library/urls.py`.

### Implémentation FBV cible pour `book_delete`
```python
@login_required
def book_delete(request, pk):
    """Affiche la confirmation de suppression et traite la suppression (Story 2.3)."""
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        messages.success(request, "Livre supprimé avec succès.")
        return redirect("library:book_list")
    return render(request, "library/book_confirm_delete.html", {"book": book})
```

## Dev Agent Record

### Agent Model Used

Gemini 1.5 Pro

### Debug Log References

- Vue `book_delete` créée dans `library/views.py`.
- URL `books/<int:pk>/delete/` configurée dans `library/urls.py`.
- Template `library/templates/library/book_confirm_delete.html` créé avec alerte et confirmation POST.
- Bouton "Supprimer" ajouté dans la liste des actions de `library/templates/library/book_list.html`.
- Fichier de test `library/tests/test_book_delete.py` créé avec 10 tests pour `book_delete`.
- Exécution des tests : 71/71 tests réussis.

### Completion Notes List

- AC #1 respecté : un clic sur "Supprimer" dans la liste redirige sur la page de confirmation (GET).
- AC #2 respecté : la validation via POST supprime le livre, envoie le message de succès et redirige vers `book_list`.
- AC #3 respecté : l'annulation redirige vers `book_list` sans suppression.
- AC #4 respecté : vue sécurisée par `@login_required`, suppression en POST seulement (avec CSRF token), et gère le 404 pour un livre inexistant (grâce à `get_object_or_404`).

### File List

- `library/views.py` (MODIFIÉ)
- `library/urls.py` (MODIFIÉ)
- `library/templates/library/book_confirm_delete.html` (NOUVEAU)
- `library/templates/library/book_list.html` (MODIFIÉ)
- `library/tests/test_book_delete.py` (NOUVEAU)

## Change Log

### [Created] 2026-05-18

- Story générée à l'aide de la compétence `bmad-create-story`.
- Contexte et acceptances basés sur les exigences de l'Epic 2 et l'Architecture FBV stricte.
