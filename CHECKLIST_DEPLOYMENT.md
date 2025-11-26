# ✅ Checklist Deployment

## 📋 Persiapan di Local

- [ ] Sudah install Git di komputer
- [ ] Sudah punya akun GitHub
- [ ] File `.env` tidak ter-commit (ada di .gitignore)
- [ ] File sensitive lain tidak ter-commit
- [ ] Semua file sudah lengkap

## 🚀 Push ke GitHub

- [ ] Repository sudah dibuat di GitHub
- [ ] Edit `git-push-pertama.bat` dengan username dan repo name
- [ ] Jalankan `git-push-pertama.bat`
- [ ] Verifikasi di browser GitHub bahwa file sudah ter-upload
- [ ] Repository di-set Private (jika perlu)

## 🖥️ Setup VPS

- [ ] Sudah punya akses SSH ke VPS
- [ ] Docker sudah terinstall di VPS
- [ ] Docker Compose sudah terinstall di VPS
- [ ] Git sudah terinstall di VPS
- [ ] Port 5050 terbuka di firewall
- [ ] (Opsional) Domain sudah di-pointing ke IP VPS

## 📥 Deploy Aplikasi

- [ ] Repository sudah di-clone ke VPS
- [ ] File `.env` sudah dibuat dan dikonfigurasi
- [ ] API Key sudah di-set dengan kuat
- [ ] Folder `uploads` sudah dibuat dengan permission yang benar
- [ ] Docker image berhasil di-build
- [ ] Container berhasil berjalan
- [ ] Health check API berhasil (`/health` return 200)

## 🔧 Konfigurasi Tambahan

- [ ] (Opsional) Nginx reverse proxy sudah dikonfigurasi
- [ ] (Opsional) SSL/HTTPS sudah dikonfigurasi dengan Let's Encrypt
- [ ] Firewall sudah dikonfigurasi dengan benar
- [ ] Container di-set untuk auto-restart (`restart: unless-stopped`)

## 🧪 Testing

- [ ] Test endpoint `/health` dari browser/curl
- [ ] Test endpoint compress PDF dengan Postman/curl
- [ ] Test upload file besar (40-50MB)
- [ ] Test API Key validation (dengan dan tanpa key)
- [ ] Cek logs container tidak ada error

## 🔄 Update Workflow

- [ ] Script `deploy.sh` sudah executable: `chmod +x deploy.sh`
- [ ] Test workflow update: edit code → push → pull di VPS → restart
- [ ] Setup cron job untuk cleanup uploads (opsional)

## 📊 Monitoring

- [ ] Setup monitoring logs: `docker logs -f silakes-fl-api`
- [ ] Setup alert jika container down (opsional)
- [ ] Setup backup untuk data penting
- [ ] Dokumentasi endpoint sudah dibagikan ke tim

## 🔐 Security

- [ ] API Key minimal 32 karakter, random
- [ ] File `.env` tidak pernah di-commit
- [ ] Repository GitHub di-set Private (untuk production)
- [ ] HTTPS aktif (jika pakai domain)
- [ ] Firewall hanya allow port yang diperlukan
- [ ] Regular update dependencies dan sistem

---

## 🎯 Quick Start Commands

### Di Local (Windows):
```cmd
cd "D:\Project Web\Fl\silakes-fl-api"
git-push-pertama.bat
```

### Di VPS (Linux):
```bash
# Install Docker & Git
curl -fsSL https://get.docker.com -o get-docker.sh && sudo sh get-docker.sh
sudo apt install docker-compose git -y

# Clone & Deploy
cd /var/www
git clone https://github.com/USERNAME/REPO_NAME.git silakes-fl-api
cd silakes-fl-api
cp .env.example .env
nano .env  # Edit konfigurasi
docker-compose up -d

# Test
curl http://localhost:5050/health
```

### Update Aplikasi:
```bash
cd /var/www/silakes-fl-api
./deploy.sh
```

---

**Catatan Penting:**
- Ganti `USERNAME` dan `REPO_NAME` dengan yang sesuai
- Ganti `SILAKES_SECRET_KEY` di file `.env` dengan key yang kuat
- Backup file `.env` di tempat aman, jangan sampai hilang
