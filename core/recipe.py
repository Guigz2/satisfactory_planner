
from dataclasses import dataclass, field
from typing import Dict, List

@dataclass(frozen=True)
class Recipe:
    name: str
    machine: str
    output_item: str
    output_rate_per_min: float  # items/min at 100% clock
    inputs_per_min: Dict[str, float]  # item -> items/min at 100% clock
    # Mark raw resources (ores) so we stop expanding when we reach them.
    is_raw: bool = False

class RecipeDB:
    def __init__(self) -> None:
        self._by_output: Dict[str, Recipe] = {}

    def add(self, recipe: Recipe) -> None:
        self._by_output[recipe.output_item] = recipe

    def get(self, output_item: str) -> Recipe:
        return self._by_output[output_item]

    def has(self, output_item: str) -> bool:
        return output_item in self._by_output

    def items(self) -> List[str]:
        return list(self._by_output.keys())
