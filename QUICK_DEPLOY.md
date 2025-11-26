# 🚀 Quick Deploy Guide - Port 5050

Panduan singkat deployment API ke VPS di port 5050.

---

## 📤 STEP 1: Push ke GitHub (Di Windows)

### 1.1 Buat Repository di GitHub
- Buka: https://github.com/new
- Nama: `silakes-fl-api`
- Private/Public: **Private** (recommended)
- Klik: **Create repository**

### 1.2 Edit Script Push
Edit file `git-push-pertama.bat`, ubah:
```batch
set GITHUB_USERNAME=your_github_username
set REPO_NAME=silakes-fl-api
```

### 1.3 Jalankan Script
```cmd
cd "D:\Project Web\Fl\silakes-fl-api"
git init
git config user.name "Nama Anda"
git config user.email "email@anda.com"
git-push-pertama.bat
```

---

## 📥 STEP 2: Deploy ke VPS (Di Linux)

### 2.1 Koneksi SSH
```bash
ssh root@IP_VPS_ANDA
```

### 2.2 Install Docker (One-liner)
```bash
curl -fsSL https://get.docker.com | sh && sudo apt install -y docker-compose git
```

### 2.3 Clone dan Setup
```bash
# Clone repository
cd /var/www
git clone https://github.com/USERNAME/silakes-fl-api.git
cd silakes-fl-api

# Setup environment
cp .env.example .env
nano .env
```

**Edit file .env:**
```env
SILAKES_SECRET_KEY=buatKeyYangKuatDanPanjang123456789
FLASK_ENV=production
MAX_CONTENT_LENGTH=52428800
UPLOAD_FOLDER=uploads
```
Save: `Ctrl+X` → `Y` → `Enter`

### 2.4 Deploy dengan Docker
```bash
# Buat folder uploads
mkdir -p uploads

# Start aplikasi
docker-compose up -d

# Cek status
docker-compose ps
docker-compose logs
```

### 2.5 Buka Port 5050
```bash
sudo ufw allow 5050/tcp
sudo ufw reload
```

---

## ✅ STEP 3: Testing

### 3.1 Health Check
```bash
curl http://localhost:5050/health
```

Expected:
```json
{"status":"healthy","service":"SiLAKES File Utility API","version":"1.1"}
```

### 3.2 Test dari Luar VPS
Dari komputer Anda:
```bash
curl http://IP_VPS:5050/health
```

### 3.3 Test Compress PDF
```bash
curl -X POST http://IP_VPS:5050/api/v1/pdf/compress \
  -H "X-API-Key: buatKeyYangKuatDanPanjang123456789" \
  -F "file=@test.pdf" \
  -F "target_size_kb=500" \
  -o result.pdf
```

---

## 🔄 Update Aplikasi (Future)

Ketika ada perubahan code:

### Di Local (Push)
```cmd
git add .
git commit -m "Update: deskripsi perubahan"
git push origin main
```

### Di VPS (Pull & Restart)
```bash
cd /var/www/silakes-fl-api
git pull origin main
docker-compose down
docker-compose build
docker-compose up -d
```

**Atau gunakan script otomatis:**
```bash
chmod +x deploy.sh
./deploy.sh
```

---

## 🔧 Commands Penting

### Lihat Logs
```bash
docker-compose logs -f
```

### Restart Container
```bash
docker-compose restart
```

### Stop Container
```bash
docker-compose down
```

### Cek Resource
```bash
docker stats silakes_fl_container
```

### Masuk ke Container
```bash
docker exec -it silakes_fl_container /bin/bash
```

---

## 🆘 Troubleshooting Cepat

### Port 5050 sudah digunakan?
```bash
sudo lsof -i :5050
sudo kill -9 PID
```

### Container crash?
```bash
docker-compose logs --tail 100
```

### Permission denied uploads?
```bash
sudo chmod 755 uploads
sudo chown -R 1000:1000 uploads
```

### Curl tidak bisa hit API?
```bash
# Cek firewall
sudo ufw status

# Cek container status
docker ps -a

# Cek dari dalam container
docker exec silakes_fl_container curl http://localhost:5050/health
```

---

## 📝 Endpoint Summary

| Method | Endpoint | Header | Body |
|--------|----------|--------|------|
| GET | `/health` | - | - |
| POST | `/api/v1/pdf/compress` | X-API-Key | file, target_size_kb |
| POST | `/api/v1/pdf/merge` | X-API-Key | files[] |
| POST | `/api/v1/image/compress` | X-API-Key | file, quality |

**Base URL:** `http://IP_VPS:5050`

---

## 🎯 Next Steps (Opsional)

1. **Setup Nginx Reverse Proxy** → Lihat file `nginx.conf`
2. **Setup SSL/HTTPS** → `sudo certbot --nginx`
3. **Setup Domain** → Point A record ke IP VPS
4. **Setup Monitoring** → Prometheus/Grafana
5. **Setup Backup** → Cron job untuk backup uploads

---

**Catatan:**
- API Key harus disimpan aman, jangan di-commit ke GitHub
- Port 5050 harus terbuka di firewall VPS
- Gunakan HTTPS untuk production (jangan langsung expose port 5050)

**Support:** Lihat file `PANDUAN_DEPLOYMENT.md` untuk panduan lengkap.
