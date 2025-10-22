
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Barre de fer", machine="Constructeur", output_item="Barre de fer", output_rate_per_min=15.0, inputs_per_min={"Lingot de fer": 15.0})
