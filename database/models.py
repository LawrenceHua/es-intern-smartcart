"""
Data models for SmartCart.
TODO: Define your data models here.
"""

# Aisle categories for auto-categorization
AISLE_MAP = {
    "apple": "Produce", "banana": "Produce", "lettuce": "Produce",
    "tomato": "Produce", "carrot": "Produce", "broccoli": "Produce",
    "milk": "Dairy", "cheese": "Dairy", "yogurt": "Dairy", "butter": "Dairy",
    "chicken": "Meat", "beef": "Meat", "salmon": "Seafood", "shrimp": "Seafood",
    "bread": "Bakery", "bagel": "Bakery", "muffin": "Bakery",
    "rice": "Grains", "pasta": "Grains", "cereal": "Grains",
    "chips": "Snacks", "cookies": "Snacks", "crackers": "Snacks",
    "water": "Beverages", "juice": "Beverages", "soda": "Beverages",
}


def categorize_item(item_name: str) -> str:
    """
    TODO: Auto-categorize a grocery item into an aisle.
    Start with the AISLE_MAP above, then add fuzzy matching.
    """
    return AISLE_MAP.get(item_name.lower(), "Other")
