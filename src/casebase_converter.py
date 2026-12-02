import cbrkit
def load_recipes(filename: str):
    cocktail_dict = cbrkit.loaders.xml(filename)
    recipes = cocktail_dict["recipe"]
    return recipes
