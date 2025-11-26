# SiLAKES File Utility API - Quick Reference Card

## 🚀 Server Info

**Status:** ✅ Running  
**URL:** http://localhost:5050  
**API Key:** `j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0`

---

## 📍 Quick Commands

### Start Server
```powershell
cd "D:\Project Web\Fl\silakes-fl-api"
python app.py
```

### Stop Server
Press `Ctrl+C` in the server window

### Test API
```powershell
# Quick test
.\test_local.ps1

# Full test with Python
python test_api.py

# Browser
http://localhost:5050/health
```

---

## 🔌 API Endpoints

### 1. Health Check (No Auth)
```
GET /health
```
**Browser:** http://localhost:5050/health

### 2. Compress PDF
```
POST /api/v1/pdf/compress
Header: X-API-Key: j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0
Body (form-data):
  - file: [PDF file]
  - max_size_kb: 100 (optional)
```

### 3. Merge PDFs
```
POST /api/v1/pdf/merge
Header: X-API-Key: j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0
Body (form-data):
  - files: [Multiple PDF files]
```

### 4. Compress Image
```
POST /api/v1/image/compress
Header: X-API-Key: j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0
Body (form-data):
  - file: [Image file]
  - quality: 60 (optional)
  - max_width: 800 (optional)
```

---

## 💻 Code Examples

### PowerShell - Compress PDF
```powershell
$headers = @{ "X-API-Key" = "j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0" }

Invoke-WebRequest `
    -Uri "http://localhost:5050/api/v1/pdf/compress" `
    -Method Post `
    -Headers $headers `
    -Form @{
        file = Get-Item "document.pdf"
        max_size_kb = "100"
    } `
    -OutFile "compressed.pdf"
```

### Python - Compress PDF
```python
import requests

url = "http://localhost:5050/api/v1/pdf/compress"
headers = {"X-API-Key": "j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0"}

with open("document.pdf", "rb") as f:
    files = {"file": f}
    data = {"max_size_kb": 100}
    response = requests.post(url, headers=headers, files=files, data=data)
    
with open("compressed.pdf", "wb") as f:
    f.write(response.content)
```

### cURL - Compress PDF
```bash
curl -X POST http://localhost:5050/api/v1/pdf/compress \
  -H "X-API-Key: j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0" \
  -F "file=@document.pdf" \
  -F "max_size_kb=100" \
  -o compressed.pdf
```

---

## 🐛 Troubleshooting

### Port already in use?
Change port in `app.py` line 274:
```python
app.run(host='0.0.0.0', port=5051)  # Change 5050 to 5051
```

### Module not found?
```powershell
pip install -r requirements.txt
```

### Server not responding?
Check if it's running:
```powershell
curl http://localhost:5050/health
```

---

## 📚 Documentation Files

| File | Description |
|------|-------------|
| `README.md` | Complete documentation & API reference |
| `RUNNING_LOCALLY.md` | Detailed local testing guide |
| `QUICKSTART.md` | 5-minute quick start |
| `API_EXAMPLES.md` | Code examples (PHP, Node.js, Python, Vue.js) |
| `DEPLOYMENT.md` | Production deployment guide |
| `PROJECT_INFO.md` | Project architecture & overview |

---

## 🔒 Security Notes

- **Never commit** `.env` file to git
- **Keep API key secure** - it's like a password
- For production, use **HTTPS** and **Nginx reverse proxy**
- **Change API key** before production deployment

---

## 📞 Quick Support

- Check logs in server console window
- Read `RUNNING_LOCALLY.md` for detailed testing guide
- See `API_EXAMPLES.md` for integration with Laravel

---

## ✅ Checklist

- [x] Server running on http://localhost:5050
- [x] Health check accessible
- [x] API key configured
- [x] Documentation available
- [ ] Test with your PDF files
- [ ] Integrate with Laravel backend
- [ ] Deploy to production

---

**Last Updated:** November 25, 2024  
**Version:** 1.1  
**Environment:** Development
