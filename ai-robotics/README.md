# 🤖 RoboCore AI — AI Robotics Website

A full-stack AI robotics reference platform with an interactive frontend and a RESTful Flask backend. Browse robot parts, build guides, AI components, and more.

---

## 📁 Project Structure

```
ai-robotics/
├── index.html          # Home page
├── parts.html          # Parts catalog
├── build-guide.html    # Step-by-step build guide
├── ai-brain.html       # AI components browser
├── assets/             # Images and static assets
├── styles/             # CSS stylesheets
├── scripts/            # Frontend JavaScript
└── backend/            # Flask REST API
    ├── app.py          # Application factory (create_app)
    ├── run.py          # Dev server entry point ← start here
    ├── models.py       # SQLAlchemy models
    ├── seed.py         # Database seeder
    ├── requirements.txt
    └── routes/
        ├── parts.py        # GET /api/parts
        ├── categories.py   # GET /api/categories
        ├── build.py        # GET /api/build-steps
        ├── ai.py           # GET /api/ai-components
        └── misc.py         # POST /api/contact, /api/newsletter
```

---

## 🚀 Getting Started

### 1. Create & activate a virtual environment

```powershell
cd ai-robotics\backend
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Seed the database (first time only)

```powershell
.venv\Scripts\python.exe seed.py
```

Expected output:
```
✅ Seeded 8 categories
✅ Seeded 25 parts
✅ Seeded 5 build steps
✅ Seeded 10 AI components
🤖 RoboCore AI database seeded successfully!
```

### 4. Run the development server

```powershell
.venv\Scripts\python.exe run.py
```

The API will be live at **http://localhost:5000**

> ⚠️ Always run from within `backend/` and use `.venv\Scripts\python.exe`, not the bare `python` command, to ensure the virtual environment is used.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/parts` | List all parts (filter by `cat`, `search`, `featured`, `page`, `limit`) |
| `GET` | `/api/parts/<id>` | Get a single part by ID |
| `GET` | `/api/categories` | List all categories with part counts |
| `GET` | `/api/build-steps` | List all robot build steps in order |
| `GET` | `/api/ai-components` | List all AI hardware/software components |
| `POST` | `/api/contact` | Submit a contact message |
| `POST` | `/api/newsletter` | Subscribe an email to the newsletter |

### Query Parameters for `/api/parts`

| Param | Type | Example | Description |
|-------|------|---------|-------------|
| `cat` | string | `motors` | Filter by category slug |
| `search` | string | `jetson` | Search name & description |
| `featured` | string | `true` | Show featured parts only |
| `page` | int | `2` | Page number (default: 1) |
| `limit` | int | `10` | Results per page (max: 100, default: 20) |

**Example:**
```
GET http://localhost:5000/api/parts?cat=sensors&featured=true
```

---

## 🗃️ Data Models

| Model | Table | Key Fields |
|-------|-------|------------|
| `Category` | `categories` | `slug`, `name`, `icon`, `color` |
| `Part` | `parts` | `name`, `category`, `specs`, `tags`, `featured`, `difficulty` |
| `BuildStep` | `build_steps` | `step_number`, `title`, `tips`, `parts_needed` |
| `AIComponent` | `ai_components` | `name`, `type`, `power_level`, `use_cases` |
| `ContactMessage` | `contact_messages` | `name`, `email`, `message` |
| `NewsletterSub` | `newsletter_subs` | `email` |

---

## 🛠️ Tech Stack

**Frontend**
- Vanilla HTML, CSS, JavaScript
- Particle canvas animations
- Fully responsive design

**Backend**
- Python 3.11
- Flask 3.x + Flask-CORS + Flask-SQLAlchemy
- SQLite (dev) — easily swappable with PostgreSQL via `DATABASE_URL` env var

---

## ⚙️ Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `SECRET_KEY` | `robocore-dev-secret-2025` | Flask secret key |
| `DATABASE_URL` | `sqlite:///robocore.db` | Database connection string |

Set them in your shell before running `run.py`:
```powershell
$env:DATABASE_URL = "postgresql://user:pass@localhost/robocore"
.venv\Scripts\python.exe run.py
```

---

## 🧪 Running Tests

```powershell
.venv\Scripts\python.exe -m pytest tests/ -v
```

---

## 📜 License

MIT License — free to use and modify.
