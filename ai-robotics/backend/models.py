"""
RoboCore AI — SQLAlchemy Data Models
"""
import json
from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# ── Helper: store lists/dicts as JSON text ──────────────────────────────────
class JSONField(db.TypeDecorator):
    impl = db.Text
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is None:
            return "[]"
        return json.dumps(value)

    def process_result_value(self, value, dialect):
        if value is None:
            return []
        try:
            return json.loads(value)
        except Exception:
            return []


# ── Models ──────────────────────────────────────────────────────────────────

class Category(db.Model):
    __tablename__ = "categories"

    id          = db.Column(db.Integer, primary_key=True)
    slug        = db.Column(db.String(64), unique=True, nullable=False)
    name        = db.Column(db.String(128), nullable=False)
    icon        = db.Column(db.String(8),  default="📦")
    color       = db.Column(db.String(32), default="blue")
    description = db.Column(db.Text,       default="")

    parts = db.relationship("Part", backref="category_ref", lazy=True)

    def to_dict(self):
        return {
            "id":          self.id,
            "slug":        self.slug,
            "name":        self.name,
            "icon":        self.icon,
            "color":       self.color,
            "description": self.description,
            "part_count":  len(self.parts),
        }


class Part(db.Model):
    __tablename__ = "parts"

    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(200), nullable=False)
    category    = db.Column(db.String(64),  db.ForeignKey("categories.slug"), nullable=False)
    description = db.Column(db.Text,       default="")
    emoji       = db.Column(db.String(8),  default="🔧")
    specs       = db.Column(JSONField,     default=list)   # list of {label, value}
    tags        = db.Column(JSONField,     default=list)   # list of strings
    featured    = db.Column(db.Boolean,   default=False)
    price_range = db.Column(db.String(64), default="")
    difficulty  = db.Column(db.String(32), default="Intermediate")  # Beginner / Intermediate / Advanced

    def to_dict(self):
        return {
            "id":          self.id,
            "name":        self.name,
            "category":    self.category,
            "description": self.description,
            "emoji":       self.emoji,
            "specs":       self.specs,
            "tags":        self.tags,
            "featured":    self.featured,
            "price_range": self.price_range,
            "difficulty":  self.difficulty,
        }


class BuildStep(db.Model):
    __tablename__ = "build_steps"

    id          = db.Column(db.Integer, primary_key=True)
    step_number = db.Column(db.Integer, unique=True, nullable=False)
    title       = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text,        default="")
    duration    = db.Column(db.String(64),  default="")
    difficulty  = db.Column(db.String(32),  default="Intermediate")
    emoji       = db.Column(db.String(8),   default="🔧")
    tips        = db.Column(JSONField,      default=list)   # list of tip strings
    parts_needed= db.Column(JSONField,      default=list)   # list of part name strings

    def to_dict(self):
        return {
            "id":           self.id,
            "step_number":  self.step_number,
            "title":        self.title,
            "description":  self.description,
            "duration":     self.duration,
            "difficulty":   self.difficulty,
            "emoji":        self.emoji,
            "tips":         self.tips,
            "parts_needed": self.parts_needed,
        }


class AIComponent(db.Model):
    __tablename__ = "ai_components"

    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(200), nullable=False)
    type        = db.Column(db.String(64),  nullable=False)   # e.g. "processor", "sensor", "model"
    description = db.Column(db.Text,        default="")
    emoji       = db.Column(db.String(8),   default="🧠")
    specs       = db.Column(JSONField,      default=list)
    use_cases   = db.Column(JSONField,      default=list)
    power_level = db.Column(db.Integer,     default=50)   # 0-100 performance score
    price_range = db.Column(db.String(64),  default="")

    def to_dict(self):
        return {
            "id":          self.id,
            "name":        self.name,
            "type":        self.type,
            "description": self.description,
            "emoji":       self.emoji,
            "specs":       self.specs,
            "use_cases":   self.use_cases,
            "power_level": self.power_level,
            "price_range": self.price_range,
        }


class ContactMessage(db.Model):
    __tablename__ = "contact_messages"

    id         = db.Column(db.Integer,  primary_key=True)
    name       = db.Column(db.String(200), nullable=False)
    email      = db.Column(db.String(200), nullable=False)
    message    = db.Column(db.Text,        nullable=False)
    created_at = db.Column(db.DateTime,    default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id":         self.id,
            "name":       self.name,
            "email":      self.email,
            "message":    self.message,
            "created_at": self.created_at.isoformat(),
        }


class NewsletterSub(db.Model):
    __tablename__ = "newsletter_subs"

    id         = db.Column(db.Integer,  primary_key=True)
    email      = db.Column(db.String(200), unique=True, nullable=False)
    created_at = db.Column(db.DateTime,    default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            "id":         self.id,
            "email":      self.email,
            "created_at": self.created_at.isoformat(),
        }
