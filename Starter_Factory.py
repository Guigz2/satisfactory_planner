
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Starter_Factory
---------------
Donnez des objectifs de production (items/min) et obtenez :
- le nombre de bâtiments nécessaires par recette et par type de machine
- les débits en ressources brutes (minerais...)
- les flux intermédiaires

Exemples d'utilisation :
    python Starter_Factory.py --all 30
    python Starter_Factory.py --targets "Moteur=10,Plaque de fer=60"
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from typing import Dict

from core.load_db import load_default_db
from core.planner import Planner

def parse_targets(arg: str) -> Dict[str, float]:
    targets = {}
    if not arg:
        return targets
    for pair in arg.split(','):
        if not pair.strip():
            continue
        k, v = pair.split('=')
        targets[k.strip()] = float(v.strip())
    return targets

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--all', type=float, default=None, help='Fixe le même objectif (items/min) pour toutes les recettes demandées')
    parser.add_argument('--targets', type=str, default="", help='Liste: Produit=Débit,Produit=Débit (items/min)')
    args = parser.parse_args()

    db = load_default_db()
    planner = Planner(db)

    targets: Dict[str, float] = {}
    if args.all is not None:
        # Toutes les sorties "utiles" (non matières 1res et non lingots)
        for item in db.items():
            r = db.get(item)
            if r.is_raw: 
                continue
            if r.output_item.startswith("Lingot"):
                continue
            targets[r.output_item] = float(args.all)
    else:
        targets = parse_targets(args.targets)

    if not targets:
        print('Aucun objectif fourni. Exemple: --all 30  ou  --targets "Moteur=5,Plaque de fer=60"')
        return

    raw, inter = planner.expand_requirements(targets)
    per_recipe, per_machine = planner.building_counts(targets)
    detailed = planner.buildings_detailed(targets)

    print("\n=== OBJECTIFS (items/min) ===")
    for k, v in sorted(targets.items()):
        print(f"- {k}: {v:.3f}/min")

    print("\n=== BÂTIMENTS NÉCESSAIRES (par recette) ===")
    for row in detailed:
        print(f"- {row['recipe']}  | Machine: {row['machine']}  | Cible: {row['target_rate']:.2f}/min  | Par machine: {row['per_building_rate']:.2f}/min  | Machines: {row['buildings_exact']:.2f} (~{row['buildings_ceil_2dp']:.2f})")

    print("\n=== BÂTIMENTS NÉCESSAIRES (par type) ===")
    for m, cnt in sorted(per_machine.items()):
        print(f"- {m}: {cnt:.2f} au total")
    # Full plan machine counts (targets + intermediates)
    per_recipe_full, per_machine_full = planner.building_counts_full(targets)

    print("\n=== BÂTIMENTS NÉCESSAIRES (PLAN COMPLET : objectifs + intermédiaires) ===")
    for rname, cnt in sorted(per_recipe_full.items()):
        print(f"- {rname}: {cnt:.2f} machine(s)")
    print("\n--- Totaux par type (plan complet) ---")
    for m, cnt in sorted(per_machine_full.items()):
        print(f"- {m}: {cnt:.2f} au total")


    print("\n=== FLUX INTERMÉDIAIRES (items/min) ===")
    for k, v in sorted(inter.items()):
        print(f"- {k}: {v:.3f}/min")

    print("\n=== RESSOURCES BRUTES REQUISES (items/min) ===")
    for k, v in sorted(raw.items()):
        print(f"- {k}: {v:.3f}/min")

if __name__ == '__main__':
    main()
