#!/bin/bash
# ===============================================================
# Script : run_all_recipes.sh
# Objectif : lancer Starter_Factory.py avec toutes les recettes
# Exemple d'utilisation :
#   chmod +x run_all_recipes.sh
#   ./run_all_recipes.sh
# ===============================================================

# Valeur cible (items/min) pour chaque recette
TARGET_RATE=30

# Commande Python à exécuter
CMD="python Starter_Factory.py --targets \\
\"Fil électrique=${TARGET_RATE},\
Câble=${TARGET_RATE},\
Tôle de cuivre=${TARGET_RATE},\
Béton=${TARGET_RATE},\
Plaque de fer=${TARGET_RATE},\
Vis=${TARGET_RATE},\
Barre de fer=${TARGET_RATE},\
Tuyau en acier=${TARGET_RATE},\
Poutre en acier=${TARGET_RATE},\
Cadre modulaire=10,\
Plaque de fer renforcée=20,\
Rotor=20,\
Poutre en béton armé=10,\
Moteur=10,\
Stator=10\""

# Affiche la commande pour vérification
echo "Exécution de :"
echo "$CMD"
echo "------------------------------------------------------------"

# Exécute la commande
eval $CMD
