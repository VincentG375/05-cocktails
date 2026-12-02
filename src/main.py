from collections.abc import Callable
import cbrkit
from casebase_converter import load_recipes

recipes = load_recipes("data/Cocktails.xml")
print(recipes)