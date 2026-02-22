"""
RoboCore AI — Parts API Routes
GET /api/parts          → list (query: cat, search, page, limit, featured)
GET /api/parts/<id>     → single part
"""
from flask import Blueprint, jsonify, request
from sqlalchemy import or_
from models import db, Part

parts_bp = Blueprint("parts", __name__)


@parts_bp.get("/parts")
def list_parts():
    query = Part.query

    cat      = request.args.get("cat",      "").strip().lower()
    search   = request.args.get("search",   "").strip()
    featured = request.args.get("featured", "").lower()

    # Safe integer parsing — return 400 on bad input
    try:
        page  = max(int(request.args.get("page",  1)),  1)
        limit = min(int(request.args.get("limit", 20)), 100)
    except ValueError:
        return jsonify({"error": "'page' and 'limit' must be integers."}), 400

    if cat:
        query = query.filter(Part.category == cat)
    if search:
        like  = f"%{search}%"
        query = query.filter(
            or_(
                Part.name.ilike(like),
                Part.description.ilike(like),
            )
        )
    if featured in ("true", "1", "yes"):
        query = query.filter(Part.featured.is_(True))

    total = query.count()
    items = query.offset((page - 1) * limit).limit(limit).all()

    return jsonify({
        "total": total,
        "page":  page,
        "limit": limit,
        "pages": (total + limit - 1) // limit,
        "data":  [p.to_dict() for p in items],
    })


@parts_bp.get("/parts/<int:part_id>")
def get_part(part_id):
    part = db.get_or_404(Part, part_id)
    return jsonify(part.to_dict())
