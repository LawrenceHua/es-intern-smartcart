# SmartCart — Shopper Web Platform

Full shopper platform: inventory management, meal planning, receipt scanning, nutrition dashboard, and budget tracking. Mobile-first responsive web app.

## Team: [Your Team Name]
| Name | Role | GitHub |
|------|------|--------|
| | Team Lead | |
| | Frontend | |
| | Backend/API | |
| | Frontend | |
| | Data/Integration | |

## What This Does
- **Home inventory** — Track all your groceries with freshness countdown
- **Smart shopping lists** — Auto-categorize by aisle, avoid duplicate purchases
- **Meal planner** — Plan the week, auto-generate shopping list from recipes
- **Nutrition dashboard** — Weekly macro breakdown, balance score 0-100
- **Receipt scanner** — Upload receipt → OCR → auto-add items to inventory
- **Budget manager** — Set weekly budget, track spending, see waste savings
- **Waste tracker** — Log wasted items, monthly cost, reduction tips

## Baseline Code (from production platform)
- Shopper API routes (inventory, recipes, preferences, notifications, diet-check)
- `produce_enrichment.json` — Full produce knowledge base with nutrition
- `nutrition_database.py` — USDA nutrition data
- Customer inventory model (items with freshness scores, days remaining)

## Architecture
```
Mobile-First Web App
  ↓
FastAPI Backend
  /inventory  /lists  /meals  /nutrition  /receipts  /budget
  ↓
SQLite DB ←→ Claude API (recipes) ←→ GroceryBot (Team 3) embedded chat
```

## Tech Stack
- **Frontend:** HTML/CSS/JavaScript (mobile-first responsive)
- **Backend:** Python + FastAPI
- **Database:** SQLite
- **AI:** Claude API (recipe suggestions)
- **AI Tools:** GitHub Copilot, Cursor

## Quick Start
```bash
git clone https://github.com/LawrenceHua/es-intern-smartcart.git
cd es-intern-smartcart
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 app.py
# Open http://localhost:8000
```
