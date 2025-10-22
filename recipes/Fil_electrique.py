
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Fil électrique", machine="Constructeur", output_item="Fil électrique", output_rate_per_min=30.0, inputs_per_min={"Lingot de cuivre": 15.0})
