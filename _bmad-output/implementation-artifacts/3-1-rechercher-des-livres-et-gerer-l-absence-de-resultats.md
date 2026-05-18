# Story 3.1 : Rechercher des livres et gérer l'absence de résultats

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

En tant qu'**utilisateur connecté**,
je veux **saisir une requête et voir les livres correspondants ou un message clair si aucun ne correspond**,
afin de **retrouver rapidement un ouvrage dans mon catalogue**.

## Acceptance Criteria

1. **Given** des livres en base (y compris jeux de test pour T1–T3)
   **When** je soumets une recherche avec le paramètre GET `q` sur une vue de recherche dédiée ou intégrée à la liste
   **Then** les résultats utilisent `__icontains` et `Q` sur les cinq champs (titre, auteur, genre, année de publication, description) avec un opérateur logique OU. (Cela couvre FR7 et FR8)

2. **Given** une recherche effectuée
   **When** aucun livre ne correspond à la requête
   **Then** l'interface indique explicitement l'absence de résultat (FR9, T3) via un message dédié (ex: "Aucun livre trouvé pour '...'") au lieu d'une simple liste vide.

3. **Given** le projet en cours
   **When** la fonctionnalité de recherche est terminée
   **Then** le README documente la sémantique de recherche (recherche textuelle globale) et la collation MySQL retenue.

4. **And** la vue ou la logique de recherche est protégée par `@login_required`
   **And** la fonctionnalité utilise des FBV uniquement
   **And** les cas produit T1 (sous-chaîne titre) et T2 (portion auteur / nom de famille) sont couverts.

## Tasks / Subtasks

- [x] **Implémenter la logique de recherche dans `book_list`** (AC: #1, #4)
  - [x] Ouvrir `library/views.py` et modifier la vue `book_list(request)`
  - [x] Récupérer le paramètre de recherche : `query = request.GET.get('q', '')`
  - [x] Si `query` n'est pas vide, filtrer les livres avec `Q` : `books.filter(Q(title__icontains=query) | Q(author__icontains=query) | Q(genre__icontains=query) | Q(publication_year__icontains=query) | Q(description__icontains=query))`
  - [x] Ajouter `query` au contexte envoyé au template pour l'afficher

- [x] **Mettre à jour le template `book_list.html` avec la barre de recherche** (AC: #1, #2)
  - [x] Ajouter un formulaire de recherche (méthode GET) au-dessus de la table
  - [x] Le champ `input` doit avoir `name="q"` et conserver la valeur actuelle `value="{{ query }}"`
  - [x] Modifier l'alerte d'absence de livre :
    - Si `query` est présent : "Aucun livre trouvé pour la recherche '{{ query }}'."
    - Sinon (catalogue vide) : "Votre bibliothèque est vide pour le moment."

- [x] **Mettre à jour le `README.md`** (AC: #3)
  - [x] Ajouter une section "Recherche" documentant l'utilisation du paramètre `q` et du `__icontains`
  - [x] Préciser que la base MySQL avec collation `utf8mb4` gère l'insensibilité à la casse selon son paramétrage (ex: `utf8mb4_unicode_ci` ou `utf8mb4_0900_ai_ci`)

- [x] **Écrire les tests unitaires** (AC: #1, #2, #4)
  - [x] Créer `library/tests/test_book_search.py` avec `BookSearchTests(TestCase)`
  - [x] Test : recherche par sous-chaîne du titre (Cas T1)
  - [x] Test : recherche par portion du nom de l'auteur (Cas T2)
  - [x] Test : recherche par genre, année et description
  - [x] Test : recherche sans résultat affiche un message adapté (Cas T3)
  - [x] Test : recherche vide affiche tout le catalogue

- [x] **Valider et exécuter tous les tests**
  - [x] `python manage.py test library`
  - [x] Test manuel T1, T2, T3 sur l'interface

## Dev Notes

### Contexte architectural
- **Intégration** : Plutôt que de créer une vue `book_search` séparée, il est recommandé d'intégrer la logique de recherche directement dans `book_list`. Cela centralise l'affichage et permet de chercher dans le catalogue existant très naturellement.
- **Requêtes ORM** : L'utilisation de l'objet `Q` depuis `django.db.models` est nécessaire pour faire un OR (le `filter` standard fait un AND).
- Attention à l'import de `Q` : `from django.db.models import Q`

## Dev Agent Record

### Agent Model Used

Gemini 1.5 Pro

### Debug Log References

- Modification de `library/views.py` : utilisation de `Q` pour gérer le filtrage OU avec `__icontains`.
- Modification de `library/templates/library/book_list.html` pour intégrer un formulaire GET avec input `q`.
- README.md mis à jour avec une section "Recherche (Story 3.1)" expliquant la collation.
- Ajout de `library/tests/test_book_search.py` avec 8 tests spécifiques (T1, T2, T3, etc).
- L'exécution de `python manage.py test library` indique 79 tests réussis.

### Completion Notes List

- AC #1 respecté : l'opérateur logique `OU` est effectif sur les cinq champs grâce à `Q() | Q()`.
- AC #2 respecté : lorsque le résultat est vide et qu'il y a une query, un message contextuel est affiché ("Aucun livre ne correspond à votre recherche...").
- AC #3 respecté : la méthode `__icontains` et l'importance du charset/collation MySQL sont documentées dans le README.
- AC #4 respecté : FBV toujours strictement utilisées (`book_list` est décorée `@login_required`).

### File List

- `library/views.py` (MODIFIÉ)
- `library/templates/library/book_list.html` (MODIFIÉ)
- `README.md` (MODIFIÉ)
- `library/tests/test_book_search.py` (NOUVEAU)

## Change Log

### [Created] 2026-05-18

- Story 3.1 générée à l'aide de la compétence `bmad-create-story`.
- Extraction des critères depuis l'Epic 3 (FR7, FR8, FR9, NFR3).
