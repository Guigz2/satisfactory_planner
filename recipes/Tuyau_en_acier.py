
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Tuyau en acier", machine="Constructeur", output_item="Tuyau en acier", output_rate_per_min=20.0, inputs_per_min={"Lingot d'acier": 30.0})
