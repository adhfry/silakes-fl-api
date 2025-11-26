# SiLAKES File Utility API

Microservice untuk utilitas file (kompresi, merge, split) untuk Sistem Informasi Laboratorium Kesehatan Daerah Sumenep.

## 📋 Deskripsi

SiLAKES File Utility adalah microservice berbasis Python Flask yang menyediakan API untuk:
- ✅ Kompresi PDF cerdas dengan target ukuran spesifik
- ✅ Penggabungan (merge) multiple PDF
- ✅ Kompresi gambar (JPG/PNG)
- 🔜 Split PDF (future)
- 🔜 OCR & Watermarking (future)

## 🏗️ Arsitektur

```
[Client/Browser (Vue.js)]
         ↓
[Backend Laravel API]
         ↓ (Forward with API Key)
[Microservice Python Flask] ← Anda di sini
         ↓
[Ghostscript/PyMuPDF/Pillow]
         ↓
[Return Processed File]
```

## 🚀 Fitur Utama

### 1. Smart PDF Compression
Menggunakan algoritma iteratif 4-level:
- **Level 1**: Ghostscript /ebook (150 DPI)
- **Level 2**: Ghostscript /screen (72 DPI)
- **Level 3**: Aggressive Downsampling (72 DPI custom)
- **Level 4**: Force Grayscale + Low Quality

Sistem secara otomatis memilih level kompresi terendah yang memenuhi target ukuran.

### 2. PDF Merge
Menggabungkan multiple PDF menjadi satu dokumen.

### 3. Image Compression
Kompresi gambar dengan kontrol kualitas dan resize otomatis.

## 📦 Instalasi

### Prerequisites
- Python 3.9+
- Ghostscript (untuk kompresi PDF)
- Docker (optional, recommended)

### Opsi 1: Manual Installation

```bash
# Clone/Copy project
cd /path/to/project

# Create virtual environment (RECOMMENDED)
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\Activate.ps1
# Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Ghostscript (Linux)
sudo apt-get install ghostscript

# Setup environment
cp .env.example .env
nano .env  # Edit SILAKES_SECRET_KEY

# Run development server
python app.py
```

### Opsi 2: Docker (RECOMMENDED)

```bash
# Build image
docker build -t silakes-fl-api .

# Run container
docker run -d \
  -p 5050:5050 \
  --name silakes_fl_container \
  --restart always \
  -e SILAKES_SECRET_KEY="your_secret_key_here" \
  silakes-fl-api

# Check logs
docker logs silakes_fl_container

# Stop container
docker stop silakes_fl_container

# Remove container
docker rm silakes_fl_container
```

## 🔧 Konfigurasi

### Environment Variables (.env)

```env
SILAKES_SECRET_KEY=your_very_secret_key_here
FLASK_ENV=production
MAX_CONTENT_LENGTH=52428800
UPLOAD_FOLDER=uploads
```

### Nginx Configuration

```nginx
server {
    server_name fl.silakes.labkesdasumenep.id;
    client_max_body_size 50M;

    location / {
        proxy_pass http://127.0.0.1:5050;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        add_header X-Frame-Options "SAMEORIGIN";
        add_header X-XSS-Protection "1; mode=block";
    }

    listen 443 ssl;
    # SSL certificates managed by Certbot
}
```

## 📚 API Documentation

### Base URL
```
https://fl.silakes.labkesdasumenep.id
```

### Authentication
Semua endpoint (kecuali `/health`) memerlukan header:
```
X-API-Key: your_secret_key
```

---

### 1. Health Check

**Endpoint:** `GET /health`

**Response:**
```json
{
  "status": "healthy",
  "service": "SiLAKES File Utility API",
  "version": "1.1"
}
```

---

### 2. Compress PDF

**Endpoint:** `POST /api/v1/pdf/compress`

**Headers:**
```
X-API-Key: your_secret_key
Content-Type: multipart/form-data
```

**Body (form-data):**
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| file | File | Yes | - | PDF file to compress |
| max_size_kb | Integer | No | 100 | Target size in KB |

**Response:**
- Success: PDF file (application/pdf)
- Headers:
  - `X-Original-Size-KB`: Original file size
  - `X-Compressed-Size-KB`: Compressed file size
  - `X-Compression-Level`: Level used (level1_ebook, level2_screen, etc.)

**Example (cURL):**
```bash
curl -X POST \
  https://fl.silakes.labkesdasumenep.id/api/v1/pdf/compress \
  -H "X-API-Key: your_secret_key" \
  -F "file=@document.pdf" \
  -F "max_size_kb=50" \
  -o compressed.pdf
```

---

### 3. Merge PDF

**Endpoint:** `POST /api/v1/pdf/merge`

**Headers:**
```
X-API-Key: your_secret_key
Content-Type: multipart/form-data
```

**Body (form-data):**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| files | File[] | Yes | Multiple PDF files (minimum 2) |

**Response:**
- Success: Merged PDF file (application/pdf)
- Headers:
  - `X-Merged-Size-KB`: Final merged file size
  - `X-Total-Pages`: Total pages in merged document
  - `X-Files-Merged`: Number of files merged

**Example (cURL):**
```bash
curl -X POST \
  https://fl.silakes.labkesdasumenep.id/api/v1/pdf/merge \
  -H "X-API-Key: your_secret_key" \
  -F "files=@document1.pdf" \
  -F "files=@document2.pdf" \
  -F "files=@document3.pdf" \
  -o merged.pdf
```

---

### 4. Compress Image

**Endpoint:** `POST /api/v1/image/compress`

**Headers:**
```
X-API-Key: your_secret_key
Content-Type: multipart/form-data
```

**Body (form-data):**
| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| file | File | Yes | - | Image file (JPG/PNG) |
| quality | Integer | No | 60 | JPEG quality (0-100) |
| max_width | Integer | No | 800 | Maximum width in pixels |

**Response:**
- Success: Compressed JPEG file (image/jpeg)
- Headers:
  - `X-Original-Size-KB`: Original file size
  - `X-Compressed-Size-KB`: Compressed file size
  - `X-Quality`: Quality used

**Example (cURL):**
```bash
curl -X POST \
  https://fl.silakes.labkesdasumenep.id/api/v1/image/compress \
  -H "X-API-Key: your_secret_key" \
  -F "file=@photo.jpg" \
  -F "quality=70" \
  -F "max_width=1024" \
  -o compressed.jpg
```

---

## 🔒 Keamanan

1. **API Key Authentication**: Semua request memerlukan valid API key
2. **Port Isolation**: Port 5050 hanya accessible via localhost
3. **Nginx Reverse Proxy**: Public access hanya melalui HTTPS (port 443)
4. **File Size Limit**: Default 50MB per request
5. **Auto Cleanup**: Temporary files automatically deleted after processing

## 📊 Use Case Example

### Skenario: Upload SK Kepegawaian
1. User upload SK Pangkat scan (4.2 MB)
2. Vue.js frontend kirim ke Laravel backend
3. Laravel forward ke Flask API dengan max_size_kb=100
4. Flask API proses:
   - Level 1: 500 KB ❌
   - Level 2: 120 KB ❌
   - Level 3: 92 KB ✅
5. Flask return file 92 KB
6. Laravel simpan ke storage
7. User dapat notifikasi sukses

## 🛠️ Development

### Project Structure
```
silakes-fl-api/
├── app.py              # Flask application entry point
├── Dockerfile          # Docker configuration
├── requirements.txt    # Python dependencies
├── .env.example        # Environment template
├── core/
│   ├── __init__.py
│   ├── compressor.py   # Compression logic
│   ├── merger.py       # PDF merge/split logic
│   └── utils.py        # Helper functions
└── uploads/            # Temporary files (auto-cleanup)
```

### Running Tests
```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=core --cov-report=html
```

## 🗺️ Roadmap

- [x] Q2 2024: Basic PDF compression & merge
- [x] Q2 2024: Docker support
- [ ] Q3 2024: Image processing API
- [ ] Q4 2024: OCR (Tesseract integration)
- [ ] Q1 2025: Digital watermarking & QR codes

## 📝 License

Proprietary - Dinas Kesehatan Kabupaten Sumenep

## 👥 Contact

- **Project**: SiLAKES (Sistem Informasi Labkesda Sumenep)
- **Domain**: fl.silakes.labkesdasumenep.id
- **Version**: 1.1

---

**Dibuat dengan ❤️ untuk Labkesda Sumenep**
