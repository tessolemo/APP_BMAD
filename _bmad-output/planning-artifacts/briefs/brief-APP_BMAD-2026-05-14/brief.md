---
title: "Product Brief — Gestion de bibliothèque personnelle (APP_BMAD)"
status: ready-for-prd
created: 2026-05-14
updated: 2026-05-14
---

# Product Brief : application de gestion de bibliothèque de livres

## Executive Summary

Application web pour **gérer une bibliothèque de livres** : ajout, modification, suppression et **recherche** d’ouvrages avec **titre, auteur, genre, année de publication et description**. Objectif principal : **pédagogie** — livrer un **MVP en quelques semaines**, **pratiquer la méthode BMad**, puis produire un **PRD** structuré. Stack retenue : **Python / Django** et **MySQL** pour la persistance.

## The Problem

Sans outil dédié, une collection personnelle vit souvent dans des listes éparses (notes, tableurs) ou la mémoire. Il devient pénible de **retrouver** un livre, de **garder des métadonnées cohérentes** et de **faire évoluer** les fiches sans doublons ni perte d’information. Ici, le problème utilisateur est volontairement **simple** : une **source de vérité** et des **opérations de base** fiables — adapté à un MVP d’apprentissage sans diluer l’objectif.

## The Solution

Application centrée sur le **modèle Livre** avec **CRUD** complet et **recherche** sur les champs clés (au minimum **titre** et **auteur** ; genre, année et description selon les choix UX/techniques du PRD).

**Django** structure l’application et l’accès aux données ; **MySQL** stocke les enregistrements. La forme de l’UI (templates Django, API + client léger, etc.) sera **tranchée dans le PRD**.

## What Makes This Different

Pas de « moat » marché : positionnement **honnête** — **projet personnel d’apprentissage** mêlant **compétences techniques** (Django, MySQL, vues ou API selon le choix) et **discipline produit** (BMad → PRD). La valeur distinctive est **pédagogique et méthodologique** : un périmètre MVP **borné** et **documenté**, plutôt qu’une application générique surchargée.

## Who This Serves

- **Utilisateur principal** : toi, **apprenant** et **premier utilisateur** de l’outil pour ta bibliothèque.
- **Bénéficiaire indirect** : ton **futur toi** (voire d’autres utilisateurs si le périmètre s’ouvre) — **hors scope MVP** sauf décision explicite dans le PRD.

## Success Criteria

- **MVP livré en quelques semaines** : CRUD + recherche sur les champs convenus ; données dans **MySQL**.
- **Qualité d’apprentissage** : code **lisible** (modèles Django, migrations, recherche raisonnable).
- **Passerelle BMad** : ce brief et le PRD décrivent **périmètre**, **hors-scope** et **critères d’acceptation** du MVP.
- **Indicateurs** : création / modification / suppression sans erreur ; recherche pertinente sur **jeux de test** définis dans le PRD.

## Scope

**In (MVP)**

- Champs livre : **titre, auteur, genre, année, description**.
- **CRUD** et **recherche**.
- Stack : **Django + MySQL**.
- Livrables méthode : ce brief comme entrée du **PRD**.

**Out (par défaut — rouvrir seulement via le PRD si besoin)**

- Emprunts, réservations, codes-barres, import massif, couvertures distantes, recommandations, multi-utilisateurs avancé, rôles et permissions fines, intégrations tierces, application mobile native.

## Vision

**Court terme** : MVP stable qui valide la chaîne **produit → implémentation** avec BMad. **Moyen terme (optionnel)** : enrichir les fiches (couverture, tags), filtres avancés, comptes multiples — seulement après le premier cycle apprentissage + PRD.
