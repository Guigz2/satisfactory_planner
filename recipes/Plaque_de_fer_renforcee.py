
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Plaque de fer renforcée", machine="Assembleur", output_item="Plaque de fer renforcée", output_rate_per_min=5.0, inputs_per_min={"Plaque de fer": 30.0, "Vis": 60.0})
