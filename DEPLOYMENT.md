# 🚀 Deployment Guide - Advanced Phishing Campaign Simulator

This guide provides comprehensive instructions for deploying the Advanced Phishing Campaign Simulator in various environments, from development setups to enterprise production deployments.

## 📋 Prerequisites

### System Requirements

**Minimum Requirements:**
- CPU: 2 cores, 2.0 GHz
- RAM: 2 GB
- Storage: 5 GB free space
- Network: Internet connectivity for updates
- OS: Linux (Ubuntu 20.04+), macOS 10.15+, Windows 10+

**Recommended Requirements:**
- CPU: 4 cores, 2.5 GHz
- RAM: 4 GB
- Storage: 10 GB free space
- Network: High-speed internet for large campaigns
- OS: Linux (Ubuntu 22.04 LTS)

### Software Dependencies

**Required Software:**
- Python 3.11 or higher
- pip (Python package installer)
- Git (for version control)
- Modern web browser

**Optional Software:**
- Docker (for containerized deployment)
- Nginx (for production reverse proxy)
- SSL certificates (for HTTPS deployment)

## 🏠 Local Development Deployment

### Quick Setup

1. **Clone Repository**
   ```bash
   git clone https://github.com/your-username/phishing-simulator.git
   cd phishing-simulator
   ```

2. **Create Virtual Environment**
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize Database**
   ```bash
   python -c "from app import init_database; init_database()"
   ```

5. **Start Application**
   ```bash
   streamlit run app.py
   ```

6. **Access Application**
   Open browser to `http://localhost:8501`

### Development Configuration

**Environment Variables:**
```bash
export STREAMLIT_SERVER_PORT=8501
export STREAMLIT_SERVER_ADDRESS=localhost
export PHISHING_SIM_DEBUG=true
export PHISHING_SIM_DB_PATH=./phishing_campaigns.db
```

**Development Settings:**
```python
# config.py
DEBUG = True
DATABASE_URL = "sqlite:///phishing_campaigns.db"
SECRET_KEY = "development-key-change-in-production"
SMTP_ENABLED = False  # Disable email sending in development
```

## 🐳 Docker Deployment

### Dockerfile

Create a `Dockerfile` in the project root:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 phishsim && chown -R phishsim:phishsim /app
USER phishsim

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# Start application
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  phishing-simulator:
    build: .
    ports:
      - "8501:8501"
    environment:
      - STREAMLIT_SERVER_PORT=8501
      - STREAMLIT_SERVER_ADDRESS=0.0.0.0
    volumes:
      - ./data:/app/data
      - ./logs:/app/logs
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8501/_stcore/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - phishing-simulator
    restart: unless-stopped
```

### Build and Deploy

```bash
# Build image
docker build -t phishing-simulator:latest .

# Run with Docker Compose
docker-compose up -d

# View logs
docker-compose logs -f phishing-simulator

# Stop services
docker-compose down
```

## 🌐 Production Deployment

### Server Setup

**Ubuntu 22.04 LTS Setup:**

1. **Update System**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

2. **Install Dependencies**
   ```bash
   sudo apt install -y python3.11 python3.11-venv python3-pip git nginx certbot python3-certbot-nginx
   ```

3. **Create Application User**
   ```bash
   sudo useradd -m -s /bin/bash phishsim
   sudo usermod -aG sudo phishsim
   ```

4. **Setup Application Directory**
   ```bash
   sudo mkdir -p /opt/phishing-simulator
   sudo chown phishsim:phishsim /opt/phishing-simulator
   ```

### Application Deployment

1. **Deploy Code**
   ```bash
   sudo -u phishsim git clone https://github.com/your-username/phishing-simulator.git /opt/phishing-simulator
   cd /opt/phishing-simulator
   ```

2. **Setup Virtual Environment**
   ```bash
   sudo -u phishsim python3.11 -m venv venv
   sudo -u phishsim ./venv/bin/pip install -r requirements.txt
   ```

3. **Configure Environment**
   ```bash
   sudo -u phishsim cp .env.example .env
   sudo -u phishsim nano .env
   ```

4. **Initialize Database**
   ```bash
   sudo -u phishsim ./venv/bin/python -c "from app import init_database; init_database()"
   ```

### Systemd Service

Create `/etc/systemd/system/phishing-simulator.service`:

```ini
[Unit]
Description=Phishing Campaign Simulator
After=network.target

[Service]
Type=simple
User=phishsim
Group=phishsim
WorkingDirectory=/opt/phishing-simulator
Environment=PATH=/opt/phishing-simulator/venv/bin
ExecStart=/opt/phishing-simulator/venv/bin/streamlit run app.py --server.port=8501 --server.address=127.0.0.1
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**Enable and Start Service:**
```bash
sudo systemctl daemon-reload
sudo systemctl enable phishing-simulator
sudo systemctl start phishing-simulator
sudo systemctl status phishing-simulator
```

### Nginx Configuration

Create `/etc/nginx/sites-available/phishing-simulator`:

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;
    
    # SSL Configuration
    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-RSA-AES128-GCM-SHA256:ECDHE-RSA-AES256-GCM-SHA384;
    ssl_prefer_server_ciphers off;
    
    # Security Headers
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
    add_header X-XSS-Protection "1; mode=block";
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    
    # Proxy Configuration
    location / {
        proxy_pass http://127.0.0.1:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
        proxy_read_timeout 86400;
    }
    
    # Static files
    location /static {
        alias /opt/phishing-simulator/static;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
}
```

**Enable Site:**
```bash
sudo ln -s /etc/nginx/sites-available/phishing-simulator /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### SSL Certificate

**Using Let's Encrypt:**
```bash
sudo certbot --nginx -d your-domain.com
sudo systemctl enable certbot.timer
```

## 🔒 Security Configuration

### Firewall Setup

**UFW Configuration:**
```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow ssh
sudo ufw allow 'Nginx Full'
sudo ufw enable
```

### Application Security

**Environment Variables:**
```bash
# .env file
SECRET_KEY=your-very-secure-secret-key-here
DATABASE_ENCRYPTION_KEY=your-database-encryption-key
SMTP_PASSWORD=your-smtp-password
SESSION_TIMEOUT=3600
MAX_CAMPAIGN_TARGETS=1000
ENABLE_AUDIT_LOGGING=true
```

**Database Security:**
```bash
# Set proper permissions
sudo chmod 600 /opt/phishing-simulator/phishing_campaigns.db
sudo chown phishsim:phishsim /opt/phishing-simulator/phishing_campaigns.db
```

### Access Control

**IP Whitelisting (if needed):**
```nginx
# Add to Nginx server block
allow 192.168.1.0/24;  # Internal network
allow 10.0.0.0/8;      # VPN network
deny all;
```

**Authentication Integration:**
```python
# config.py
ENABLE_LDAP_AUTH = True
LDAP_SERVER = "ldap://your-ldap-server.com"
LDAP_BASE_DN = "dc=company,dc=com"
LDAP_USER_DN = "ou=users,dc=company,dc=com"
```

## 📊 Monitoring and Logging

### Application Monitoring

**Log Configuration:**
```python
# logging_config.py
import logging
import logging.handlers

def setup_logging():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    
    # File handler
    file_handler = logging.handlers.RotatingFileHandler(
        '/opt/phishing-simulator/logs/app.log',
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5
    )
    
    # Console handler
    console_handler = logging.StreamHandler()
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
```

**System Monitoring:**
```bash
# Install monitoring tools
sudo apt install -y htop iotop nethogs

# Monitor application
sudo systemctl status phishing-simulator
sudo journalctl -u phishing-simulator -f
```

### Performance Monitoring

**Resource Monitoring Script:**
```bash
#!/bin/bash
# monitor.sh

while true; do
    echo "$(date): CPU: $(top -bn1 | grep "Cpu(s)" | awk '{print $2}' | cut -d'%' -f1)"
    echo "$(date): Memory: $(free | grep Mem | awk '{printf("%.2f%%", $3/$2 * 100.0)}')"
    echo "$(date): Disk: $(df -h / | awk 'NR==2{printf "%s", $5}')"
    sleep 60
done >> /opt/phishing-simulator/logs/system.log
```

## 🔄 Backup and Recovery

### Database Backup

**Automated Backup Script:**
```bash
#!/bin/bash
# backup.sh

BACKUP_DIR="/opt/phishing-simulator/backups"
DB_PATH="/opt/phishing-simulator/phishing_campaigns.db"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Create backup
sqlite3 $DB_PATH ".backup $BACKUP_DIR/phishing_campaigns_$DATE.db"

# Compress backup
gzip $BACKUP_DIR/phishing_campaigns_$DATE.db

# Remove old backups (keep 30 days)
find $BACKUP_DIR -name "*.gz" -mtime +30 -delete

echo "Backup completed: phishing_campaigns_$DATE.db.gz"
```

**Cron Job Setup:**
```bash
# Add to crontab
sudo crontab -e

# Daily backup at 2 AM
0 2 * * * /opt/phishing-simulator/scripts/backup.sh
```

### Disaster Recovery

**Recovery Procedure:**
1. Stop application service
2. Restore database from backup
3. Verify data integrity
4. Restart application service
5. Test functionality

```bash
# Recovery script
sudo systemctl stop phishing-simulator
gunzip -c /opt/phishing-simulator/backups/phishing_campaigns_YYYYMMDD_HHMMSS.db.gz > /opt/phishing-simulator/phishing_campaigns.db
sudo chown phishsim:phishsim /opt/phishing-simulator/phishing_campaigns.db
sudo systemctl start phishing-simulator
```

## 🔧 Maintenance

### Regular Maintenance Tasks

**Weekly Tasks:**
- Review application logs
- Check disk space usage
- Verify backup integrity
- Update system packages

**Monthly Tasks:**
- Rotate log files
- Update application dependencies
- Review security configurations
- Performance optimization

**Maintenance Script:**
```bash
#!/bin/bash
# maintenance.sh

echo "Starting maintenance tasks..."

# Update system packages
sudo apt update && sudo apt upgrade -y

# Clean old logs
find /opt/phishing-simulator/logs -name "*.log" -mtime +30 -delete

# Restart application
sudo systemctl restart phishing-simulator

# Check service status
sudo systemctl status phishing-simulator

echo "Maintenance completed."
```

### Updates and Upgrades

**Application Updates:**
```bash
cd /opt/phishing-simulator
sudo -u phishsim git pull origin main
sudo -u phishsim ./venv/bin/pip install -r requirements.txt
sudo systemctl restart phishing-simulator
```

**Zero-Downtime Updates:**
```bash
# Blue-green deployment script
./scripts/deploy.sh --environment=production --strategy=blue-green
```

## 🚨 Troubleshooting

### Common Issues

**Application Won't Start:**
```bash
# Check service status
sudo systemctl status phishing-simulator

# Check logs
sudo journalctl -u phishing-simulator -n 50

# Check port availability
sudo netstat -tlnp | grep 8501
```

**Database Issues:**
```bash
# Check database permissions
ls -la /opt/phishing-simulator/phishing_campaigns.db

# Test database connection
sqlite3 /opt/phishing-simulator/phishing_campaigns.db ".tables"
```

**Performance Issues:**
```bash
# Monitor resources
htop
iotop
df -h
```

### Emergency Procedures

**Service Recovery:**
```bash
# Emergency restart
sudo systemctl stop phishing-simulator
sudo systemctl start phishing-simulator

# Force kill if needed
sudo pkill -f "streamlit run app.py"
```

**Database Recovery:**
```bash
# Restore from latest backup
sudo systemctl stop phishing-simulator
cp /opt/phishing-simulator/backups/latest.db /opt/phishing-simulator/phishing_campaigns.db
sudo systemctl start phishing-simulator
```

## 📞 Support

For deployment support:
- Check the troubleshooting section
- Review application logs
- Contact system administrator
- Submit issue to project repository

---

**Note**: This deployment guide assumes a Linux-based production environment. Adjust paths and commands as needed for other operating systems. Always test deployments in a staging environment before production deployment.

