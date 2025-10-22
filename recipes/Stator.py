
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Stator", machine="Assembleur", output_item="Stator", output_rate_per_min=5.0, inputs_per_min={"Tuyau en acier": 15.0, "Fil électrique": 40.0})
