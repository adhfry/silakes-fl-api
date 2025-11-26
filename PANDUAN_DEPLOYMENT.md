# 📦 Panduan Deployment ke GitHub dan VPS

## 🎯 Overview
Panduan lengkap untuk:
1. Push project ke GitHub
2. Pull dan deploy di VPS
3. Konfigurasi untuk berjalan di port 5050

---

## 📋 Tahap 1: Persiapan Local

### 1.1 Pastikan File Penting Ada
```bash
# Cek file-file ini ada:
- .gitignore
- .env.example
- Dockerfile
- docker-compose.yml
- requirements.txt
- README.md
```

### 1.2 Periksa .gitignore
File `.gitignore` harus berisi:
```
.env
.venv/
__pycache__/
*.pyc
uploads/*
!uploads/.gitkeep
*.pdf
!test_*.pdf
```

---

## 📤 Tahap 2: Push ke GitHub

### 2.1 Inisialisasi Git (Jika Belum)
```bash
cd "D:\Project Web\Fl\silakes-fl-api"
git init
git config user.name "Nama Anda"
git config user.email "email@anda.com"
```

### 2.2 Buat Repository di GitHub
1. Buka https://github.com/new
2. Nama repository: `silakes-fl-api` (atau sesuai keinginan)
3. Set sebagai **Private** (karena ada konfigurasi sensitive)
4. Jangan centang "Initialize with README" (sudah ada)
5. Klik **Create repository**

### 2.3 Push ke GitHub
```bash
# Tambahkan semua file
git add .

# Commit pertama
git commit -m "Initial commit: SiLAKES File Utility API"

# Tambahkan remote (ganti USERNAME dan REPO_NAME)
git remote add origin https://github.com/USERNAME/REPO_NAME.git

# Push ke GitHub
git branch -M main
git push -u origin main
```

### 2.4 Verifikasi
Buka browser ke `https://github.com/USERNAME/REPO_NAME` dan pastikan semua file ter-upload.

---

## 🖥️ Tahap 3: Deploy ke VPS

### 3.1 Koneksi ke VPS
```bash
ssh user@ip_vps_anda
# Contoh: ssh root@103.123.45.67
```

### 3.2 Install Prerequisites di VPS
```bash
# Update sistem
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo apt install docker-compose -y

# Install Git
sudo apt install git -y

# Verifikasi instalasi
docker --version
docker-compose --version
git --version
```

### 3.3 Clone Repository dari GitHub
```bash
# Buat direktori project
mkdir -p /var/www
cd /var/www

# Clone repository (ganti dengan URL repo Anda)
git clone https://github.com/USERNAME/REPO_NAME.git silakes-fl-api

# Masuk ke direktori
cd silakes-fl-api
```

### 3.4 Konfigurasi Environment
```bash
# Copy file .env dari example
cp .env.example .env

# Edit file .env
nano .env
```

Isi file `.env`:
```env
SILAKES_SECRET_KEY=rahasia_api_key_yang_kuat_123
FLASK_ENV=production
MAX_CONTENT_LENGTH=52428800
UPLOAD_FOLDER=uploads
```

Tekan `Ctrl+X`, lalu `Y`, lalu `Enter` untuk save.

### 3.5 Buat Folder Uploads
```bash
mkdir -p uploads
chmod 755 uploads
```

---

## 🚀 Tahap 4: Deploy dengan Docker

### 4.1 Build Docker Image
```bash
docker build -t silakes-fl-api:latest .
```

### 4.2 Jalankan Container
```bash
# Menggunakan docker run
docker run -d \
  --name silakes-fl-api \
  --restart unless-stopped \
  -p 5050:5050 \
  -v $(pwd)/uploads:/app/uploads \
  --env-file .env \
  silakes-fl-api:latest
```

**ATAU menggunakan docker-compose (Lebih Mudah):**
```bash
docker-compose up -d
```

### 4.3 Verifikasi Container Berjalan
```bash
# Cek status container
docker ps

# Cek logs
docker logs silakes-fl-api

# Test health check
curl http://localhost:5050/health
```

---

## 🔧 Tahap 5: Konfigurasi Firewall & Reverse Proxy

### 5.1 Buka Port 5050 (Firewall)
```bash
# UFW (Ubuntu)
sudo ufw allow 5050/tcp
sudo ufw reload

# Atau Firewalld (CentOS)
sudo firewall-cmd --permanent --add-port=5050/tcp
sudo firewall-cmd --reload
```

### 5.2 Setup Nginx Reverse Proxy (Opsional tapi Recommended)
```bash
# Install Nginx
sudo apt install nginx -y

# Buat konfigurasi
sudo nano /etc/nginx/sites-available/silakes-fl-api
```

Isi konfigurasi Nginx:
```nginx
server {
    listen 80;
    server_name api.silakes.yourdomain.com;  # Ganti dengan domain Anda

    client_max_body_size 50M;

    location / {
        proxy_pass http://localhost:5050;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 300;
        proxy_connect_timeout 300;
        proxy_send_timeout 300;
    }
}
```

Aktifkan konfigurasi:
```bash
sudo ln -s /etc/nginx/sites-available/silakes-fl-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 5.3 Setup SSL dengan Let's Encrypt (Opsional)
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d api.silakes.yourdomain.com
```

---

## 🧪 Tahap 6: Testing API

### 6.1 Test Health Check
```bash
# Langsung ke port 5050
curl http://ip_vps:5050/health

# Atau melalui domain (jika pakai Nginx)
curl http://api.silakes.yourdomain.com/health
```

Expected response:
```json
{
  "status": "healthy",
  "service": "SiLAKES File Utility API",
  "version": "1.1"
}
```

### 6.2 Test Compress PDF
```bash
curl -X POST http://ip_vps:5050/api/v1/pdf/compress \
  -H "X-API-Key: rahasia_api_key_yang_kuat_123" \
  -F "file=@test.pdf" \
  -F "target_size_kb=500" \
  -o compressed.pdf
```

---

## 🔄 Tahap 7: Update Aplikasi (Pull Changes)

Ketika ada perubahan code dan ingin update di VPS:

```bash
# Koneksi ke VPS
ssh user@ip_vps

# Masuk ke direktori project
cd /var/www/silakes-fl-api

# Pull perubahan dari GitHub
git pull origin main

# Rebuild dan restart container
docker-compose down
docker-compose build
docker-compose up -d

# Atau jika pakai docker run:
docker stop silakes-fl-api
docker rm silakes-fl-api
docker build -t silakes-fl-api:latest .
docker run -d --name silakes-fl-api --restart unless-stopped -p 5050:5050 -v $(pwd)/uploads:/app/uploads --env-file .env silakes-fl-api:latest
```

---

## 📊 Management Commands

### Melihat Logs
```bash
# Real-time logs
docker logs -f silakes-fl-api

# Last 100 lines
docker logs --tail 100 silakes-fl-api
```

### Restart Container
```bash
docker restart silakes-fl-api
```

### Stop Container
```bash
docker stop silakes-fl-api
```

### Remove Container
```bash
docker stop silakes-fl-api
docker rm silakes-fl-api
```

### Masuk ke Container (Debugging)
```bash
docker exec -it silakes-fl-api /bin/bash
```

### Cleanup Uploads Folder
```bash
# Di VPS
cd /var/www/silakes-fl-api
docker exec silakes-fl-api find /app/uploads -type f -mtime +7 -delete
```

---

## 🔐 Security Checklist

- ✅ Gunakan API Key yang kuat (min 32 karakter random)
- ✅ Jangan commit file `.env` ke GitHub
- ✅ Set repository GitHub sebagai Private jika berisi data sensitif
- ✅ Gunakan HTTPS/SSL untuk production (Let's Encrypt)
- ✅ Batasi akses port hanya dari IP tertentu jika perlu
- ✅ Backup database dan uploads secara berkala
- ✅ Update sistem dan dependencies secara regular

---

## 🆘 Troubleshooting

### Container tidak mau start
```bash
docker logs silakes-fl-api
# Periksa error di logs
```

### Port 5050 sudah digunakan
```bash
# Cek proses yang menggunakan port
sudo lsof -i :5050
# Kill proses jika perlu
sudo kill -9 PID
```

### Permission denied di uploads folder
```bash
sudo chmod 755 uploads
sudo chown -R 1000:1000 uploads
```

### API Key tidak diterima
Pastikan header request menggunakan:
```
X-API-Key: your_secret_key_here
```

---

## 📞 Support

Jika ada masalah, cek:
1. Logs container: `docker logs silakes-fl-api`
2. Logs Nginx: `sudo tail -f /var/log/nginx/error.log`
3. Status firewall: `sudo ufw status`
4. API Documentation: `API_EXAMPLES.md`

---

**Selamat Deploy! 🎉**
