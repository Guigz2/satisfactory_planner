
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Cadre modulaire", machine="Assembleur", output_item="Cadre modulaire", output_rate_per_min=2.0, inputs_per_min={"Plaque de fer renforcée": 3.0, "Barre de fer": 12.0})
