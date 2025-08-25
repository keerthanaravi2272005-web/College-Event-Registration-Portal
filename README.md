# College Event Registration Portal (Flask)

A simple, production-ready starter for managing college events and registrations.

## Features
- Student signup/login; admin role
- Create/edit/delete events (Admin)
- Browse & register for events (Students)
- View "My Registrations"
- Admin dashboard with real-time counts & CSV export
- REST-style JSON endpoints for events/registrations
- SQLite by default; easily switch to MySQL/PostgreSQL
- Bootstrap UI, CSRF protection, password hashing

## Quickstart

```bash
# 1) Create and activate a virtual environment (recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Create the .env from example (edit as needed)
cp .env.example .env

# 4) Initialize the database & create an admin user
python manage.py init-db
python manage.py create-admin --email admin@example.com --password admin123 --name "Admin User"

# 5) (Optional) Load sample events
python manage.py seed

# 6) Run the server
flask --app app run --debug
# Visit: http://127.0.0.1:5000
```

## Default Roles
- **Admin**: can manage events and export participant lists.
- **Student**: can browse and register for events.

## Tech
- Python 3.9+
- Flask, SQLAlchemy, WTForms, Flask-WTF
- SQLite (dev); any SQLAlchemy-supported DB in prod
- Bootstrap 5 (CDN)

## Switching to MySQL/PostgreSQL
Set `DATABASE_URL` in `.env`, e.g.:
- SQLite: `sqlite:///app.db` (default)
- MySQL: `mysql+pymysql://user:pass@localhost:3306/college_events`
- PostgreSQL: `postgresql+psycopg2://user:pass@localhost:5432/college_events`

## API (JSON)
- `GET /api/events` — list events
- `GET /api/registrations/me` — my registrations (auth required)
- `GET /api/admin/registrations.csv` — CSV export (admin only)

## Security Notes
- Uses salted password hashing (werkzeug)
- CSRF protection via Flask-WTF
- Session cookies `HttpOnly` & `SameSite=Lax` by default
- Update `SECRET_KEY` in production!

## License
MIT
