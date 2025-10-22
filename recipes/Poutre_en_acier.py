
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Poutre en acier", machine="Constructeur", output_item="Poutre en acier", output_rate_per_min=15.0, inputs_per_min={"Lingot d'acier": 60.0})
