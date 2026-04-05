"""
Nutrition Scoring

TODO: Calculate a nutrition score for a shopping list.

Scoring idea:
- 5+ fruits/veggies = +20 points
- Has protein source = +15 points
- Has whole grains = +10 points
- Has dairy = +10 points
- Balance across categories = +20 points
- Too many snacks/sweets = -10 points
- Base score: 25 points
"""

NUTRITION_DATA = {
    "apple": {"calories": 95, "fiber": 4, "sugar": 19, "protein": 0.5, "category": "fruit"},
    "banana": {"calories": 105, "fiber": 3, "sugar": 14, "protein": 1.3, "category": "fruit"},
    "chicken": {"calories": 165, "fiber": 0, "sugar": 0, "protein": 31, "category": "protein"},
    "broccoli": {"calories": 55, "fiber": 5, "sugar": 2, "protein": 4, "category": "vegetable"},
    "rice": {"calories": 206, "fiber": 1, "sugar": 0, "protein": 4, "category": "grain"},
    "milk": {"calories": 149, "fiber": 0, "sugar": 12, "protein": 8, "category": "dairy"},
}


def calculate_score(items: list[str]) -> dict:
    """TODO: Calculate nutrition score for a list of items."""
    return {"score": 0, "grade": "?", "suggestions": []}
