
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Vis", machine="Constructeur", output_item="Vis", output_rate_per_min=40.0, inputs_per_min={"Barre de fer": 10.0})
