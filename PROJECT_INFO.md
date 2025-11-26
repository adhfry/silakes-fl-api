# SiLAKES File Utility API - Project Information

## 📁 Project Structure

```
silakes-fl-api/
│
├── 📄 app.py                      # Flask application entry point (Main API)
├── 📄 requirements.txt            # Python dependencies
├── 📄 Dockerfile                  # Docker image configuration
├── 📄 docker-compose.yml          # Docker Compose configuration
├── 📄 .env.example                # Environment variables template
├── 📄 .gitignore                  # Git ignore patterns
├── 📄 .dockerignore               # Docker ignore patterns
│
├── 📁 core/                       # Core application logic
│   ├── __init__.py               # Package initializer
│   ├── compressor.py             # PDF & Image compression logic
│   ├── merger.py                 # PDF merge/split logic
│   └── utils.py                  # Helper utilities
│
├── 📁 uploads/                    # Temporary file storage (auto-cleanup)
│   └── .gitkeep                  # Keep directory in git
│
├── 📄 run.sh                      # Linux/Mac startup script
├── 📄 run.bat                     # Windows startup script
├── 📄 test_api.py                 # API test script
│
└── 📚 Documentation/
    ├── README.md                  # Main documentation & API reference
    ├── QUICKSTART.md              # Quick start guide
    ├── DEPLOYMENT.md              # Production deployment guide
    ├── API_EXAMPLES.md            # Code examples (PHP, JS, Python, Vue)
    ├── CHANGELOG.md               # Version history
    ├── LICENSE                    # Proprietary license
    └── PROJECT_INFO.md            # This file
```

## 🎯 Project Overview

**Name:** SiLAKES File Utility Microservice (FL)  
**Version:** 1.1  
**Purpose:** File processing microservice for SiLAKES (Sistem Informasi Labkesda Sumenep)  
**Domain:** fl.silakes.labkesdasumenep.id  
**Tech Stack:** Python 3.9+, Flask, Ghostscript, PyMuPDF, Pillow, Docker

## ✨ Key Features

### 1. Smart PDF Compression
- **Algorithm:** 4-level iterative compression
- **Target:** Compress to specific size (e.g., 50KB, 100KB)
- **Levels:**
  - Level 1: /ebook (150 DPI) - Light compression
  - Level 2: /screen (72 DPI) - Standard compression
  - Level 3: Aggressive downsampling
  - Level 4: Grayscale + low quality (last resort)

### 2. PDF Operations
- **Merge:** Combine multiple PDFs into one document
- **Split:** Split PDF into multiple files (future)
- **Metadata:** Preserve/modify PDF metadata

### 3. Image Processing
- **Compression:** Quality-based JPEG compression
- **Resize:** Automatic resizing to max width
- **Format conversion:** PNG/HEIC to JPG

## 🔧 Technical Specifications

### API Endpoints

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/health` | GET | No | Health check |
| `/api/v1/pdf/compress` | POST | Yes | Compress PDF |
| `/api/v1/pdf/merge` | POST | Yes | Merge PDFs |
| `/api/v1/image/compress` | POST | Yes | Compress image |

### Dependencies

**Core:**
- Flask 3.0.0 - Web framework
- Gunicorn 21.2.0 - WSGI server
- PyPDF2 3.0.1 - PDF manipulation
- PyMuPDF 1.23.8 - Advanced PDF processing
- Pillow 10.1.0 - Image processing
- python-dotenv 1.0.0 - Environment management

**System:**
- Ghostscript - PDF compression engine
- Docker - Containerization

### Configuration

**Environment Variables:**
```env
SILAKES_SECRET_KEY    # API authentication key (required)
FLASK_ENV             # Environment mode (production/development)
MAX_CONTENT_LENGTH    # Max upload size in bytes (default: 50MB)
UPLOAD_FOLDER         # Temp storage directory (default: uploads)
```

**Server Requirements:**
- OS: Linux (Ubuntu 20.04+) or Windows
- RAM: 2GB minimum, 4GB recommended
- Storage: 10GB minimum
- CPU: 2 cores minimum
- Network: HTTPS with valid SSL certificate

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Client Application                       │
│               (Vue.js Frontend / Mobile App)                 │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ HTTPS (443)
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                   Backend Laravel API                        │
│            (api.silakes.labkesdasumenep.id)                 │
│                                                              │
│  - User authentication & authorization                       │
│  - Business logic & validation                               │
│  - Database operations                                       │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ Internal API (with API Key)
                       │
┌──────────────────────▼──────────────────────────────────────┐
│              Nginx Reverse Proxy (Port 443)                  │
│            (fl.silakes.labkesdasumenep.id)                  │
│                                                              │
│  - SSL/TLS termination                                       │
│  - Rate limiting                                             │
│  - Security headers                                          │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ Proxy to localhost:5050
                       │
┌──────────────────────▼──────────────────────────────────────┐
│         Docker Container: silakes_fl_container               │
│                                                              │
│  ┌────────────────────────────────────────────────────┐     │
│  │           Flask Application (Port 5050)            │     │
│  │                                                    │     │
│  │  ┌──────────────────────────────────────────┐     │     │
│  │  │  API Endpoints                           │     │     │
│  │  │  - /health                               │     │     │
│  │  │  - /api/v1/pdf/compress                  │     │     │
│  │  │  - /api/v1/pdf/merge                     │     │     │
│  │  │  - /api/v1/image/compress                │     │     │
│  │  └──────────────────────────────────────────┘     │     │
│  │                                                    │     │
│  │  ┌──────────────────────────────────────────┐     │     │
│  │  │  Core Processing Modules                 │     │     │
│  │  │  - compressor.py (PDF/Image)             │     │     │
│  │  │  - merger.py (PDF operations)            │     │     │
│  │  │  - utils.py (Helpers)                    │     │     │
│  │  └──────────────────────────────────────────┘     │     │
│  │                                                    │     │
│  │  ┌──────────────────────────────────────────┐     │     │
│  │  │  External Tools                          │     │     │
│  │  │  - Ghostscript (gs)                      │     │     │
│  │  │  - PyMuPDF (fitz)                        │     │     │
│  │  │  - Pillow (PIL)                          │     │     │
│  │  └──────────────────────────────────────────┘     │     │
│  └────────────────────────────────────────────────────┘     │
│                                                              │
│  Volume: ./uploads (temporary file storage)                  │
└──────────────────────────────────────────────────────────────┘
```

## 🔐 Security Features

1. **API Key Authentication** - All endpoints protected (except /health)
2. **Port Isolation** - App port only accessible via localhost
3. **HTTPS Only** - SSL/TLS encryption via Nginx
4. **File Validation** - Type and size checks
5. **Automatic Cleanup** - Temp files removed after processing
6. **Security Headers** - X-Frame-Options, XSS-Protection, etc.
7. **Rate Limiting** - Nginx-based request throttling
8. **Input Sanitization** - Filename and parameter validation

## 📊 Performance Characteristics

### Compression Performance

| Original Size | Target | Level Used | Time | Result |
|---------------|--------|------------|------|--------|
| 4.2 MB | 100 KB | Level 3 | ~3-5s | 92 KB |
| 2.5 MB | 50 KB | Level 4 | ~4-6s | 48 KB |
| 800 KB | 100 KB | Level 1 | ~1-2s | 95 KB |
| 150 KB | 100 KB | None | <1s | 150 KB (unchanged) |

### Capacity

- **Concurrent Requests:** 4 workers (configurable)
- **Max File Size:** 50 MB (configurable)
- **Processing Time:** 1-10 seconds (depends on file size)
- **Memory Usage:** ~200-500 MB per worker

## 🚀 Deployment Options

### 1. Docker (Recommended)
```bash
docker-compose up -d
```
**Pros:** Isolated, reproducible, easy updates  
**Cons:** Requires Docker knowledge

### 2. Systemd Service
```bash
# Manual installation with systemd service
```
**Pros:** Native system integration  
**Cons:** Manual dependency management

### 3. Development Mode
```bash
python app.py
```
**Pros:** Quick testing, easy debugging  
**Cons:** Not suitable for production

## 📈 Roadmap

### Version 1.2.0 (Q3 2024)
- [ ] PDF split functionality
- [ ] Batch processing support
- [ ] Async job queue with Celery
- [ ] Progress tracking for long operations
- [ ] HEIC to JPG conversion for iPhone images

### Version 1.3.0 (Q4 2024)
- [ ] OCR integration with Tesseract
- [ ] Searchable PDF generation
- [ ] Text extraction from scanned documents
- [ ] Multi-language OCR support

### Version 2.0.0 (Q1 2025)
- [ ] Digital watermarking
- [ ] QR code generation and embedding
- [ ] Document validation system
- [ ] Advanced security features
- [ ] GraphQL API support
- [ ] Real-time WebSocket notifications

## 📝 Development Guidelines

### Code Style
- Follow PEP 8 for Python code
- Use meaningful variable names
- Add docstrings to functions
- Keep functions small and focused

### Testing
```bash
# Run test suite
python test_api.py

# Test specific endpoint
curl -X POST http://localhost:5050/api/v1/pdf/compress \
  -H "X-API-Key: key" -F "file=@test.pdf"
```

### Git Workflow
```bash
# Feature development
git checkout -b feature/new-feature
git commit -m "feat: add new feature"
git push origin feature/new-feature

# Bug fixes
git checkout -b fix/bug-description
git commit -m "fix: resolve bug"
```

## 🤝 Contributing

This is a proprietary project for Labkesda Sumenep.  
For internal development guidelines, contact the IT team.

## 📞 Support & Contact

**Organization:** Dinas Kesehatan Kabupaten Sumenep  
**Department:** Laboratorium Kesehatan Daerah  
**Project:** SiLAKES (Sistem Informasi Labkesda Sumenep)

**Technical Contact:**
- Email: it@labkesdasumenep.id
- Internal Chat: [Team Channel]

**Documentation:**
- Main: README.md
- Quick Start: QUICKSTART.md
- Deployment: DEPLOYMENT.md
- Examples: API_EXAMPLES.md

## 📄 License

Proprietary - Copyright © 2024 Dinas Kesehatan Kabupaten Sumenep  
All rights reserved. See LICENSE file for details.

---

**Last Updated:** May 24, 2024  
**Document Version:** 1.0  
**Project Version:** 1.1.0
