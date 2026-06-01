# Complaint Analytics Dashboard 📊

**A production-ready, modern complaint management and analytics platform built with Streamlit**

![Status](https://img.shields.io/badge/status-production--ready-success)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Version](https://img.shields.io/badge/version-2.0.0-green)

## ✨ Features

### 📈 Analytics & Insights
- **Real-time Dashboard** - Monitor complaints in real-time with live updates
- **Advanced Visualizations** - Interactive charts powered by Plotly
- **Trend Analysis** - Monthly complaint trends and historical patterns
- **Area-wise Analytics** - Complaint distribution by geographic area
- **Category Distribution** - Breakdown of complaints by type
- **Closure Metrics** - Track resolution time and closure rates

### 🎯 Complaint Management
- **Easy Submission** - User-friendly complaint registration form
- **Auto-fill Location** - Smart pincode lookup to auto-populate location
- **Image Upload** - Attach images to complaints for evidence
- **Priority Detection** - Automatic priority assignment based on content analysis
- **Status Tracking** - Track complaint lifecycle from submission to resolution
- **Notifications** - Email and SMS updates for stakeholders

### 🔐 Security & Admin
- **Secure Login** - Password-protected admin panel
- **Audit Logging** - Track all user actions and changes
- **Data Encryption** - Environment-based credential management
- **Input Validation** - Comprehensive validation of all user inputs
- **Error Handling** - Graceful error handling and user feedback

### 🎨 User Experience
- **Dark/Light Theme** - Comfortable viewing in any environment
- **Responsive Design** - Works seamlessly on desktop and mobile
- **Modern UI** - Glass-morphic design with smooth animations
- **Fast Performance** - Intelligent caching and optimization
- **Accessibility** - WCAG compliant design

### 📦 Data & Export
- **Export to CSV** - Download complaint records
- **Download Receipt** - Get complaint receipt as text
- **Supabase Integration** - Optional cloud database support
- **Multiple Backends** - SQLite (local) or Supabase (cloud)

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/adithyanks2005/Complaint_Analytics_Dashboard.git
cd Complaint_Analytics_Dashboard
```

2. **Create a virtual environment**
```bash
python -m venv .venv

# On Windows
.venv\Scripts\activate

# On macOS/Linux
source .venv/bin/activate
```

3. **Install dependencies**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.secure.example .env
# Edit .env with your configuration
```

5. **Run the application**
```bash
streamlit run frontend/streamlit_app.py
```

The dashboard will open at `http://localhost:8501`

### Default Credentials
- **Username**: `admin`
- **Password**: `admin123`

⚠️ **Important**: Change these credentials in production!

## 🐳 Docker

### Build the image
```bash
docker build -t complaint-dashboard .
```

### Run with Docker
```bash
docker run -d -p 8501:8501 \
  -v $(pwd)/.env:/app/.env \
  --name complaint-dashboard \
  complaint-dashboard
```

Visit `http://localhost:8501`

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following settings:

```env
# Admin Credentials
ADMIN_USERNAME=admin
ADMIN_PASSWORD=your_secure_password
ADMIN_SECRET_KEY=your_secret_key

# Database
DATABASE_URL=sqlite:///data/complaints.db
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_key

# Email Notifications (Gmail SMTP)
GMAIL_SENDER_EMAIL=yourapp@gmail.com
GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx

# SMS Notifications (Twilio)
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890

# App Settings
APP_ENV=production
DEBUG_MODE=false
LOG_LEVEL=INFO

# Feature Flags
ENABLE_NOTIFICATIONS=true
ENABLE_IMAGE_UPLOAD=true
ENABLE_EXPORT=true
```

See `.env.secure.example` for all available options.

## 🧪 Testing

Run the test suite:
```bash
pytest tests/ -v
```

Run specific tests:
```bash
pytest tests/test_database.py -v
pytest tests/test_analytics.py -v
```

## 📁 Project Structure

```
Complaint_Analytics_Dashboard/
├── frontend/
│   ├── streamlit_app.py         # Main Streamlit application
│   └── notifier.py              # Notification handler
├── backend/
│   ├── database.py              # Database operations
│   ├── analytics.py             # Analytics functions
│   └── pincode_lookup.py        # Location lookup
├── api/
│   └── index.py                 # FastAPI endpoints
├── config.py                     # Configuration management
├── logger_util.py               # Logging utilities
├── utils.py                     # Utility functions
├── ui_components.py             # Reusable UI components
├── cache_manager.py             # Caching & optimization
├── requirements.txt             # Python dependencies
├── .env.secure.example          # Environment template
├── Dockerfile                   # Docker configuration
├── setup.cfg                    # Flake8 config
└── README.md                    # This file
```

## 🔧 Development

### Code Style
The project uses Flake8 for linting. Run:
```bash
flake8 backend/ frontend/
```

### Contributing
1. Create a new branch: `git checkout -b feature/your-feature`
2. Make changes and commit: `git commit -am 'Add feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Submit a pull request

## 🚨 Security Best Practices

### Production Deployment
1. **Change default credentials** immediately
2. **Use strong passwords** (16+ characters, mixed case, special chars)
3. **Enable HTTPS** on your server
4. **Set `APP_ENV=production`** and `DEBUG_MODE=false`
5. **Review and update** all security settings in `.env`
6. **Set up SSL/TLS certificates** for your domain
7. **Enable audit logging** for compliance

### Environment Variables
- Never commit `.env` files to version control
- Use a secure secrets manager in production
- Rotate credentials regularly
- Monitor logs for suspicious activity

### API Security
- Use API keys for programmatic access
- Implement rate limiting
- Validate all inputs
- Use CORS appropriately
- Keep dependencies updated

## 🐛 Troubleshooting

### Common Issues

**Port 8501 already in use**
```bash
streamlit run frontend/streamlit_app.py --server.port 8502
```

**Database locked**
- Ensure only one instance is running
- Check for stuck processes

**Notifications not working**
- Verify Gmail App Password (not regular password)
- Check Twilio credentials and balance
- Enable less secure apps if using standard Gmail

**Performance issues**
- Clear cache: `rm -rf .cache/`
- Increase system resources
- Check database size

## 📊 API Endpoints

The FastAPI backend provides REST endpoints:

```
GET  /api/complaints              # List all complaints
POST /api/complaints              # Create new complaint
GET  /api/complaints/{id}         # Get specific complaint
PUT  /api/complaints/{id}         # Update complaint
DELETE /api/complaints/{id}       # Delete complaint
GET  /api/analytics/summary       # Get summary metrics
GET  /api/analytics/trends        # Get trend data
```

See `api/index.py` for complete documentation.

## 📝 Logs

Logs are stored in the `logs/` directory:
- `logs/dashboard_YYYYMMDD.log` - Daily log files
- Console output with color coding
- Detailed error tracking

## 🎓 Learning Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [Plotly Charts](https://plotly.com/python/)
- [FastAPI Guide](https://fastapi.tiangolo.com/)
- [SQLite Reference](https://www.sqlite.org/docs.html)
- [Supabase Documentation](https://supabase.com/docs)

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

Free to use, modify, and distribute. 🎉

## 🤝 Support

- 📧 **Email**: support@dashboard.local
- 🐛 **Issues**: [GitHub Issues](https://github.com/adithyanks2005/Complaint_Analytics_Dashboard/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/adithyanks2005/Complaint_Analytics_Dashboard/discussions)

## 🎉 Acknowledgments

- Built with [Streamlit](https://streamlit.io)
- Charts by [Plotly](https://plotly.com)
- API by [FastAPI](https://fastapi.tiangolo.com)
- Database by [SQLite](https://www.sqlite.org) / [Supabase](https://supabase.com)

---

**Made with ❤️ for public service improvement**

Last updated: 2026-06-01
