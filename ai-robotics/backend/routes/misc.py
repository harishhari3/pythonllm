"""
RoboCore AI — Misc API Routes
GET  /api/stats          → homepage statistics
POST /api/contact        → submit contact form
POST /api/newsletter     → subscribe email
GET  /api/health         → health check
"""
import re
from flask import Blueprint, jsonify, request
from models import db, Part, Category, BuildStep, AIComponent, ContactMessage, NewsletterSub

misc_bp = Blueprint("misc", __name__)

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@misc_bp.get("/health")
def health():
    return jsonify({"status": "ok", "service": "RoboCore AI API"})


@misc_bp.get("/stats")
def stats():
    return jsonify({
        "total_parts":      Part.query.count(),
        "total_categories": Category.query.count(),
        "ai_models":        AIComponent.query.count(),
        "build_stages":     BuildStep.query.count(),
    })


@misc_bp.post("/contact")
def contact():
    data    = request.get_json(silent=True) or {}
    name    = (data.get("name")    or "").strip()
    email   = (data.get("email")   or "").strip()
    message = (data.get("message") or "").strip()

    errors = {}
    if not name:
        errors["name"] = "Name is required."
    if not email or not EMAIL_RE.match(email):
        errors["email"] = "A valid email address is required."
    if not message or len(message) < 10:
        errors["message"] = "Message must be at least 10 characters."

    if errors:
        return jsonify({"errors": errors}), 422

    msg = ContactMessage(name=name, email=email, message=message)
    db.session.add(msg)
    db.session.commit()

    return jsonify({"message": "Message received! We'll get back to you soon.", "id": msg.id}), 201


@misc_bp.post("/newsletter")
def newsletter():
    data  = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip().lower()

    if not email or not EMAIL_RE.match(email):
        return jsonify({"error": "A valid email address is required."}), 422

    # Check duplicate
    if NewsletterSub.query.filter_by(email=email).first():
        return jsonify({"message": "You are already subscribed!"}), 200

    sub = NewsletterSub(email=email)
    db.session.add(sub)
    db.session.commit()

    return jsonify({"message": "Subscribed successfully! Welcome to the RoboCore community.", "id": sub.id}), 201
