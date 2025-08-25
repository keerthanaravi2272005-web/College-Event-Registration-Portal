from flask import Blueprint, render_template, redirect, url_for, flash, request, session, send_file, Response
from ..forms import EventForm
from ..models import Event, Registration, User
from ..extensions import db
from io import StringIO
import csv

admin_bp = Blueprint("admin", __name__)

def require_admin():
    return session.get("is_admin", False)

@admin_bp.before_request
def check_admin():
    if not require_admin() and request.endpoint and request.endpoint.startswith("admin."):
        return redirect(url_for("auth.login"))

@admin_bp.route("/")
def dashboard():
    events = Event.query.order_by(Event.date.desc()).all()
    total_users = User.query.count()
    total_regs = Registration.query.count()
    return render_template("admin/dashboard.html", events=events, total_users=total_users, total_regs=total_regs)

@admin_bp.route("/events/new", methods=["GET", "POST"])
def new_event():
    form = EventForm()
    if form.validate_on_submit():
        e = Event(
            title=form.title.data,
            description=form.description.data,
            date=form.date.data,
            venue=form.venue.data,
            rules=form.rules.data,
            fees=form.fees.data or 0
        )
        db.session.add(e)
        db.session.commit()
        flash("Event created.", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/event_form.html", form=form, mode="new")

@admin_bp.route("/events/<int:event_id>/edit", methods=["GET", "POST"])
def edit_event(event_id):
    e = Event.query.get_or_404(event_id)
    form = EventForm(obj=e)
    if form.validate_on_submit():
        form.populate_obj(e)
        db.session.commit()
        flash("Event updated.", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("admin/event_form.html", form=form, mode="edit", event=e)

@admin_bp.route("/events/<int:event_id>/delete", methods=["POST"])
def delete_event(event_id):
    e = Event.query.get_or_404(event_id)
    db.session.delete(e)
    db.session.commit()
    flash("Event deleted.", "info")
    return redirect(url_for("admin.dashboard"))

@admin_bp.route("/registrations/export.csv")
def export_registrations():
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Registration ID", "Event", "Student Name", "Student Email", "Status", "Registered At"])
    regs = Registration.query.all()
    for r in regs:
        writer.writerow([
            r.id,
            r.event.title if r.event else "",
            r.user.name if r.user else "",
            r.user.email if r.user else "",
            r.status,
            r.created_at.isoformat()
        ])
    resp = Response(output.getvalue(), mimetype="text/csv")
    resp.headers["Content-Disposition"] = "attachment; filename=registrations.csv"
    return resp
