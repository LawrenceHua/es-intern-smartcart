# SmartCart — Shopper Intelligence App

A mobile-responsive web app for smarter grocery shopping: smart lists, nutrition scoring, recipe suggestions, and price tracking.

## Team: [Your Team Name]
| Name | Role | GitHub |
|------|------|--------|
| | Team Lead | |
| | Frontend | |
| | Backend/API | |
| | Frontend | |
| | Data/Integration | |

## What This Does
- Smart shopping lists (auto-categorize by aisle)
- Nutrition scoring for your cart
- AI recipe suggestions based on what you're buying
- Price tracking and deal alerts

## Tech Stack
- **Frontend:** HTML/CSS/JavaScript (mobile-first responsive)
- **Backend:** Python + FastAPI
- **Database:** SQLite
- **AI:** Claude API for recipe suggestions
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

## Project Structure
```
es-intern-smartcart/
├── app.py                  # FastAPI server
├── database/
│   ├── db.py               # SQLite database setup
│   └── models.py           # Data models
├── routes/
│   ├── lists.py            # Shopping list endpoints
│   ├── nutrition.py        # Nutrition scoring
│   └── recipes.py          # Recipe suggestions
├── static/
│   ├── index.html          # Main page
│   ├── style.css           # Mobile-first styles
│   └── script.js           # Frontend logic
├── data/
│   └── grocery_items.json  # Product database
├── tests/
│   └── test_api.py
├── requirements.txt
└── README.md
```
