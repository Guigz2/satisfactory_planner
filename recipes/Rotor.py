
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Rotor", machine="Assembleur", output_item="Rotor", output_rate_per_min=4.0, inputs_per_min={"Barre de fer": 20.0, "Vis": 100.0})
