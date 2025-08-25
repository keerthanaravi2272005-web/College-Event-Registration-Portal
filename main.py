from flask import Blueprint, render_template, session, redirect, url_for, flash, request
from ..extensions import db
from ..models import Event, Registration, User
from ..forms import SignupForm, LoginForm
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

main_bp = Blueprint("main", __name__)

def current_user():
    uid = session.get("user_id")
    if not uid:
        return None
    return User.query.get(uid)

@main_bp.app_context_processor
def inject_user():
    return {"current_user": current_user()}

@main_bp.route("/")
def index():
    events = Event.query.order_by(Event.date.asc()).all()
    return render_template("index.html", events=events)

@main_bp.route("/register/<int:event_id>", methods=["POST"])
def register_event(event_id):
    user = current_user()
    if not user:
        flash("Please log in to register.", "warning")
        return redirect(url_for("main.index"))
    event = Event.query.get_or_404(event_id)
    exists = Registration.query.filter_by(user_id=user.id, event_id=event.id).first()
    if exists:
        flash("You are already registered for this event.", "info")
        return redirect(url_for("main.index"))
    reg = Registration(user_id=user.id, event_id=event.id)
    db.session.add(reg)
    db.session.commit()
    flash("Registration successful!", "success")
    return redirect(url_for("main.index"))

@main_bp.route("/me")
def me():
    user = current_user()
    if not user:
        return redirect(url_for("auth.login"))
    regs = Registration.query.filter_by(user_id=user.id).all()
    return render_template("me.html", registrations=regs)

@main_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if current_user():
        return redirect(url_for("main.index"))
    form = SignupForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data.lower().strip()).first():
            flash("Email already registered.", "danger")
            return redirect(url_for("main.signup"))
        u = User(
            name=form.name.data.strip(),
            email=form.email.data.lower().strip(),
            password_hash=generate_password_hash(form.password.data),
            is_admin=False
        )
        db.session.add(u)
        db.session.commit()
        flash("Account created. Please log in.", "success")
        return redirect(url_for("auth.login"))
    return render_template("signup.html", form=form)
