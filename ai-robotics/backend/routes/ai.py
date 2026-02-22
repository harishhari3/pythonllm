"""
RoboCore AI — AI Components API Routes
GET /api/ai-components           → all AI components (query: type)
GET /api/ai-components/<id>      → single AI component
"""
from flask import Blueprint, jsonify, request
from models import db, AIComponent

ai_bp = Blueprint("ai", __name__)


@ai_bp.get("/ai-components")
def list_ai():
    query   = AIComponent.query
    ai_type = request.args.get("type", "").strip().lower()
    if ai_type:
        query = query.filter(AIComponent.type == ai_type)

    items = query.order_by(AIComponent.power_level.desc()).all()
    return jsonify([a.to_dict() for a in items])


@ai_bp.get("/ai-components/<int:ai_id>")
def get_ai(ai_id):
    item = db.get_or_404(AIComponent, ai_id)
    return jsonify(item.to_dict())
