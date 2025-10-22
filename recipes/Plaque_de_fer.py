
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Plaque de fer", machine="Constructeur", output_item="Plaque de fer", output_rate_per_min=20.0, inputs_per_min={"Lingot de fer": 30.0})
