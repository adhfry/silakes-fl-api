# Deployment Guide - SiLAKES File Utility API

Panduan lengkap deployment untuk production server.

## 📋 Prerequisites

### Server Requirements
- OS: Ubuntu 20.04 LTS atau lebih baru
- RAM: Minimum 2GB (Recommended 4GB)
- Storage: Minimum 10GB free space
- CPU: 2 cores minimum
- Docker Engine 20.10+
- Nginx
- Domain: fl.silakes.labkesdasumenep.id (sudah dikonfigurasi DNS)

### Software Dependencies
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Install Docker Compose
sudo apt install docker-compose -y

# Install Nginx
sudo apt install nginx -y

# Install Certbot (SSL)
sudo apt install certbot python3-certbot-nginx -y
```

## 🚀 Deployment Steps

### 1. Clone/Upload Project

```bash
# Login ke server
ssh user@your-server-ip

# Create project directory
sudo mkdir -p /var/www/silakes-fl-api
sudo chown $USER:$USER /var/www/silakes-fl-api

# Upload project files
cd /var/www/silakes-fl-api
# (Upload via git, scp, atau ftp)
```

### 2. Configure Environment

```bash
# Create .env file
cp .env.example .env
nano .env
```

Edit `.env`:
```env
SILAKES_SECRET_KEY=generate_secure_random_key_here_min_32_chars
FLASK_ENV=production
MAX_CONTENT_LENGTH=52428800
UPLOAD_FOLDER=uploads
```

**Generate secure key:**
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 3. Build & Run Docker Container

```bash
# Build image
docker build -t silakes-fl-api .

# Run with docker-compose (recommended)
docker-compose up -d

# Or run with docker directly
docker run -d \
  -p 5050:5050 \
  --name silakes_fl_container \
  --restart always \
  -e SILAKES_SECRET_KEY="your_secret_key_from_env" \
  -v /var/www/silakes-fl-api/uploads:/app/uploads \
  silakes-fl-api

# Check container status
docker ps
docker logs silakes_fl_container
```

### 4. Configure Nginx

```bash
# Create Nginx configuration
sudo nano /etc/nginx/sites-available/fl.silakes
```

Add configuration:
```nginx
server {
    server_name fl.silakes.labkesdasumenep.id;
    
    # Max upload size
    client_max_body_size 50M;
    
    # Timeouts for large file processing
    proxy_connect_timeout 600;
    proxy_send_timeout 600;
    proxy_read_timeout 600;
    send_timeout 600;

    location / {
        proxy_pass http://127.0.0.1:5050;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
        
        # Security headers
        add_header X-Frame-Options "SAMEORIGIN" always;
        add_header X-XSS-Protection "1; mode=block" always;
        add_header X-Content-Type-Options "nosniff" always;
        add_header Referrer-Policy "no-referrer-when-downgrade" always;
    }

    # Optional: Rate limiting
    limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
    limit_req zone=api_limit burst=20;

    listen 80;
}
```

Enable site:
```bash
# Create symlink
sudo ln -s /etc/nginx/sites-available/fl.silakes /etc/nginx/sites-enabled/

# Test configuration
sudo nginx -t

# Reload Nginx
sudo systemctl reload nginx
```

### 5. Setup SSL Certificate

```bash
# Get SSL certificate from Let's Encrypt
sudo certbot --nginx -d fl.silakes.labkesdasumenep.id

# Follow prompts and select redirect HTTP to HTTPS

# Auto-renewal test
sudo certbot renew --dry-run
```

### 6. Configure Firewall

```bash
# Allow necessary ports
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 80/tcp    # HTTP
sudo ufw allow 443/tcp   # HTTPS

# Block direct access to app port
sudo ufw deny 5050/tcp

# Enable firewall
sudo ufw enable
sudo ufw status
```

## ✅ Verification

### Test Health Endpoint
```bash
curl https://fl.silakes.labkesdasumenep.id/health
```

Expected response:
```json
{
  "status": "healthy",
  "service": "SiLAKES File Utility API",
  "version": "1.1"
}
```

### Test Compression (with API Key)
```bash
curl -X POST \
  https://fl.silakes.labkesdasumenep.id/api/v1/pdf/compress \
  -H "X-API-Key: your_secret_key" \
  -F "file=@test.pdf" \
  -F "max_size_kb=100" \
  -o compressed_test.pdf
```

## 🔄 Maintenance

### View Logs
```bash
# Docker logs
docker logs silakes_fl_container -f

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Update Application
```bash
cd /var/www/silakes-fl-api

# Pull latest changes
git pull origin main

# Rebuild and restart
docker-compose down
docker-compose build --no-cache
docker-compose up -d

# Or with docker directly
docker stop silakes_fl_container
docker rm silakes_fl_container
docker build -t silakes-fl-api .
docker run -d \
  -p 5050:5050 \
  --name silakes_fl_container \
  --restart always \
  -e SILAKES_SECRET_KEY="your_secret_key" \
  silakes-fl-api
```

### Cleanup Old Files
```bash
# Clean old uploads (optional, cron job)
find /var/www/silakes-fl-api/uploads -type f -mtime +1 -delete

# Clean Docker
docker system prune -a
```

### Backup
```bash
# Backup configuration
tar -czf silakes-fl-backup-$(date +%Y%m%d).tar.gz \
  /var/www/silakes-fl-api/.env \
  /etc/nginx/sites-available/fl.silakes

# Backup Docker image
docker save silakes-fl-api > silakes-fl-api-backup.tar
```

## 📊 Monitoring

### Setup Log Rotation
```bash
sudo nano /etc/logrotate.d/silakes-fl
```

Add:
```
/var/log/nginx/fl.silakes.*.log {
    daily
    missingok
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 www-data adm
    sharedscripts
    postrotate
        systemctl reload nginx > /dev/null 2>&1
    endscript
}
```

### Health Check Script
```bash
#!/bin/bash
# /usr/local/bin/check-silakes-fl.sh

HEALTH_URL="https://fl.silakes.labkesdasumenep.id/health"
RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" $HEALTH_URL)

if [ "$RESPONSE" != "200" ]; then
    echo "Service is down! Restarting..."
    docker restart silakes_fl_container
    # Send notification (email/telegram/etc)
fi
```

Add to crontab:
```bash
crontab -e
# Add line:
*/5 * * * * /usr/local/bin/check-silakes-fl.sh
```

## 🔒 Security Best Practices

1. **Never commit .env file** to version control
2. **Rotate API keys** regularly
3. **Keep Docker images updated**
4. **Monitor logs** for suspicious activity
5. **Use strong firewall rules**
6. **Enable fail2ban** for SSH
7. **Regular backups** of configuration

## 🐛 Troubleshooting

### Container won't start
```bash
# Check logs
docker logs silakes_fl_container

# Check if port is in use
sudo lsof -i :5050

# Restart Docker service
sudo systemctl restart docker
```

### Nginx errors
```bash
# Test configuration
sudo nginx -t

# Check error log
sudo tail -100 /var/log/nginx/error.log
```

### High memory usage
```bash
# Check container stats
docker stats silakes_fl_container

# Restart container
docker restart silakes_fl_container
```

### Upload fails
- Check `client_max_body_size` in Nginx
- Check `MAX_CONTENT_LENGTH` in .env
- Check disk space: `df -h`

## 📞 Support

Untuk bantuan deployment, hubungi:
- Tim IT Labkesda Sumenep
- Email: it@labkesdasumenep.id

---

**Last Updated:** May 2024
