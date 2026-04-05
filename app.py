"""
SmartCart - Shopper Intelligence App

TODO: Build out the API and serve the frontend.
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI(title="SmartCart - Shopper Intelligence")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def home():
    with open("static/index.html") as f:
        return f.read()


# --- Shopping List Endpoints ---

@app.post("/api/lists")
async def create_list(name: str = "My Grocery List"):
    """TODO: Create a new shopping list."""
    return {"id": 1, "name": name, "items": []}


@app.post("/api/lists/{list_id}/items")
async def add_item(list_id: int, item_name: str, quantity: int = 1):
    """
    TODO: Add item to shopping list.
    Auto-categorize by aisle (produce, dairy, meat, bakery, etc.)
    """
    return {"status": "not implemented"}


@app.get("/api/lists/{list_id}")
async def get_list(list_id: int):
    """TODO: Get shopping list with items grouped by aisle."""
    return {"id": list_id, "items": [], "grouped_by_aisle": {}}


# --- Nutrition Endpoints ---

@app.get("/api/nutrition/{list_id}")
async def get_nutrition_score(list_id: int):
    """
    TODO: Calculate nutrition score for a shopping list.
    Score 1-100 based on balance of fruits, veggies, protein, grains, etc.
    """
    return {"score": 0, "breakdown": {}, "suggestions": []}


# --- Recipe Endpoints ---

@app.post("/api/recipes/suggest")
async def suggest_recipes(items: list[str] = []):
    """
    TODO: Use Claude API to suggest recipes based on shopping list items.
    """
    return {"recipes": ["Not implemented yet"]}


@app.get("/api/health")
async def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
