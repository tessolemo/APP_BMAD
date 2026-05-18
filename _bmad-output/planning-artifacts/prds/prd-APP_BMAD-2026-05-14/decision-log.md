# Journal de décisions — PRD APP_BMAD (bibliothèque personnelle)

## 2026-05-14

### Décision PRD-001 — Création du dossier et intention

- **Contexte :** Invocation `bmad-prd` en mode Créer ; brief `brief-APP_BMAD-2026-05-14` comme entrée unique.
- **Décision :** Créer l’espace `{planning_artifacts}/prds/prd-APP_BMAD-2026-05-14/` avec `prd.md`, `decision-log.md`, `addendum.md`.
- **Statut :** Accepté.

### Décision PRD-002 — Forme de l’interface MVP

- **Contexte :** Le brief indique que la forme concrète de l’UI (templates Django vs API + client) doit être tranchée dans le PRD.
- **Décision :** MVP livré en **interface web rendue côté serveur** (pages Django + formulaires) pour minimiser la surface technique et maximiser l’apprentissage Django/MySQL. Une API REST dédiée ou un client SPA est **hors MVP** sauf changement explicite.
- **Emplacement :** `addendum.md` (détail) ; exigences capacitaires dans `prd.md` §4.
- **Statut :** Accepté pour ce cycle.

### Décision PRD-003 — Périmètre recherche

- **Contexte :** Brief impose au minimum titre et auteur ; autres champs « selon choix PRD ».
- **Décision :** La recherche MVP couvre **titre, auteur, genre, année de publication et description** (cohérent avec les champs du modèle Livre et l’objectif « source de vérité »).
- **Statut :** Accepté.

### Décision PRD-004 — Utilisateurs et authentification MVP

- **Contexte :** Brief : utilisateur principal = apprenant ; autres utilisateurs hors MVP sauf décision explicite.
- **Décision :** MVP **mono-utilisateur implicite** (pas de gestion de comptes multiples, pas de rôles). `[ASSUMPTION:]` déploiement usage personnel / environnement de confiance ; mécanisme d’auth minimal (ex. session développeur ou Django admin) laissé à l’architecture — non prescrit dans les FRs produit.
- **Statut :** Provisoire — à confirmer si un besoin d’auth apparaît avant implémentation.

### Décision PRD-005 — Jeux de test pour la recherche

- **Contexte :** Brief exige des jeux de test définis dans le PRD pour valider la pertinence de la recherche.
- **Décision :** Jeux de test minimaux décrits dans `prd.md` §7 (critères d’acceptation MVP), exécutables manuellement ou via tests automatisés ultérieurs.
- **Statut :** Accepté.

### Décision PRD-006 — Rédaction initiale du PRD

- **Contexte :** Synthèse du brief en `prd.md` + détails techniques en `addendum.md`.
- **Décision :** Version initiale enregistrée le 2026-05-14 ; étape **Finalize** BMad (audit log, validation subagent, polish éditorial) **non exécutée dans cette session** — à faire si tu veux un PRD « merge-ready » niveau processus complet.
- **Statut :** Brouillon prêt à revue humaine.
