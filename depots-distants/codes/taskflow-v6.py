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


def terminer_tache(numero):
    """Marque comme terminée la tâche portant ce numéro (à partir de 1)."""
    taches[numero - 1]["terminee"] = True


def supprimer_tache(numero):
    """Supprime la tâche portant ce numéro (à partir de 1)."""
    del taches[numero - 1]


def renommer_tache(numero, nouveau_titre):
    """Change le titre de la tâche portant ce numéro (à partir de 1)."""
    taches[numero - 1]["titre"] = nouveau_titre


def compter_taches():
    """Renvoie le nombre de tâches."""
    return len(taches)


def compter_terminees():
    """Renvoie le nombre de tâches terminées."""
    return sum(1 for tache in taches if tache["terminee"])


def afficher_aide():
    """Affiche les commandes disponibles."""
    print("Commandes : ajouter, lister, terminer, supprimer")


def trier_par_etat():
    """Trie les tâches : les non terminées d'abord."""
    taches.sort(key=lambda tache: tache["terminee"])


if __name__ == "__main__":
    afficher_aide()
    ajouter_tache("Écrire le chapitre 2")
    ajouter_tache("Relire le chapitre 1")
    terminer_tache(1)
    supprimer_tache(2)
    trier_par_etat()
    lister_taches()
    print(f"Total : {compter_taches()} tâche(s)")
    print(f"Terminées : {compter_terminees()}")
