
from __future__ import annotations
from collections import defaultdict, deque
from typing import Dict, Tuple, List
from .recipe import RecipeDB, Recipe

def scale_inputs(recipe: Recipe, target_rate: float) -> Dict[str, float]:
    factor = target_rate / recipe.output_rate_per_min
    return {k: v * factor for k, v in recipe.inputs_per_min.items()}

def ceil_div(a: float, b: float) -> int:
    from math import ceil
    return int(ceil(a / b)) if b != 0 else 0

class Planner:
    def __init__(self, db: RecipeDB) -> None:
        self.db = db

    def expand_requirements(self, targets: Dict[str, float]) -> Tuple[Dict[str, float], Dict[str, float]]:
        need = defaultdict(float)
        for item, rate in targets.items():
            need[item] += rate

        raw = defaultdict(float)
        intermediates = defaultdict(float)

        q = deque(need.items())
        while q:
            item, rate = q.popleft()
            if rate <= 0:
                continue
            if not self.db.has(item):
                raw[item] += rate
                continue
            recipe = self.db.get(item)
            if recipe.is_raw:
                raw[item] += rate
                continue
            inputs = scale_inputs(recipe, rate)
            for in_item, in_rate in inputs.items():
                if self.db.has(in_item) and not self.db.get(in_item).is_raw:
                    intermediates[in_item] += in_rate
                q.append((in_item, in_rate))

        return dict(raw), dict(intermediates)

    def building_counts(self, targets: Dict[str, float]) -> Dict[str, Dict[str, float]]:
        per_recipe = {}
        per_machine = defaultdict(float)
        for item, rate in targets.items():
            if not self.db.has(item):
                continue
            r = self.db.get(item)
            buildings = rate / r.output_rate_per_min
            per_recipe[r.name] = buildings
            per_machine[r.machine] += buildings
        return per_recipe, dict(per_machine)

    def buildings_detailed(self, targets: Dict[str, float]) -> List[Dict[str, float]]:
        """Detailed rows including the machine type for each recipe target.

        Returns a list of rows with: recipe, produces, machine, target_rate, per_building_rate, buildings_exact, buildings_ceil_2dp

        """
        rows: List[Dict[str, float]] = []
        for item, rate in sorted(targets.items()):
            if not self.db.has(item):
                rows.append({
                    "recipe": f"(inconnu) {item}",
                    "produces": item,
                    "machine": "(N/A)",
                    "target_rate": rate,
                    "per_building_rate": 0.0,
                    "buildings_exact": 0.0,
                    "buildings_ceil_2dp": 0.0
                })
                continue
            r = self.db.get(item)
            exact = rate / r.output_rate_per_min if r.output_rate_per_min else 0.0
            ceil_2dp = (int(exact * 100 + (0 if exact*100 == int(exact*100) else 1))) / 100.0
            rows.append({
                "recipe": r.name,
                "produces": r.output_item,
                "machine": r.machine,
                "target_rate": rate,
                "per_building_rate": r.output_rate_per_min,
                "buildings_exact": exact,
                "buildings_ceil_2dp": ceil_2dp
            })
        return rows

    def required_rates_all(self, targets: Dict[str, float]) -> Dict[str, float]:
        """Return total required rates for *all* craftable items (targets + intermediates),
        excluding raw-only terminals."""
        raw, intermediates = self.expand_requirements(targets)
        totals = {}
        # Start with intermediates
        for k, v in intermediates.items():
            totals[k] = totals.get(k, 0.0) + v
        # Add targets themselves (some may also be in intermediates if compounded)
        for k, v in targets.items():
            if self.db.has(k) and not self.db.get(k).is_raw:
                totals[k] = totals.get(k, 0.0) + v
        return totals

    def building_counts_full(self, targets: Dict[str, float]):
        """Compute machine counts for *every* recipe needed (targets + intermediates).

        Returns:
          - per_recipe: {recipe_name: buildings_exact}
          - per_machine: {machine_type: total_buildings_exact}
        """
        totals = self.required_rates_all(targets)
        per_recipe = {}
        from collections import defaultdict
        per_machine = defaultdict(float)
        for item, rate in sorted(totals.items()):
            if not self.db.has(item):
                continue
            r = self.db.get(item)
            if r.is_raw:
                continue
            exact = rate / r.output_rate_per_min if r.output_rate_per_min else 0.0
            per_recipe[r.name] = per_recipe.get(r.name, 0.0) + exact
            per_machine[r.machine] += exact
        return per_recipe, dict(per_machine)

