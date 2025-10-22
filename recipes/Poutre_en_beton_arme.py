
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Poutre en béton armé", machine="Assembleur", output_item="Poutre en béton armé", output_rate_per_min=6.0, inputs_per_min={"Poutre en acier": 24.0, "Béton": 30.0})
