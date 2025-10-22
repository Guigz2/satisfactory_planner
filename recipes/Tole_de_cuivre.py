
from core.recipe import Recipe
def get_recipe():
    return Recipe(name="Tôle de cuivre", machine="Constructeur", output_item="Tôle de cuivre", output_rate_per_min=10.0, inputs_per_min={"Lingot de cuivre": 20.0})
