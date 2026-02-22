"""
RoboCore AI — Build Guide API Routes
GET /api/build-guide              → all build steps ordered by step_number
GET /api/build-guide/<step_number> → single step
"""
from flask import Blueprint, jsonify
from models import db, BuildStep

build_bp = Blueprint("build", __name__)


@build_bp.get("/build-guide")
def list_steps():
    steps = BuildStep.query.order_by(BuildStep.step_number).all()
    return jsonify([s.to_dict() for s in steps])


@build_bp.get("/build-guide/<int:step_number>")
def get_step(step_number):
    step = BuildStep.query.filter_by(step_number=step_number).first_or_404()
    return jsonify(step.to_dict())
