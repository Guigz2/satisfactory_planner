
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Câble", machine="Constructeur", output_item="Câble", output_rate_per_min=30.0, inputs_per_min={"Fil électrique": 60.0})
