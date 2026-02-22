"""
RoboCore AI — Categories API Routes
GET /api/categories    → all categories with part counts
GET /api/categories/<slug> → single category
"""
from flask import Blueprint, jsonify
from models import db, Category

categories_bp = Blueprint("categories", __name__)


@categories_bp.get("/categories")
def list_categories():
    cats = Category.query.all()
    return jsonify([c.to_dict() for c in cats])


@categories_bp.get("/categories/<slug>")
def get_category(slug):
    cat = Category.query.filter_by(slug=slug).first_or_404()
    return jsonify(cat.to_dict())
