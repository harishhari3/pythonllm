"""
RoboCore AI — API Test Suite
Run: cd backend && python -m pytest tests/ -v
"""
import pytest
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app import create_app
from models import db, Category, Part, BuildStep, AIComponent


# ── Fixtures ────────────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def app():
    test_app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })
    with test_app.app_context():
        db.create_all()
        _seed_test_data()
    yield test_app


@pytest.fixture(scope="session")
def client(app):
    return app.test_client()


def _seed_test_data():
    cat = Category(slug="motors", name="Motors & Actuators", icon="⚙️", color="blue", description="Motors")
    db.session.add(cat)
    db.session.commit()

    p1 = Part(
        name="Test Servo", category="motors", description="A test servo motor",
        emoji="⚙️", featured=True, price_range="$20", difficulty="Beginner",
        specs=[{"label": "Torque", "value": "1 Nm"}], tags=["Servo"],
    )
    p2 = Part(
        name="DC Motor", category="motors", description="A basic DC motor",
        emoji="⚙️", featured=False, price_range="$5", difficulty="Beginner",
        specs=[], tags=["DC"],
    )
    db.session.add_all([p1, p2])

    step = BuildStep(
        step_number=1, title="Plan", description="Plan your robot build carefully.",
        duration="1 day", difficulty="Beginner", emoji="📐",
        tips=["Do sketches first"], parts_needed=["Paper"],
    )
    db.session.add(step)

    ai = AIComponent(
        name="Jetson Nano", type="processor", description="AI computer",
        emoji="🧠", power_level=72, price_range="$99",
        specs=[{"label": "GPU", "value": "128-core"}],
        use_cases=["Object detection"],
    )
    db.session.add(ai)
    db.session.commit()


# ── Parts Tests ─────────────────────────────────────────────────────────────

class TestParts:
    def test_list_parts_returns_200(self, client):
        r = client.get("/api/parts")
        assert r.status_code == 200

    def test_list_parts_structure(self, client):
        data = client.get("/api/parts").get_json()
        assert "total" in data
        assert "data" in data
        assert "page" in data
        assert "pages" in data
        assert isinstance(data["data"], list)

    def test_list_parts_all_present(self, client):
        data = client.get("/api/parts").get_json()
        assert data["total"] == 2

    def test_filter_by_category(self, client):
        data = client.get("/api/parts?cat=motors").get_json()
        assert data["total"] == 2
        for p in data["data"]:
            assert p["category"] == "motors"

    def test_filter_featured(self, client):
        data = client.get("/api/parts?featured=true").get_json()
        assert all(p["featured"] for p in data["data"])

    def test_search(self, client):
        data = client.get("/api/parts?search=servo").get_json()
        assert data["total"] >= 1
        assert any("Servo" in p["name"] for p in data["data"])

    def test_get_single_part(self, client):
        r = client.get("/api/parts/1")
        assert r.status_code == 200
        data = r.get_json()
        assert "name" in data
        assert "specs" in data
        assert "tags" in data

    def test_get_nonexistent_part_returns_404(self, client):
        r = client.get("/api/parts/99999")
        assert r.status_code == 404

    def test_bad_page_param_returns_400(self, client):
        r = client.get("/api/parts?page=abc")
        assert r.status_code == 400

    def test_bad_limit_param_returns_400(self, client):
        r = client.get("/api/parts?limit=notanumber")
        assert r.status_code == 400

    def test_pagination(self, client):
        data = client.get("/api/parts?page=1&limit=1").get_json()
        assert len(data["data"]) == 1
        assert data["pages"] == 2


# ── Categories Tests ─────────────────────────────────────────────────────────

class TestCategories:
    def test_list_categories_returns_200(self, client):
        r = client.get("/api/categories")
        assert r.status_code == 200

    def test_list_categories_structure(self, client):
        data = client.get("/api/categories").get_json()
        assert isinstance(data, list)
        assert len(data) >= 1
        assert "slug" in data[0]
        assert "part_count" in data[0]

    def test_get_category_by_slug(self, client):
        r = client.get("/api/categories/motors")
        assert r.status_code == 200
        data = r.get_json()
        assert data["slug"] == "motors"

    def test_get_nonexistent_category_returns_404(self, client):
        r = client.get("/api/categories/nonexistent")
        assert r.status_code == 404


# ── Build Guide Tests ─────────────────────────────────────────────────────────

class TestBuildGuide:
    def test_list_steps_returns_200(self, client):
        r = client.get("/api/build-guide")
        assert r.status_code == 200

    def test_list_steps_ordered(self, client):
        data = client.get("/api/build-guide").get_json()
        assert isinstance(data, list)
        steps = [s["step_number"] for s in data]
        assert steps == sorted(steps)

    def test_get_step_by_number(self, client):
        r = client.get("/api/build-guide/1")
        assert r.status_code == 200
        data = r.get_json()
        assert data["step_number"] == 1
        assert "tips" in data
        assert "parts_needed" in data

    def test_get_nonexistent_step_returns_404(self, client):
        r = client.get("/api/build-guide/999")
        assert r.status_code == 404


# ── AI Components Tests ───────────────────────────────────────────────────────

class TestAIComponents:
    def test_list_ai_returns_200(self, client):
        r = client.get("/api/ai-components")
        assert r.status_code == 200

    def test_list_ai_structure(self, client):
        data = client.get("/api/ai-components").get_json()
        assert isinstance(data, list)
        assert len(data) >= 1
        assert "power_level" in data[0]

    def test_filter_by_type(self, client):
        data = client.get("/api/ai-components?type=processor").get_json()
        assert all(a["type"] == "processor" for a in data)

    def test_get_single_ai_component(self, client):
        r = client.get("/api/ai-components/1")
        assert r.status_code == 200

    def test_get_nonexistent_ai_returns_404(self, client):
        r = client.get("/api/ai-components/99999")
        assert r.status_code == 404


# ── Stats Tests ───────────────────────────────────────────────────────────────

class TestStats:
    def test_stats_returns_200(self, client):
        r = client.get("/api/stats")
        assert r.status_code == 200

    def test_stats_has_all_keys(self, client):
        data = client.get("/api/stats").get_json()
        assert "total_parts" in data
        assert "total_categories" in data
        assert "ai_models" in data
        assert "build_stages" in data

    def test_stats_values_are_positive(self, client):
        data = client.get("/api/stats").get_json()
        assert data["total_parts"] > 0
        assert data["total_categories"] > 0


# ── Contact & Newsletter Tests ────────────────────────────────────────────────

class TestContact:
    def test_valid_contact_returns_201(self, client):
        r = client.post("/api/contact", json={
            "name": "Ada Lovelace",
            "email": "ada@robots.ai",
            "message": "What servo should I use for a robotic arm?",
        })
        assert r.status_code == 201
        assert "id" in r.get_json()

    def test_missing_name_returns_422(self, client):
        r = client.post("/api/contact", json={
            "email": "test@test.com",
            "message": "Hello there robotics world!",
        })
        assert r.status_code == 422
        assert "name" in r.get_json()["errors"]

    def test_invalid_email_returns_422(self, client):
        r = client.post("/api/contact", json={
            "name": "Rob Bot",
            "email": "not-an-email",
            "message": "Build me a robot please!",
        })
        assert r.status_code == 422
        assert "email" in r.get_json()["errors"]

    def test_short_message_returns_422(self, client):
        r = client.post("/api/contact", json={
            "name": "Rob Bot",
            "email": "rob@robot.io",
            "message": "Hi",
        })
        assert r.status_code == 422
        assert "message" in r.get_json()["errors"]


class TestNewsletter:
    def test_valid_subscribe_returns_201(self, client):
        r = client.post("/api/newsletter", json={"email": "newuser@robocore.ai"})
        assert r.status_code == 201

    def test_duplicate_email_returns_200(self, client):
        email = "duplicate@robocore.ai"
        client.post("/api/newsletter", json={"email": email})
        r = client.post("/api/newsletter", json={"email": email})
        assert r.status_code == 200
        assert "already subscribed" in r.get_json()["message"]

    def test_invalid_email_returns_422(self, client):
        r = client.post("/api/newsletter", json={"email": "bad-email"})
        assert r.status_code == 422


# ── Health Check ─────────────────────────────────────────────────────────────

class TestHealth:
    def test_health_returns_ok(self, client):
        r = client.get("/api/health")
        assert r.status_code == 200
        assert r.get_json()["status"] == "ok"
