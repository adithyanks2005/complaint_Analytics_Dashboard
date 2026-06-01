# Deployment & Production Guide

## 🚀 Deployment Options

### Option 1: Streamlit Cloud (Recommended for quick setup)

**Advantages:**
- Free tier available
- Zero infrastructure management
- Automatic HTTPS
- One-click deployment from GitHub
- Automatic redeployment on push

**Steps:**

1. **Push code to GitHub**
```bash
git add .
git commit -m "Ready for deployment"
git push origin main
```

2. **Go to Streamlit Cloud**
   - Visit https://share.streamlit.io
   - Click "New app"
   - Select your GitHub repository
   - Choose main file: `frontend/streamlit_app.py`

3. **Configure secrets**
   - In Streamlit Cloud dashboard, go to "Advanced settings"
   - Add secrets matching `.env` file:
   ```toml
   ADMIN_USERNAME = "admin"
   ADMIN_PASSWORD = "your_password"
   GMAIL_SENDER_EMAIL = "your@email.com"
   GMAIL_APP_PASSWORD = "your_password"
   # ... add other secrets
   ```

4. **Your app is live!**
   - Access at: `https://your-app-name.streamlit.app`

### Option 2: Docker (Heroku, Railway, Render)

**Setup with Railway (Fastest):**

1. **Create Dockerfile** (already included)

2. **Deploy to Railway**
   - Go to https://railway.app
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository
   - Railway automatically detects `Dockerfile`
   - Add environment variables
   - Deploy!

3. **Access your app**
   - Railway provides a public URL automatically

**Deploy to Heroku:**
```bash
# Install Heroku CLI
# Login
heroku login

# Create app
heroku create your-app-name

# Add buildpack
heroku buildpacks:add heroku/python

# Add config variables
heroku config:set ADMIN_PASSWORD=your_password
heroku config:set GMAIL_APP_PASSWORD=your_password

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

### Option 3: AWS (Production-grade)

**Deploy to AWS Elastic Beanstalk:**

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.9 complaint-dashboard

# Create environment
eb create prod-env

# Deploy
git push

# Monitor
eb logs
```

**Deploy to AWS App Runner:**
- Connect GitHub repository
- Choose `Dockerfile`
- AWS handles scaling automatically

### Option 4: Self-hosted (VPS)

**On your server:**

```bash
# Install Python & dependencies
sudo apt-get install python3.9 python3-pip nginx

# Clone repository
git clone https://github.com/adithyanks2005/Complaint_Analytics_Dashboard.git
cd Complaint_Analytics_Dashboard

# Setup virtual environment
python3.9 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run with Gunicorn (production WSGI server)
pip install gunicorn streamlit

# Create systemd service
sudo nano /etc/systemd/system/complaint-dashboard.service
```

Add to service file:
```ini
[Unit]
Description=Complaint Analytics Dashboard
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/complaint-dashboard
Environment="PATH=/var/www/complaint-dashboard/venv/bin"
Environment="PYTHONPATH=/var/www/complaint-dashboard"
ExecStart=/var/www/complaint-dashboard/venv/bin/streamlit run frontend/streamlit_app.py \
    --server.port 8000 \
    --server.headless true
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable complaint-dashboard
sudo systemctl start complaint-dashboard

# Configure Nginx reverse proxy
sudo nano /etc/nginx/sites-available/dashboard
```

Nginx config:
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

## 📋 Pre-deployment Checklist

Before going to production:

- [ ] Change admin credentials (`ADMIN_USERNAME`, `ADMIN_PASSWORD`)
- [ ] Set `APP_ENV=production`
- [ ] Set `DEBUG_MODE=false`
- [ ] Set `LOG_LEVEL=WARNING` (or ERROR)
- [ ] Configure all email/SMS service credentials
- [ ] Enable HTTPS/SSL certificate
- [ ] Set up database backups
- [ ] Configure monitoring & alerts
- [ ] Set up log aggregation
- [ ] Test all external integrations (email, SMS)
- [ ] Verify environment variables are set
- [ ] Run full test suite
- [ ] Load test the application
- [ ] Setup error tracking (Sentry)
- [ ] Enable CORS appropriately
- [ ] Configure rate limiting
- [ ] Setup uptime monitoring

## 🔒 Production Security

### Environment Variables
Never hardcode secrets! Use platform-specific secret management:

**Streamlit Cloud:**
```
Settings → Secrets → Add secret
```

**Docker/Railway:**
```bash
railway link  # Connect to project
railway variables  # Set environment
```

**AWS:**
```bash
aws secretsmanager create-secret --name complaint-dashboard-secrets
```

### Database Security
- Use strong passwords for database
- Enable encryption at rest
- Regular backups with encryption
- Restricted network access

### API Security
- Enable rate limiting
- Validate all inputs
- Use HTTPS only
- Set appropriate CORS headers
- Use API keys for programmatic access

### Application Security
- Keep dependencies updated: `pip list --outdated`
- Run security scan: `pip audit`
- Use Web Application Firewall (WAF)
- Enable audit logging
- Monitor for suspicious activity

## 📊 Monitoring & Maintenance

### Health Checks
```bash
# Check if app is responding
curl -I https://yourdomain.com

# Monitor response time
ab -n 100 -c 10 https://yourdomain.com/
```

### Log Monitoring
```bash
# View recent logs
tail -f logs/dashboard_*.log

# Search for errors
grep ERROR logs/dashboard_*.log

# Monitor performance
grep "took" logs/dashboard_*.log | tail -20
```

### Database Maintenance
```python
# Backup database
import shutil
shutil.copy('data/complaints.db', f'backups/complaints_{datetime.now():%Y%m%d_%H%M%S}.db')

# Optimize database
sqlite3 data/complaints.db "VACUUM;"
```

## 🔄 Continuous Deployment

### GitHub Actions Workflow

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Streamlit Cloud

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: |
          pip install -r requirements.txt
          pytest tests/
      - name: Deploy to Streamlit Cloud
        env:
          STREAMLIT_API_KEY: ${{ secrets.STREAMLIT_API_KEY }}
        run: |
          echo "Deployment triggered on push to main"
```

## 📈 Scaling

### Horizontal Scaling
- Use load balancer (Nginx, HAProxy)
- Deploy multiple instances
- Use managed databases (Supabase, Cloud SQL)

### Vertical Scaling
- Increase server resources
- Optimize database queries
- Implement caching (Redis)

### Performance Optimization
- Use CDN for static files
- Implement aggressive caching
- Optimize database indices
- Use connection pooling

## 🆘 Troubleshooting Deployment

### App won't start
```bash
# Check logs
docker logs container_id

# Verify environment variables
streamlit run --logger.level=debug frontend/streamlit_app.py
```

### Database connection errors
```bash
# Test connection
sqlite3 data/complaints.db ".tables"
```

### Slow performance
```bash
# Clear cache
rm -rf .cache/

# Optimize database
sqlite3 data/complaints.db "ANALYZE;"
```

### Memory issues
```bash
# Check memory usage
free -m
ps aux | grep streamlit
```

## 🚀 Rollback Procedures

```bash
# Quick rollback using Git
git revert HEAD
git push origin main

# Or use tag
git tag -a v1.0.0-rollback -m "Rollback to stable"
git push origin v1.0.0-rollback
```

---

**Next Steps:** After deployment, monitor the application closely for the first 24-48 hours!
