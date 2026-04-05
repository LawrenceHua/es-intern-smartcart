"""
Recipe Suggestions using Claude API

TODO: Send shopping list items to Claude and get recipe ideas.
"""

import os
from dotenv import load_dotenv

load_dotenv()


def suggest_recipes(items: list[str], num_recipes: int = 3) -> list[dict]:
    """
    TODO: Use Claude API to suggest recipes.

    Prompt idea:
    "Given these grocery items: {items}, suggest {num_recipes} easy recipes.
     For each recipe, include: name, ingredients, steps, prep time, difficulty."
    """
    return []
