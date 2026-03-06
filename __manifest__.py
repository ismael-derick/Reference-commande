# *- coding: utf-8 -*-

{
    "name": "Ref Commande",
    "version": "1.0.0",
    "summary": "Ajoute ref_commande dans les lignes de vente et d'achat, avec propagation.",
    "category": "Sales",
    "description": """
        Ce module ajoute un champ «ref_commande» aux lignes de commande client et d'achat.
        La valeur «ref_commande» est propagée aux mouvements de stock et aux lignes de facture créées à partir de ces commandes.
        De plus, la valeur «ref_commande » est affichée dans les rapports correspondants pour un meilleur suivi et une meilleure référence.
    """,
    "depends": [
        "sale_management",
        "purchase",
        "stock",
        "account",
        "portal",
        "sale_stock",
    ],
    "data": [
        "views/views.xml",
        "report/templates.xml",
    ],
    "installable": True,
    "application": True,
    "sequence": 5,
    "author": "ismael",
    "license": "LGPL-3",
}