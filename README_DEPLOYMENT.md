# 🚀 Panduan Deployment - SiLAKES File Utility API

> **Target:** Deploy aplikasi ke GitHub dan VPS pada port **5050**

---

## 📚 File Panduan yang Tersedia

| File | Deskripsi | Untuk Siapa |
|------|-----------|-------------|
| **MULAI_DISINI.txt** | 🎯 **MULAI DARI SINI!** Panduan ringkas dan langsung | Pemula |
| **QUICK_DEPLOY.md** | Panduan cepat step-by-step | Yang ingin cepat deploy |
| **PANDUAN_DEPLOYMENT.md** | Panduan lengkap + troubleshooting detail | Yang ingin mengerti detail |
| **ALUR_DEPLOYMENT.txt** | Diagram alur visual deployment | Yang suka visualisasi |
| **CHECKLIST_DEPLOYMENT.md** | Checklist untuk memastikan tidak ada yang terlewat | QA/Testing |

---

## ⚡ Quick Start (3 Langkah Utama)

### 1️⃣ Push ke GitHub (5-10 menit)
```bash
# Edit git-push-pertama.bat terlebih dahulu!
cd "D:\Project Web\Fl\silakes-fl-api"
git init
git config user.name "Nama Anda"
git config user.email "email@anda.com"
git-push-pertama.bat
```

### 2️⃣ Deploy ke VPS (15-20 menit)
```bash
# SSH ke VPS
ssh root@IP_VPS

# Install Docker & Git
curl -fsSL https://get.docker.com | sh
sudo apt install -y docker-compose git

# Clone & Setup
cd /var/www
git clone https://github.com/USERNAME/silakes-fl-api.git
cd silakes-fl-api
cp .env.example .env
nano .env  # Edit konfigurasi

# Deploy
mkdir -p uploads
docker-compose up -d
sudo ufw allow 5050/tcp
```

### 3️⃣ Test API (2 menit)
```bash
# Test dari VPS
curl http://localhost:5050/health

# Test dari komputer Anda
curl http://IP_VPS:5050/health
```

---

## 📦 File Penting untuk Deployment

### Konfigurasi
- `Dockerfile` - Konfigurasi Docker image
- `docker-compose.yml` - Orchestrasi container (port 5050)
- `.env.example` - Template environment variables
- `.gitignore` - File yang tidak di-commit ke GitHub

### Scripts
- `git-push-pertama.bat` - Script otomatis push ke GitHub (Windows)
- `deploy.sh` - Script otomatis update aplikasi di VPS (Linux)
- `nginx.conf` - Konfigurasi reverse proxy (opsional)

### Dokumentasi
- Semua file MD dan TXT di atas

---

## 🔧 Konfigurasi Port 5050

Port 5050 sudah dikonfigurasi di:

1. **Dockerfile** (line 24):
   ```dockerfile
   EXPOSE 5050
   ```

2. **docker-compose.yml** (line 9):
   ```yaml
   ports:
     - "5050:5050"
   ```

3. **Gunicorn command** (Dockerfile line 27):
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5050 app:app
   ```

Tidak perlu diubah lagi, **sudah siap digunakan!**

---

## 🔐 Keamanan

### Wajib Dilakukan:
- ✅ Set `SILAKES_SECRET_KEY` dengan key yang kuat (min 32 karakter)
- ✅ Jangan commit file `.env` ke GitHub
- ✅ Set repository GitHub sebagai **Private**
- ✅ Gunakan HTTPS untuk production (setup Nginx + SSL)

### File .env Contoh:
```env
SILAKES_SECRET_KEY=buatKeyYangSangatKuatDanPanjangMinimal32Karakter123
FLASK_ENV=production
MAX_CONTENT_LENGTH=52428800
UPLOAD_FOLDER=uploads
```

---

## 🔄 Workflow Update

### Push Changes dari Local:
```bash
git add .
git commit -m "Update: deskripsi perubahan"
git push origin main
```

### Pull & Restart di VPS:
```bash
cd /var/www/silakes-fl-api
./deploy.sh  # Otomatis pull, rebuild, restart
```

Atau manual:
```bash
git pull origin main
docker-compose down
docker-compose build
docker-compose up -d
```

---

## 🆘 Troubleshooting Cepat

### Port 5050 sudah digunakan
```bash
sudo lsof -i :5050
sudo kill -9 PID
```

### Container tidak start
```bash
docker-compose logs
```

### Permission denied
```bash
sudo chmod 755 uploads
sudo chown -R 1000:1000 uploads
```

### API Key tidak diterima
Pastikan header request: `X-API-Key: your_secret_key`

---

## 📊 Endpoint API

| Method | Endpoint | Auth | Body |
|--------|----------|------|------|
| GET | `/health` | ❌ | - |
| POST | `/api/v1/pdf/compress` | ✅ | file, target_size_kb |
| POST | `/api/v1/pdf/merge` | ✅ | files[] |
| POST | `/api/v1/image/compress` | ✅ | file, quality |

**Base URL:** `http://IP_VPS:5050`

**Auth Header:** `X-API-Key: your_secret_key`

---

## 🎯 Langkah Selanjutnya (Opsional)

Setelah berhasil deploy di port 5050:

1. **Setup Nginx Reverse Proxy**
   - Akses melalui domain
   - Load balancing (jika perlu)
   - Lihat file: `nginx.conf`

2. **Setup SSL/HTTPS**
   - Keamanan data transfer
   - Required untuk production
   - `sudo certbot --nginx`

3. **Setup Monitoring**
   - Health check otomatis
   - Alert jika service down
   - Log management

4. **Setup Backup**
   - Backup uploads folder
   - Backup konfigurasi
   - Cron job otomatis

---

## 📞 Bantuan

Jika mengalami masalah:

1. **Baca dokumentasi lengkap:** `PANDUAN_DEPLOYMENT.md`
2. **Cek logs:** `docker-compose logs -f`
3. **Cek checklist:** `CHECKLIST_DEPLOYMENT.md`
4. **Lihat contoh API:** `API_EXAMPLES.md`

---

## ✅ Verifikasi Deployment Berhasil

Deployment berhasil jika:

- ✅ Health endpoint return 200: `curl http://IP_VPS:5050/health`
- ✅ Response JSON valid
- ✅ Container status: running (`docker ps`)
- ✅ Logs tidak ada error critical
- ✅ Test compress PDF berhasil

---

## 📈 Spesifikasi Teknis

- **Language:** Python 3.9
- **Framework:** Flask 3.0
- **WSGI Server:** Gunicorn (4 workers)
- **Container:** Docker
- **Port:** 5050 (internal & external)
- **Max Upload:** 50MB
- **Processing Engine:** Ghostscript + PyMuPDF + Pillow

---

## 📝 Changelog Deployment

- **2025-11-26:** Initial deployment setup
  - Konfigurasi Docker untuk port 5050
  - Script push ke GitHub
  - Script deploy otomatis
  - Dokumentasi lengkap

---

**Ready to Deploy? Mulai dari file `MULAI_DISINI.txt`! 🚀**

Good luck! 🎉
