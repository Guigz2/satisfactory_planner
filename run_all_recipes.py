#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_all_recipes.py
------------------
Lance Starter_Factory.py avec toutes les recettes configurées
Solution alternative qui évite les problèmes d'encodage PowerShell/Batch
"""

import subprocess
import sys
from pathlib import Path

def main():
    print("🏭 Démarrage du planificateur Satisfactory avec toutes les recettes...")
    print()
    
    # Valeur cible (items/min) pour chaque recette
    TARGET_RATE = 30
    
    # Construction des targets avec les noms exacts des recettes
    targets = [
        f"Fil électrique={TARGET_RATE}",
        f"Câble={TARGET_RATE}",
        f"Tôle de cuivre={TARGET_RATE}",
        f"Béton={TARGET_RATE}", 
        f"Plaque de fer={TARGET_RATE}",
        f"Vis={TARGET_RATE}",
        f"Barre de fer={TARGET_RATE}",
        f"Tuyau en acier={TARGET_RATE}",
        f"Poutre en acier={TARGET_RATE}",
        "Cadre modulaire=10",
        "Plaque de fer renforcée=20", 
        "Rotor=20",
        "Poutre en béton armé=10",
        "Moteur=10",
        "Stator=10"
    ]
    
    targets_string = ",".join(targets)
    
    # Affiche la commande pour vérification
    print("🔧 Exécution de :")
    print(f"python Starter_Factory.py --targets \"{targets_string}\"")
    print("─" * 60)
    print()
    
    # Exécute la commande
    try:
        result = subprocess.run([
            sys.executable, "Starter_Factory.py", 
            "--targets", targets_string
        ], 
        encoding='utf-8',
        check=True
        )
        
        print()
        print("─" * 60)
        print("✅ Exécution terminée avec succès.")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Erreur lors de l'exécution: {e}")
        return 1
    except FileNotFoundError:
        print("❌ Erreur: Starter_Factory.py non trouvé dans le répertoire courant")
        return 1
    
    input("\n📋 Appuyez sur Entrée pour continuer...")
    return 0

if __name__ == "__main__":
    exit(main())