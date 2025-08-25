from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from ..forms import LoginForm
from ..models import User
from werkzeug.security import check_password_hash

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("main.index"))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower().strip()).first()
        if not user or not check_password_hash(user.password_hash, form.password.data):
            flash("Invalid credentials", "danger")
            return redirect(url_for("auth.login"))
        session["user_id"] = user.id
        session["is_admin"] = bool(user.is_admin)
        flash("Welcome back!", "success")
        return redirect(url_for("main.index"))
    return render_template("login.html", form=form)

@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Logged out.", "info")
    return redirect(url_for("main.index"))
