# 📁 Complaint Analytics Dashboard - Project Structure

## 🌳 Complete Directory Tree

```
Complaint_Analytics_Dashboard/
│
├── 📂 .github/                          # CI/CD & GitHub Actions
│   └── workflows/
│       ├── ci-cd.yml                    # Main CI/CD pipeline
│       ├── ci.yml                       # Continuous integration
│       ├── code-quality.yml             # Code quality checks
│       └── deploy-streamlit.yml         # Streamlit deployment automation
│
├── 📂 .streamlit/                       # Streamlit Configuration
│   └── config.toml                      # App theme & server settings
│
├── 📂 api/                              # Serverless API
│   └── index.py                         # Vercel API entry point
│
├── 📂 backend/                          # 🎯 Core Business Logic
│   ├── __init__.py                      # Package initialization
│   ├── main.py                          # FastAPI backend server
│   ├── database.py                      # Database operations (SQLite/Supabase)
│   ├── analytics.py                     # Analytics & reporting engine
│   └── pincode_lookup.py                # Indian pincode resolver
│
├── 📂 data/                             # 💾 Data Storage
│   ├── complaints.db                    # SQLite database (auto-generated)
│   ├── sample_complaints.csv            # Sample test data
│   └── uploads/                         # User uploaded files
│
├── 📂 docs/                             # 📚 Documentation
│   ├── DEPLOYMENT.md                    # Deployment guide & instructions
│   ├── DEPLOYMENT_STATUS.md             # Current deployment status
│   ├── INTEGRATION_GUIDE.md             # Integration examples
│   ├── QUICKSTART.md                    # 5-minute quick start
│   ├── CONTRIBUTING.md                  # Contribution guidelines
│   └── CHANGELOG.md                     # Version history & changes
│
├── 📂 frontend/                         # 🎨 User Interface
│   ├── streamlit_app.py                 # Main Streamlit application
│   └── notifier.py                      # Email/SMS notification handler
│
├── 📂 tests/                            # 🧪 Test Suite
│   ├── test_comprehensive.py            # Comprehensive tests (40+ cases)
│   └── test_database.py                 # Database-specific tests
│
├── 📄 Core Application Files
│   ├── streamlit_app.py                 # 🚀 Main entry point (redirects to frontend/)
│   ├── config.py                        # ⚙️ Configuration management
│   ├── utils.py                         # 🛠️ Utility functions & validators
│   ├── logger_util.py                   # 📝 Logging framework
│   ├── cache_manager.py                 # ⚡ Caching system
│   ├── ui_components.py                 # 🎨 Reusable UI components
│   └── test_backend.py                  # Backend unit tests
│
├── 📄 Configuration Files
│   ├── .env                             # 🔐 Environment variables (DO NOT COMMIT)
│   ├── .env.example                     # Environment template
│   ├── .env.secure.example              # Secure production template
│   ├── .gitignore                       # Git ignore rules
│   ├── requirements.txt                 # Python dependencies
│   ├── setup.cfg                        # Python project metadata
│   ├── vercel.json                      # Vercel deployment config
│   └── Dockerfile                       # Docker configuration
│
├── 📄 Documentation (Root)
│   ├── README.md                        # 📖 Main project documentation
│   ├── PROJECT_STRUCTURE.md             # 📁 This file
│   ├── FILE_TREE.md                     # 🌲 Visual file tree
│   └── LICENSE                          # ⚖️ MIT License
│
└── 📂 .git/                             # Git repository metadata

```

---

## 📊 Project Statistics

| Category | Files | Purpose |
|----------|-------|---------|
| **Source Code** | 15 | Application logic & business rules |
| **Tests** | 3 | Quality assurance & validation |
| **Configuration** | 9 | Environment & deployment setup |
| **Documentation** | 10 | Guides, references & changelogs |
| **CI/CD Workflows** | 4 | Automated testing & deployment |
| **Data** | 2+ | Database & uploaded files |
| **Total Active Files** | **43** | Complete project |

---

## 🎯 Key Directories Explained

### 📁 `backend/` - Business Logic Layer
**Purpose**: Core server-side logic, data processing, and API endpoints

| File | Lines | Responsibility |
|------|-------|----------------|
| `main.py` | 500+ | FastAPI server, authentication, routes |
| `database.py` | 800+ | CRUD operations, queries, Supabase integration |
| `analytics.py` | 400+ | Data analysis, statistics, trend detection |
| `pincode_lookup.py` | 300+ | Location services for Indian pincodes |

**When to edit**: Adding features, modifying business logic, database changes

---

### 📁 `frontend/` - Presentation Layer
**Purpose**: User interface, visualizations, and user interactions

| File | Lines | Responsibility |
|------|-------|----------------|
| `streamlit_app.py` | 1900+ | Main dashboard UI, forms, charts |
| `notifier.py` | 200+ | Email/SMS notification system |

**When to edit**: UI changes, adding pages, visualization updates

---

### 📁 `tests/` - Quality Assurance
**Purpose**: Automated testing for reliability and regression prevention

| File | Test Cases | Coverage |
|------|------------|----------|
| `test_comprehensive.py` | 40+ | Full application workflow |
| `test_database.py` | 15+ | Database operations |

**When to edit**: New features, bug fixes, edge cases

---

### 📁 `docs/` - Documentation Hub
**Purpose**: Comprehensive guides for users, developers, and contributors

| File | Purpose | Audience |
|------|---------|----------|
| `QUICKSTART.md` | 5-minute setup | New users |
| `DEPLOYMENT.md` | Deployment options | DevOps/Admins |
| `INTEGRATION_GUIDE.md` | Code examples | Developers |
| `CONTRIBUTING.md` | Contribution process | Contributors |
| `CHANGELOG.md` | Version history | All |
| `DEPLOYMENT_STATUS.md` | Current status | Stakeholders |

**When to edit**: New features, process changes, version updates

---

### 📁 `data/` - Data Storage
**Purpose**: Persistent data storage and user uploads

```
data/
├── complaints.db          # SQLite database (auto-created on first run)
├── sample_complaints.csv  # Sample/test data
└── uploads/              # User-uploaded files (images, documents)
```

**⚠️ Important**: Never manually edit the database. Use the application interface.

---

## 🔗 Module Dependencies

```
streamlit_app.py (Root Entry)
    │
    ├─→ frontend/streamlit_app.py (Actual Application)
    │       │
    │       ├─→ backend/database.py
    │       │       ├─→ config.py
    │       │       ├─→ logger_util.py
    │       │       └─→ utils.py
    │       │
    │       ├─→ backend/analytics.py
    │       │       └─→ backend/database.py
    │       │
    │       ├─→ backend/pincode_lookup.py
    │       │
    │       ├─→ frontend/notifier.py
    │       │       ├─→ config.py
    │       │       └─→ logger_util.py
    │       │
    │       ├─→ cache_manager.py
    │       ├─→ ui_components.py
    │       └─→ utils.py
    │
    └─→ backend/main.py (FastAPI Server - Optional)
            ├─→ backend/database.py
            └─→ config.py
```

---

## 🚀 Entry Points

### For End Users:
```bash
# Primary method - Start the web application
streamlit run streamlit_app.py

# Alternative - Direct frontend
streamlit run frontend/streamlit_app.py
```

### For Developers:
```bash
# Start FastAPI backend (optional)
uvicorn backend.main:app --reload

# Run tests
pytest tests/

# Run specific test file
pytest tests/test_comprehensive.py -v
```

### For Deployment:
| Platform | Entry Point | Config File |
|----------|-------------|-------------|
| **Streamlit Cloud** | `streamlit_app.py` | `.streamlit/config.toml` |
| **Vercel** | `api/index.py` | `vercel.json` |
| **Docker** | `streamlit_app.py` | `Dockerfile` |
| **Heroku/Railway** | `streamlit_app.py` | `requirements.txt` |

---

## 🎨 File Organization by Size

### Small Files (< 100 lines)
```
.env, .env.example, .env.secure.example
setup.cfg, vercel.json, Dockerfile
backend/__init__.py, api/index.py
```

### Medium Files (100-500 lines)
```
config.py, utils.py, logger_util.py, cache_manager.py
backend/analytics.py, backend/pincode_lookup.py
frontend/notifier.py, ui_components.py
test_backend.py
```

### Large Files (500-1000 lines)
```
backend/main.py, tests/test_comprehensive.py
tests/test_database.py
```

### Extra Large Files (1000+ lines)
```
backend/database.py (~800 lines)
frontend/streamlit_app.py (~1900 lines)
```

---

## 🔍 Quick File Finder

Need to modify...

| Task | Files to Edit |
|------|---------------|
| **UI/Design** | `frontend/streamlit_app.py`, `ui_components.py` |
| **Database Logic** | `backend/database.py` |
| **Analytics/Reports** | `backend/analytics.py` |
| **Notifications** | `frontend/notifier.py`, `.env` |
| **Configuration** | `config.py`, `.env` |
| **Location Services** | `backend/pincode_lookup.py` |
| **Tests** | `tests/test_comprehensive.py` |
| **Deployment** | `vercel.json`, `Dockerfile`, `.github/workflows/` |
| **Documentation** | `docs/*.md`, `README.md` |

---

## ⚙️ Configuration Files Explained

| File | Purpose | When to Edit |
|------|---------|--------------|
| `.env` | **Active environment variables** | Setting up locally, changing credentials |
| `.env.example` | Template for required variables | Adding new config options |
| `.env.secure.example` | Production-ready template | Production deployment |
| `requirements.txt` | Python package dependencies | Adding/updating libraries |
| `setup.cfg` | Python project metadata | Publishing to PyPI |
| `vercel.json` | Vercel deployment config | Changing Vercel setup |
| `Dockerfile` | Docker container config | Containerization changes |
| `.streamlit/config.toml` | Streamlit app settings | Theme, port, caching |

---

## 📋 File Count by Category

```
📊 Source Code:        15 files
🧪 Tests:              3 files
⚙️ Configuration:       9 files
📚 Documentation:      10 files
🔄 CI/CD:               4 files
💾 Data:                2+ files (+ uploads)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📦 Total:              43+ files
```

---

## 🛣️ Navigation Guide

### New to the project?
1. Start with `README.md`
2. Follow `docs/QUICKSTART.md`
3. Read `docs/CONTRIBUTING.md`

### Want to deploy?
1. Check `docs/DEPLOYMENT.md`
2. Review `docs/DEPLOYMENT_STATUS.md`
3. Configure `.env` from `.env.example`

### Need to integrate?
1. Read `docs/INTEGRATION_GUIDE.md`
2. Study `backend/database.py` API
3. Review `backend/analytics.py`

### Want to contribute?
1. Read `docs/CONTRIBUTING.md`
2. Check `docs/CHANGELOG.md`
3. Run tests in `tests/`

---

## 🔒 Security Notes

1. **`.env` is in `.gitignore`** - Never commit secrets
2. **`complaints.db` is auto-generated** - Don't commit database
3. **`uploads/` contains user data** - Add to `.gitignore`
4. **Use `.env.secure.example`** for production
5. **Change default credentials** before deployment

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────┐
│                  User Interface                      │
│         (frontend/streamlit_app.py)                  │
│  Dashboard │ Forms │ Analytics │ Visualizations      │
└────────────────────┬────────────────────────────────┘
                     │
                     ├─→ UI Components (ui_components.py)
                     ├─→ Caching (cache_manager.py)
                     └─→ Utilities (utils.py)
                     │
┌────────────────────▼────────────────────────────────┐
│              Business Logic Layer                    │
│               (backend/ folder)                      │
│  Database │ Analytics │ Pincode │ Notifications      │
└────────────────────┬────────────────────────────────┘
                     │
                     ├─→ Config (config.py)
                     ├─→ Logging (logger_util.py)
                     └─→ Validation (utils.py)
                     │
┌────────────────────▼────────────────────────────────┐
│                Data Storage Layer                    │
│     SQLite (complaints.db) or Supabase (Cloud)       │
│             File Uploads (data/uploads/)             │
└─────────────────────────────────────────────────────┘
```

---

## 💡 Best Practices

### Development
- ✅ Always activate virtual environment
- ✅ Run tests before committing: `pytest tests/`
- ✅ Format code: `black .` or `isort .`
- ✅ Check linting: `flake8 .` or `pylint .`

### Git Workflow
- ✅ Never commit `.env` file
- ✅ Don't commit `complaints.db`
- ✅ Use meaningful commit messages
- ✅ Create feature branches

### Deployment
- ✅ Use `.env.secure.example` for production
- ✅ Change default admin credentials
- ✅ Enable HTTPS
- ✅ Set `DEBUG_MODE=false`
- ✅ Configure backup strategy

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/adithyanks2005/Complaint_Analytics_Dashboard/issues)
- **Documentation**: See `docs/` folder
- **Quick Help**: See `README.md`

---

*Last Updated: January 2026*  
*Version: 2.0.0*  
*Status: Production Ready*
