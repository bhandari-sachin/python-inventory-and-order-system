# Mini Amazon (Console + PostgreSQL + SQLAlchemy ORM)

## Setup
1) Create DB:
   createdb mini_amazon

2) Create .env:
   copy .env.example -> .env and edit DATABASE_URL if needed

3) Install:
   pip install -r requirements.txt

4) Run:
   python main.py

Notes:
- Tables are created automatically on first run.
- First registered user becomes admin.
