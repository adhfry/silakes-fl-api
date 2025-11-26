# Quick Start Guide

Panduan cepat untuk memulai menggunakan SiLAKES File Utility API.

## 🚀 Quick Start (5 Menit)

### Untuk Development (Local)

```bash
# 1. Masuk ke direktori project
cd silakes-fl-api

# 2. Install dependencies Python
pip install -r requirements.txt

# 3. Setup environment
cp .env.example .env
# Edit .env dan set SILAKES_SECRET_KEY

# 4. Jalankan aplikasi
python app.py
```

Server akan berjalan di `http://localhost:5050`

### Untuk Production (Docker)

```bash
# 1. Masuk ke direktori project
cd silakes-fl-api

# 2. Setup environment
cp .env.example .env
nano .env  # Edit SILAKES_SECRET_KEY

# 3. Build dan run dengan Docker
docker-compose up -d

# 4. Check status
docker-compose logs -f
```

Server akan berjalan di `http://localhost:5050`

## ✅ Test API

### 1. Health Check (Tanpa API Key)
```bash
curl http://localhost:5050/health
```

### 2. Test dengan API Key
```bash
# Set API key
export API_KEY="your_secret_key_from_env"

# Test compress PDF
curl -X POST http://localhost:5050/api/v1/pdf/compress \
  -H "X-API-Key: $API_KEY" \
  -F "file=@test.pdf" \
  -F "max_size_kb=100" \
  -o compressed.pdf
```

### 3. Run Test Script
```bash
# Install requests jika belum
pip install requests

# Run test
python test_api.py

# Test dengan file PDF
python test_api.py path/to/test.pdf

# Test merge multiple PDFs
python test_api.py file1.pdf file2.pdf file3.pdf
```

## 📚 Dokumentasi Lengkap

- **README.md** - Dokumentasi utama dan API reference
- **DEPLOYMENT.md** - Panduan deployment production
- **API_EXAMPLES.md** - Contoh penggunaan dalam berbagai bahasa
- **CHANGELOG.md** - Riwayat perubahan versi

## 🔧 Konfigurasi Penting

### Environment Variables (.env)

```env
# API Key untuk autentikasi (WAJIB DIUBAH!)
SILAKES_SECRET_KEY=generate_secure_key_min_32_chars

# Environment mode
FLASK_ENV=production

# Max upload size (bytes) - Default 50MB
MAX_CONTENT_LENGTH=52428800

# Upload folder
UPLOAD_FOLDER=uploads
```

**⚠️ PENTING:** Selalu generate API key yang kuat untuk production!

```bash
# Generate secure key dengan Python
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

## 🔒 Keamanan

1. **Jangan commit .env** ke git
2. **Gunakan HTTPS** di production (setup SSL dengan Certbot)
3. **Block port 5050** dari akses publik (gunakan Nginx reverse proxy)
4. **Rotate API key** secara berkala

## 📊 Monitoring

### Check Container Status
```bash
docker ps
docker stats silakes_fl_container
docker logs silakes_fl_container -f
```

### Check Disk Space
```bash
df -h
du -sh uploads/
```

### Cleanup Old Files
```bash
# Clean uploads older than 1 day
find uploads/ -type f -mtime +1 -delete
```

## 🐛 Troubleshooting

### Port sudah digunakan
```bash
# Check apa yang menggunakan port 5050
sudo lsof -i :5050
# atau
sudo netstat -tulpn | grep 5050

# Ubah port di docker-compose.yml atau app.py
```

### Ghostscript not found
```bash
# Ubuntu/Debian
sudo apt-get install ghostscript

# Check installation
gs --version
```

### Permission denied pada uploads/
```bash
# Fix permissions
chmod 755 uploads/
# atau
sudo chown -R $USER:$USER uploads/
```

### Docker container crashes
```bash
# Check logs
docker logs silakes_fl_container

# Restart container
docker restart silakes_fl_container

# Rebuild
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

## 📞 Bantuan

Jika mengalami masalah:

1. Check logs: `docker logs silakes_fl_container`
2. Test health endpoint: `curl http://localhost:5050/health`
3. Validate .env configuration
4. Check firewall rules: `sudo ufw status`
5. Lihat dokumentasi lengkap di README.md

## 🎯 Next Steps

Setelah berhasil setup:

1. ✅ Integrate dengan Laravel backend
2. ✅ Setup Nginx reverse proxy
3. ✅ Install SSL certificate (Certbot)
4. ✅ Setup monitoring & alerts
5. ✅ Configure backup strategy
6. ✅ Test dengan real production data

---

**Selamat! API siap digunakan! 🎉**

Baca [README.md](README.md) untuk dokumentasi lengkap.
