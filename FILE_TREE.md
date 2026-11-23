# 🌲 File Tree - Complaint Analytics Dashboard

## Visual Project Structure

```
📦 Complaint_Analytics_Dashboard
│
├── 📁 .github
│   └── 📁 workflows
│       ├── 📄 ci-cd.yml                    # Main CI/CD pipeline
│       ├── 📄 ci.yml                       # Continuous integration tests
│       ├── 📄 code-quality.yml             # Code linting & quality
│       └── 📄 deploy-streamlit.yml         # Streamlit deployment
│
├── 📁 .streamlit
│   └── 📄 config.toml                      # Streamlit theme & settings
│
├── 📁 api
│   └── 📄 index.py                         # Vercel API entry point
│
├── 📁 backend                               # 🎯 Core Business Logic
│   ├── 📄 __init__.py                      # Package initialization
│   ├── 📄 analytics.py                     # Analytics & reporting
│   ├── 📄 database.py                      # Database CRUD operations
│   ├── 📄 main.py                          # FastAPI backend server
│   └── 📄 pincode_lookup.py                # Location services
│
├── 📁 data                                  # 💾 Data Files
│   ├── 📄 complaints.db                    # SQLite database (auto-generated)
│   └── 📄 sample_complaints.csv            # Sample test data
│
├── 📁 frontend                              # 🎨 User Interface
│   ├── 📄 notifier.py                      # Email/SMS notifications
│   └── 📄 streamlit_app.py                 # Main Streamlit UI
│
├── 📁 tests                                 # 🧪 Test Suite
│   ├── 📄 test_comprehensive.py            # 40+ test cases
│   └── 📄 test_database.py                 # Database tests
│
├── 📄 .env                                  # 🔐 Environment variables (SECRET)
├── 📄 .env.example                          # Environment template
├── 📄 .env.secure.example                   # Secure production template
├── 📄 .gitignore                            # Git ignore rules
│
├── 📄 cache_manager.py                      # ⚡ Caching system
├── 📄 config.py                             # ⚙️ Configuration management
├── 📄 logger_util.py                        # 📝 Logging framework
├── 📄 ui_components.py                      # 🎨 Reusable UI components
├── 📄 utils.py                              # 🛠️ Utility functions
│
├── 📄 streamlit_app.py                      # 🚀 Main application entry
├── 📄 test_backend.py                       # Backend tests
│
├── 📄 Dockerfile                            # 🐳 Docker configuration
├── 📄 requirements.txt                      # 📦 Python dependencies
├── 📄 setup.cfg                             # Python project config
├── 📄 vercel.json                           # Vercel deployment config
│
├── 📄 CHANGELOG.md                          # 📋 Version history
├── 📄 CONTRIBUTING.md                       # 🤝 Contribution guide
├── 📄 DEPLOYMENT.md                         # 🚀 Deployment instructions
├── 📄 DEPLOYMENT_STATUS.md                  # 📊 Deployment report
├── 📄 FILE_TREE.md                          # 🌲 This file
├── 📄 INTEGRATION_GUIDE.md                  # 🔗 Integration examples
├── 📄 LICENSE                               # ⚖️ MIT License
├── 📄 PROJECT_STRUCTURE.md                  # 📁 Detailed structure
├── 📄 QUICKSTART.md                         # ⚡ Quick start guide
├── 📄 QUICK_DEPLOY_FIX.md                   # 🔧 Domain fix guide
├── 📄 README.md                             # 📖 Main documentation
├── 📄 README_NEW.md                         # 📖 Updated docs
│
└── 📄 is-a-dev-registration.json            # 🌐 Domain registration

```

---

## 📊 Statistics

| Category | Files | Lines | Purpose |
|----------|-------|-------|---------|
| **Source Code** | 15 | ~3000+ | Application logic |
| **Tests** | 3 | ~800+ | Quality assurance |
| **Configuration** | 10 | ~200+ | Setup & deployment |
| **Documentation** | 12 | ~2500+ | Guides & references |
| **CI/CD** | 4 | ~300+ | Automation |
| **Data** | 2 | N/A | Database & samples |
| **Total** | **46** | **~6800+** | Complete project |

---

## 🎯 Key Directories

### 📁 `backend/` - Business Logic
Contains all server-side logic, database operations, and data processing.

**Files:**
- `main.py` → FastAPI server
- `database.py` → SQLite/Supabase operations
- `analytics.py` → Data analysis & reports
- `pincode_lookup.py` → Indian pincode resolver

**When to edit:** Adding features, modifying data logic, API changes

---

### 📁 `frontend/` - User Interface
Contains the Streamlit application and notification system.

**Files:**
- `streamlit_app.py` → Main dashboard UI
- `notifier.py` → Email/SMS notifications

**When to edit:** UI changes, adding pages, notification updates

---

### 📁 `tests/` - Test Suite
Comprehensive test coverage for reliability.

**Files:**
- `test_comprehensive.py` → Full app tests (40+ cases)
- `test_database.py` → Database-specific tests

**When to edit:** Adding new features, fixing bugs, ensuring quality

---

### 📁 `data/` - Data Storage
Database and sample data files.

**Files:**
- `complaints.db` → SQLite database (auto-created)
- `sample_complaints.csv` → Test data

**When to edit:** Never manually - generated by app

---

### 📁 `.github/workflows/` - CI/CD
Automated testing and deployment pipelines.

**Files:**
- `ci-cd.yml` → Main pipeline
- `ci.yml` → Test automation
- `code-quality.yml` → Linting
- `deploy-streamlit.yml` → Deployment

**When to edit:** Changing CI/CD process, deployment settings

---

## 🔍 Quick File Finder

### Need to...

**🎨 Change UI/Design**
→ `frontend/streamlit_app.py`, `ui_components.py`

**💾 Modify Database**
→ `backend/database.py`

**📊 Add Analytics**
→ `backend/analytics.py`

**📧 Configure Notifications**
→ `frontend/notifier.py`, `.env`

**⚙️ Update Settings**
→ `config.py`, `.env`

**🧪 Add Tests**
→ `tests/test_comprehensive.py`

**🚀 Change Deployment**
→ `vercel.json`, `Dockerfile`, `.github/workflows/`

**📖 Update Docs**
→ `README.md`, `DEPLOYMENT.md`

---

## 🔗 File Dependencies

```
streamlit_app.py (ROOT)
    │
    ├─→ backend/database.py
    │       └─→ config.py
    │       └─→ logger_util.py
    │       └─→ utils.py
    │
    ├─→ backend/analytics.py
    │       └─→ backend/database.py
    │
    ├─→ frontend/notifier.py
    │       └─→ config.py
    │       └─→ logger_util.py
    │
    ├─→ cache_manager.py
    ├─→ ui_components.py
    └─→ utils.py
```

---

## 📏 Size Reference

### Small Files (<100 lines)
```
.env, .env.example, setup.cfg, vercel.json
backend/__init__.py, api/index.py
```

### Medium Files (100-500 lines)
```
config.py, utils.py, logger_util.py, cache_manager.py
backend/analytics.py, backend/pincode_lookup.py
frontend/notifier.py, ui_components.py
```

### Large Files (500-1000 lines)
```
backend/database.py, backend/main.py
frontend/streamlit_app.py, streamlit_app.py
tests/test_comprehensive.py
```

### Extra Large Files (1000+ lines)
```
README.md, DEPLOYMENT.md
(mostly documentation)
```

---

## 🎨 Color Legend

| Icon | Meaning |
|------|---------|
| 📁 | Directory/Folder |
| 📄 | File |
| 📦 | Package/Dependencies |
| 🎯 | Core functionality |
| 🎨 | UI/Frontend |
| 💾 | Data/Storage |
| 🧪 | Tests |
| 🔐 | Sensitive/Secrets |
| ⚡ | Performance |
| ⚙️ | Configuration |
| 📝 | Logging |
| 🛠️ | Utilities |
| 🚀 | Entry point |
| 🐳 | Containerization |
| 🤝 | Collaboration |
| 📖 | Documentation |
| 🔗 | Integration |
| 🌐 | Domain/Network |

---

## 💡 Tips

1. **Start here**: `README.md` → `QUICKSTART.md`
2. **Main app**: `streamlit_app.py` (root)
3. **Backend logic**: `backend/` folder
4. **Tests**: `tests/` folder
5. **Configuration**: `.env` + `config.py`
6. **Documentation**: All `.md` files

---

*Generated: January 2026*  
*Project: Complaint Analytics Dashboard v2.0.0*
