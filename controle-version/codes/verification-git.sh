#!/usr/bin/env bash
# verification-git.sh : vérifie l'environnement Git minimal du projet TaskFlow.
# Code de retour : 0 si tout est correct, 1 sinon.

statut=0

if command -v git >/dev/null 2>&1; then
  echo "[OK]     Git est installé : $(git --version)"
else
  echo "[ERREUR] Git n'est pas installé (commande introuvable)."
  exit 1
fi

for cle in user.name user.email init.defaultBranch; do
  valeur=$(git config --get "$cle")
  if [ -n "$valeur" ]; then
    echo "[OK]     $cle = $valeur"
  else
    echo "[ERREUR] $cle n'est pas défini."
    statut=1
  fi
done

exit "$statut"
