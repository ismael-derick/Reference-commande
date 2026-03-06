# Ref Commande

## Description
Ce module Odoo ajoute un champ personnalisé «ref_commande» aux lignes de commandes client et d'achat. La valeur de ce champ est propagée automatiquement aux mouvements de stock et aux lignes de facture générées à partir de ces commandes. Elle est également affichée dans les rapports pour faciliter le suivi et la référence.

## Fonctionnalités
- Ajout du champ «ref_commande» aux lignes de vente et d'achat
- Propagation automatique vers les mouvements de stock et factures
- Affichage dans les rapports pour un meilleur suivi

## Installation
- Placez ce module dans le dossier `addons` de votre installation Odoo.
- Mettez à jour la liste des applications et installez depuis le menu Applications.

## Dépendances
- `sale_management`
- `purchase`
- `stock`
- `account`
- `portal`
- `sale_stock`

## Fichiers
- `views/views.xml` : Vues personnalisées pour les champs
- `report/templates.xml` : Templates de rapports modifiés

## Version
1.0.0

## Licence
LGPL-3

## Auteur
ismael