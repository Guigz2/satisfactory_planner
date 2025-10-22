
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Moteur", machine="Assembleur", output_item="Moteur", output_rate_per_min=5.0, inputs_per_min={"Rotor": 10.0, "Stator": 10.0})
