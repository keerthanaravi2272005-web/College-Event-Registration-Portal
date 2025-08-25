from flask import Blueprint, jsonify, session
from ..models import Event, Registration

api_bp = Blueprint("api", __name__)

@api_bp.get("/events")
def events():
    events = Event.query.order_by(Event.date.asc()).all()
    return jsonify([{
        "id": e.id,
        "title": e.title,
        "description": e.description,
        "date": e.date.isoformat(),
        "venue": e.venue,
        "rules": e.rules,
        "fees": e.fees
    } for e in events])

@api_bp.get("/registrations/me")
def my_regs():
    uid = session.get("user_id")
    if not uid:
        return jsonify({"error": "unauthorized"}), 401
    regs = Registration.query.filter_by(user_id=uid).all()
    return jsonify([{
        "id": r.id,
        "event_id": r.event_id,
        "status": r.status,
        "created_at": r.created_at.isoformat()
    } for r in regs])
