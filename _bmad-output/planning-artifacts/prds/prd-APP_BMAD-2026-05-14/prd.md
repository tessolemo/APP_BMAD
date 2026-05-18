---
title: "PRD — Bibliothèque personnelle (APP_BMAD)"
created: 2026-05-14
updated: 2026-05-14
---

# PRD : application web de gestion de bibliothèque personnelle

*Titre de travail — aligné sur le brief du 2026-05-14.*

## 0. Objet du document

Ce PRD s’adresse au **porteur produit / apprenant** et aux **étapes aval** (UX, architecture, epics / stories) comme **référence unique de périmètre MVP**. Il s’appuie sur le brief `brief-APP_BMAD-2026-05-14` ; il ne le recopie pas mais en **fixe les exigences testables**. Vocabulaire ancré au **§3 Glossaire**. Les exigences fonctionnelles sont **numérotées globalement (FR-1…)**. Les choix techniques détaillés vivent dans **`addendum.md`**. Les inférences non confirmées sont balisées **`[ASSUMPTION: …]`** et récapitulées au **§9**.

## 1. Vision

Application web permettant de **tenir une bibliothèque personnelle de livres** : une **source de vérité** avec métadonnées cohérentes et des opérations fiables (création, lecture, mise à jour, suppression et recherche).

Le produit sert d’**exercice pédagogique borné** : livrer un **MVP en quelques semaines**, pratiquer la méthode BMad et enchaîner vers l’implémentation sans diluer l’objectif par des fonctionnalités annexes. La valeur distinctive est **méthodologique** : périmètre clair, hors-scope explicite et critères d’acceptation — pas une différenciation marché.

## 2. Utilisateur cible

### 2.1 Persona principale — « L’apprenant-bibliothécaire » `[ILLUSTRATIVE]`

Persona **illustrative** (contexte d’apprentissage, pas issu de recherche utilisateur) : toi en tant qu’**apprenant** qui veut **modéliser une collection réelle ou fictive**, manipuler Django et MySQL, et **garder une trace structurée** des livres sans disperser l’information dans des tableurs ou des notes.

### 2.2 Jobs To Be Done

- **Fonctionnel :** centraliser les livres avec **titre, auteur, genre, année, description** ; retrouver rapidement un ouvrage ; corriger une fiche sans casser le reste de la base.
- **Émotionnel :** confiance — ne pas « perdre » sa liste ni créer des doublons ingérables.
- **Contextuel :** MVP **court** compatible avec un cycle d’apprentissage de quelques semaines.

### 2.3 Non-utilisateurs (v1)

- **Autres personnes** que le premier utilisateur : **hors MVP** sauf décision explicite ultérieure (cf. brief).
- **Organisations** ou équipes multi-rôles : hors MVP.

### 2.4 Parcours utilisateur clés

- **UJ-1** — Consulter la liste des livres enregistrés.
- **UJ-2** — Ajouter un nouveau livre avec les champs obligatoires du MVP.
- **UJ-3** — Modifier la fiche d’un livre existant.
- **UJ-4** — Supprimer un livre de la bibliothèque.
- **UJ-5** — Rechercher des livres à partir de critères textuels sur les champs prévus (réalise la recherche MVP).

## 3. Glossaire

- **Livre** — Entité métier représentant un ouvrage dans la bibliothèque ; porte **titre**, **auteur**, **genre**, **année de publication**, **description**. Un Livre est unique en base ; pas de notion d’exemplaires multiples au MVP.
- **Bibliothèque** — L’ensemble des Livres gérés par l’application pour l’utilisateur MVP.
- **MVP** — Première version livrable décrite par ce PRD : CRUD + recherche, persistance MySQL, stack Django (détails dans `addendum.md`).
- **CRUD** — Créer, Lire, Mettre à jour, Supprimer des Livres via l’interface web.

## 4. Fonctionnalités

### 4.1 Catalogue — liste et consultation

**Description :** L’utilisateur voit les livres de sa bibliothèque sous une forme exploitable (liste ou équivalent). Chaque entrée reflète les champs du MVP. Ce parcours couvre la lecture seule sans édition (UJ-1).

**Exigences fonctionnelles :**

- **FR-1** — L’utilisateur peut **afficher** l’ensemble des Livres enregistrés (UJ-1).
- **FR-2** — L’affichage inclut au minimum **titre**, **auteur**, **genre**, **année de publication** et **description** pour chaque Livre.

**Notes :** Présentation précise (tableau, cartes, pagination) — travail UX / UI ; hors prescription fonctionnelle autre que la lisibilité des champs.

### 4.2 Gestion des fiches livre — création, modification, suppression

**Description :** L’utilisateur maintient sa bibliothèque par ajout, correction et retrait de fiches. Les champs sont ceux du glossaire ; validations de base (champs requis, formats raisonnables) pour éviter des enregistrements incohérents. `[ASSUMPTION:]` année saisie comme entier dans une plage bibliographique plausible ; règles exactes laissées à l’implémentation si non spécifiées ici.

**Exigences fonctionnelles :**

- **FR-3** — L’utilisateur peut **créer** un Livre avec **titre**, **auteur**, **genre**, **année de publication** et **description** (UJ-2).
- **FR-4** — L’utilisateur peut **modifier** tout champ d’un Livre existant (UJ-3).
- **FR-5** — L’utilisateur peut **supprimer** un Livre (UJ-4) avec une **confirmation** avant suppression définitive `[ASSUMPTION:]` mécanisme de confirmation minimal acceptable (dialogue ou page de confirmation).
- **FR-6** — Le système **rejette** la création ou la mise à jour si des **champs obligatoires MVP** sont manquants ou manifestement invalides, avec **retour utilisateur** clair (message d’erreur).

**NFR propres à la fonctionnalité :**

- Les opérations CRUD **persistent** en base MySQL (alignement brief ; voir addendum).

### 4.3 Recherche dans la bibliothèque

**Description :** L’utilisateur trouve des Livres en saisissant une requête (ou critères) couvrant les champs convenus pour le MVP. La recherche complète les parcours UJ-5.

**Exigences fonctionnelles :**

- **FR-7** — L’utilisateur peut **rechercher** des Livres par correspondance sur **titre** et **auteur** (minimum brief).
- **FR-8** — La recherche MVP étend la correspondance à **genre**, **année de publication** et **description** (décision PRD-003).
- **FR-9** — Le résultat de recherche indique clairement **l’absence de résultat** lorsqu’aucun Livre ne correspond.

**Notes :** Sémantique fine (accents, casse, sous-chaîne vs mot entier) — préciser en architecture ; le **§7** fixe les tests d’acceptation produit.

## 5. Non-objectifs (explicites)

- **Emprunts, réservations, file d’attente** — `[NON-GOAL for MVP]`
- **Codes-barres, import massif, couvertures distantes, recommandations** — `[NON-GOAL for MVP]`
- **Application mobile native** — `[NON-GOAL for MVP]`
- **Multi-utilisateurs avancé, rôles et permissions fines, intégrations tierces** — `[NON-GOAL for MVP]`
- **API publique documentée ou client SPA** comme livrable MVP — `[v2 — out of MVP]` sauf changement de scope (cf. addendum : interface web rendue côté serveur pour le MVP).

## 6. Périmètre MVP

### 6.1 Dans le périmètre

- Modèle **Livre** avec les cinq champs ; **CRUD** ; **recherche** sur les cinq champs.
- Stack **Django + MySQL** (rappel addendum).
- Interface web permettant d’exécuter UJ-1 à UJ-5.

### 6.2 Hors périmètre MVP

- Tous les éléments du **§5** ; raison : **borner** le MVP pédagogique (brief).

## 7. Mesures de succès

**Principales**

- **Livraison MVP** — CRUD + recherche opérationnels, données dans **MySQL**, dans un **délai de quelques semaines** (objectif brief, non date calendaire imposée dans ce PRD).
- **Fiabilité des opérations** — création, modification, suppression sans erreur silencieuse sur **jeux de test manuels** définis ci-dessous.
- **Pertinence de la recherche** — les cas suivants passent (données de test à préparer en implémentation) :
  - **T1** — Un livre avec titre unique est **retourné** quand on cherche une **sous-chaîne** de ce titre.
  - **T2** — Un livre avec auteur connu est **retourné** quand on cherche le **nom de famille** de l’auteur (si présent dans le champ auteur).
  - **T3** — Une requête qui ne correspond à **aucun** champ d’aucun livre produit **zéro résultat** avec message adapté (FR-9).

**Secondaires**

- **Lisibilité du code** — modèles, migrations et logique de recherche **compréhensibles** par le porteur (critère qualitatif brief).

**Contre-métriques (ne pas optimiser)**

- **Nombre de fonctionnalités** — ne pas augmenter le scope pour « enrichir » le portfolio ; priorité à la **chaîne BMad + qualité du périmètre défini**.
- **Complexité de l’UI** — ne pas viser une expérience grand public avant d’avoir validé le noyau données + CRUD + recherche.

## 8. Questions ouvertes

1. **Authentification** — Besoin d’un compte utilisateur dès le MVP ou environnement implicitement personnel ? (lié à `[ASSUMPTION:]` §9.)
2. **Hébergement** — Local uniquement vs déploiement accessible : impact sécurité et auth.
3. **Unicité** — Faut-il interdire les doublons exacts (même titre + auteur + année) au MVP ? Non tranché dans le brief.

## 9. Index des hypothèses

- **`[ASSUMPTION:]`** — Confirmation utilisateur avant suppression (FR-5) via mécanisme minimal à préciser en UX/implémentation.
- **`[ASSUMPTION:]`** — MVP mono-utilisateur en environnement de confiance ; pas de prescription produit détaillée sur l’auth (cf. `decision-log.md` PRD-004).
- **`[ASSUMPTION:]`** — Validation de l’**année** : entier plausible ; règles fines en implémentation.

---

*Références : brief `brief-APP_BMAD-2026-05-14` ; journal `decision-log.md` ; technique `addendum.md`.*
