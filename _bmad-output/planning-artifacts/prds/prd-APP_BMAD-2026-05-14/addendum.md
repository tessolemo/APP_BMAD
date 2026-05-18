# Addendum technique — PRD APP_BMAD

*Complète `prd.md` : choix d’implémentation, alternatives écartées, détails utiles à l’architecture sans figer les exigences fonctionnelles capacitaires.*

## Stack et persistance

- **Framework applicatif :** Django (Python), comme dans le brief.
- **Base de données :** MySQL pour la persistance des enregistrements Livre.
- **Migrations :** gérées par Django ; schéma aligné sur le glossaire du PRD.

## Interface MVP (tranché par PRD-002)

- **Approche :** pages HTML rendues côté serveur, formulaires Django pour création et modification, listes et actions de suppression cohérentes avec les patterns Django habituels.
- **Alternative écartée pour le MVP :** exposition d’une API REST + client JavaScript séparé — reportée pour limiter le périmètre et rester focalisé sur le modèle, les vues et l’ORM.

## Recherche (implémentation indicative)

- Recherche textuelle sur champs indexés ou filtrés côté requête ORM ; comportement exact (insensible à la casse, accents, opérateurs) laissé au design technique — les critères d’acceptation produit sont dans le PRD §7.

## Sécurité et déploiement

- Hors exigences réglementaires spécifiques pour ce MVP pédagogique.
- Hébergement, HTTPS, secrets : non prescrits dans le PRD ; à traiter lors de l’architecture / du déploiement.
