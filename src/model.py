from typing import TypedDict

class Ingredient (TypedDict, total=False):
    name: str
    quantity: float | None
    unit: str | None
    
class Cocktail(TypedDict, total=False):
    title: str
    ingredients: list[Ingredient]
    steps: list[str]
    
    
    
