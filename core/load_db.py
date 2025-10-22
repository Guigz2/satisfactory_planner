
from .recipe import Recipe, RecipeDB

def load_default_db() -> RecipeDB:
    db = RecipeDB()

    # RAW resources (treated as terminal requirements)
    db.add(Recipe(name="Iron Ore (raw)", machine="Miner", output_item="Minerai de fer", output_rate_per_min=60.0, inputs_per_min={}, is_raw=True))
    db.add(Recipe(name="Copper Ore (raw)", machine="Miner", output_item="Minerai de cuivre", output_rate_per_min=60.0, inputs_per_min={}, is_raw=True))
    db.add(Recipe(name="Limestone (raw)", machine="Miner", output_item="Calcaire", output_rate_per_min=60.0, inputs_per_min={}, is_raw=True))
    db.add(Recipe(name="Coal (raw)", machine="Miner", output_item="Charbon", output_rate_per_min=60.0, inputs_per_min={}, is_raw=True))

    # Smelting / Foundry basics (default recipes)
    db.add(Recipe(name="Lingot de fer", machine="Fonderie simple", output_item="Lingot de fer", output_rate_per_min=30.0, inputs_per_min={"Minerai de fer": 30.0}))
    db.add(Recipe(name="Lingot de cuivre", machine="Fonderie simple", output_item="Lingot de cuivre", output_rate_per_min=30.0, inputs_per_min={"Minerai de cuivre": 30.0}))
    db.add(Recipe(name="Lingot d'acier", machine="Fonderie", output_item="Lingot d'acier", output_rate_per_min=45.0, inputs_per_min={"Minerai de fer": 45.0, "Charbon": 45.0}))

    # === The requested recipes (default, no alternates) ===
    # Fil électrique (Wire): 30/min from 15 copper ingots (Constructor)
    db.add(Recipe(name="Fil électrique", machine="Constructeur", output_item="Fil électrique", output_rate_per_min=30.0, inputs_per_min={"Lingot de cuivre": 15.0}))

    # Câble (Cable): 30/min from 60 wire (Constructor)
    db.add(Recipe(name="Câble", machine="Constructeur", output_item="Câble", output_rate_per_min=30.0, inputs_per_min={"Fil électrique": 60.0}))

    # Tôle de cuivre (Copper Sheet): 10/min from 20 copper ingots (Constructor)
    db.add(Recipe(name="Tôle de cuivre", machine="Constructeur", output_item="Tôle de cuivre", output_rate_per_min=10.0, inputs_per_min={"Lingot de cuivre": 20.0}))

    # Béton (Concrete): 15/min from 45 Limestone (Constructor)
    db.add(Recipe(name="Béton", machine="Constructeur", output_item="Béton", output_rate_per_min=15.0, inputs_per_min={"Calcaire": 45.0}))

    # Plaque de fer (Iron Plate): 20/min from 30 Iron Ingots (Constructor)
    db.add(Recipe(name="Plaque de fer", machine="Constructeur", output_item="Plaque de fer", output_rate_per_min=20.0, inputs_per_min={"Lingot de fer": 30.0}))

    # Vis (Screw): 40/min from 10 Iron Rods (Constructor)
    db.add(Recipe(name="Vis", machine="Constructeur", output_item="Vis", output_rate_per_min=40.0, inputs_per_min={"Barre de fer": 10.0}))

    # Barre de fer (Iron Rod): 15/min from 15 Iron Ingots (Constructor)
    db.add(Recipe(name="Barre de fer", machine="Constructeur", output_item="Barre de fer", output_rate_per_min=15.0, inputs_per_min={"Lingot de fer": 15.0}))

    # Tuyau en Acier (Steel Pipe): 20/min from 30 Steel Ingots (Constructor)
    db.add(Recipe(name="Tuyau en acier", machine="Constructeur", output_item="Tuyau en acier", output_rate_per_min=20.0, inputs_per_min={"Lingot d'acier": 30.0}))

    # Poutre en Acier (Steel Beam): 15/min from 60 Steel Ingots (Constructor)
    db.add(Recipe(name="Poutre en acier", machine="Constructeur", output_item="Poutre en acier", output_rate_per_min=15.0, inputs_per_min={"Lingot d'acier": 60.0}))

    # Cadre Modulaire (Modular Frame): 2/min from 3 Reinforced Iron Plate + 12 Iron Rod (Assembler, 60s)
    db.add(Recipe(name="Cadre modulaire", machine="Assembleur", output_item="Cadre modulaire", output_rate_per_min=2.0, inputs_per_min={"Plaque de fer renforcée": 3.0, "Barre de fer": 12.0}))

    # Plaque de fer renforcée (Reinforced Iron Plate): 5/min from 30 Iron Plate + 60 Screws (Assembler, 12s)
    db.add(Recipe(name="Plaque de fer renforcée", machine="Assembleur", output_item="Plaque de fer renforcée", output_rate_per_min=5.0, inputs_per_min={"Plaque de fer": 30.0, "Vis": 60.0}))

    # Rotor: 4/min from 20 Iron Rod + 100 Screws (Assembler, 15s)
    db.add(Recipe(name="Rotor", machine="Assembleur", output_item="Rotor", output_rate_per_min=4.0, inputs_per_min={"Barre de fer": 20.0, "Vis": 100.0}))

    # Poutre en béton armé (Encased Industrial Beam): 6/min from 24 Steel Beam + 30 Concrete (Assembler, 10s)
    db.add(Recipe(name="Poutre en béton armé", machine="Assembleur", output_item="Poutre en béton armé", output_rate_per_min=6.0, inputs_per_min={"Poutre en acier": 24.0, "Béton": 30.0}))

    # Stator: 5/min from 15 Steel Pipe + 40 Wire (Assembler, 12s)
    db.add(Recipe(name="Stator", machine="Assembleur", output_item="Stator", output_rate_per_min=5.0, inputs_per_min={"Tuyau en acier": 15.0, "Fil électrique": 40.0}))

    # Moteur (Motor): 5/min from 10 Rotor + 10 Stator (Assembler, 12s)
    db.add(Recipe(name="Moteur", machine="Assembleur", output_item="Moteur", output_rate_per_min=5.0, inputs_per_min={"Rotor": 10.0, "Stator": 10.0}))

    return db
