import click
from app import create_app, db
from app.models import User, Event
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta

app = create_app()

@app.shell_context_processor
def shell():
    return {"db": db, "User": User, "Event": Event}

@app.cli.command("init-db")
def init_db():
    db.create_all()
    click.echo("Database initialized.")

@app.cli.command("create-admin")
@click.option("--email", prompt=True)
@click.option("--password", prompt=True, hide_input=True, confirmation_prompt=True)
@click.option("--name", default="Admin")
def create_admin(email, password, name):
    if User.query.filter_by(email=email).first():
        click.echo("User already exists.")
        return
    u = User(
        name=name,
        email=email.lower().strip(),
        password_hash=generate_password_hash(password),
        is_admin=True
    )
    db.session.add(u)
    db.session.commit()
    click.echo("Admin user created.")

@app.cli.command("seed")
def seed():
    if Event.query.count() > 0:
        click.echo("Events already exist; skipping.")
        return
    from random import randint
    base = datetime.utcnow()
    events = []
    for i in range(1, 6):
        events.append(Event(
            title=f"Tech Talk {i}",
            description="A session on modern development practices and tools.",
            date=base + timedelta(days=i*3),
            venue=f"Auditorium {i}",
            rules="Bring college ID. Maintain decorum.",
            fees=0
        ))
    for i in range(1, 4):
        events.append(Event(
            title=f"Workshop {i}: Intro to AI/ML",
            description="Hands-on workshop. Limited seats.",
            date=base + timedelta(days=i*5),
            venue=f"Lab {i}",
            rules="Register early. Bring laptop.",
            fees=100
        ))
    db.session.add_all(events)
    db.session.commit()
    click.echo("Seeded sample events.")
