#!/usr/bin/env python3
"""TaskFlow : un gestionnaire de tâches minimal en ligne de commande."""

taches = []


def ajouter_tache(titre):
    """Ajoute une tâche non terminée à la liste."""
    taches.append({"titre": titre, "terminee": False})


def lister_taches():
    """Affiche les tâches, numérotées à partir de 1."""
    for numero, tache in enumerate(taches, start=1):
        marque = "x" if tache["terminee"] else " "
        print(f"{numero}. [{marque}] {tache['titre']}")


if __name__ == "__main__":
    ajouter_tache("Écrire le chapitre 2")
    ajouter_tache("Relire le chapitre 1")
    lister_taches()
