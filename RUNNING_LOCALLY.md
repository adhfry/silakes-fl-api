# Running Locally - Quick Guide

## ✅ Status: Server is Running!

Your SiLAKES File Utility API is now running on your local machine.

## 📍 Server Information

- **URL:** http://localhost:5050
- **Status:** Running in background
- **API Key:** `j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0`
- **Environment:** Development

## 🧪 Testing the API

### 1. Browser Test (Health Check)

Open browser dan kunjungi:

```
http://localhost:5050/health
```

Anda akan melihat:

```json
{
  "status": "healthy",
  "service": "SiLAKES File Utility API",
  "version": "1.1"
}
```

### 2. PowerShell Test (PDF Compression)

#### Jika Anda punya file PDF:

```powershell
# Set variables
$API_KEY = "j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0"
$headers = @{ "X-API-Key" = $API_KEY }

# Compress PDF
$response = Invoke-WebRequest `
    -Uri "http://localhost:5050/api/v1/pdf/compress" `
    -Method Post `
    -Headers $headers `
    -Form @{
        file = Get-Item "C:\Users\DINKES P2KB\Downloads\Rancangan SiLAKES File Utility.pdf"
        max_size_kb = "100"
    } `
    -OutFile "compressed_output.pdf"

Write-Host "Success! File saved to compressed_output.pdf"
Write-Host "Original Size: $($response.Headers['X-Original-Size-KB']) KB"
Write-Host "Compressed Size: $($response.Headers['X-Compressed-Size-KB']) KB"
Write-Host "Level Used: $($response.Headers['X-Compression-Level'])"
```

### 3. Python Test Script

```powershell
# Run automated tests
python test_api.py

# Test with your PDF file
python test_api.py "C:\path\to\test.pdf"

# Test merge multiple PDFs
python test_api.py "file1.pdf" "file2.pdf" "file3.pdf"
```

### 4. cURL Test (if you have curl)

```bash
# Health check
curl http://localhost:5050/health

# Compress PDF
curl -X POST http://localhost:5050/api/v1/pdf/compress \
  -H "X-API-Key: j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0" \
  -F "file=@test.pdf" \
  -F "max_size_kb=100" \
  -o compressed.pdf
```

### 5. Postman Test

1. Open Postman
2. Create new POST request to: `http://localhost:5050/api/v1/pdf/compress`
3. Add Header:
   - Key: `X-API-Key`
   - Value: `j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0`
4. In Body tab, select `form-data`:
   - Key: `file` (type: File) → Select your PDF
   - Key: `max_size_kb` (type: Text) → Value: `100`
5. Click Send

## 📊 API Endpoints

| Endpoint                 | Method | Auth Required | Description                 |
| ------------------------ | ------ | ------------- | --------------------------- |
| `/health`                | GET    | ❌ No         | Health check                |
| `/api/v1/pdf/compress`   | POST   | ✅ Yes        | Compress PDF to target size |
| `/api/v1/pdf/merge`      | POST   | ✅ Yes        | Merge multiple PDFs         |
| `/api/v1/image/compress` | POST   | ✅ Yes        | Compress image (JPG/PNG)    |

## 🛑 Stopping the Server

Untuk menghentikan server:

1. Tekan `Ctrl+C` di window PowerShell yang menjalankan server
2. Atau tutup window PowerShell tersebut

## 🔄 Restarting the Server

Jika perlu restart:

```powershell
# Stop (Ctrl+C di window server)
# Then run again:
cd "D:\Project Web\Fl\silakes-fl-api"
python app.py
```

## 📝 Logs & Debugging

Server akan menampilkan log di console:

- Request yang masuk
- Response status
- Error (jika ada)

Contoh log:

```
127.0.0.1 - - [25/Nov/2024 15:45:10] "GET /health HTTP/1.1" 200 -
127.0.0.1 - - [25/Nov/2024 15:45:15] "POST /api/v1/pdf/compress HTTP/1.1" 200 -
```

## ⚠️ Important Notes

1. **API Key**: Simpan API key Anda dengan aman

   ```
   j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0
   ```

2. **File Size Limit**: Maximum 50MB per upload

3. **Development Mode**: Server ini untuk development. Untuk production, gunakan Docker dan Gunicorn.

4. **Ghostscript**: Pada Windows, Ghostscript harus diinstall terpisah untuk PDF compression bekerja.

## 🚨 Troubleshooting

### Port 5050 sudah digunakan?

Ubah port di `app.py`:

```python
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5051, debug=True)  # Ganti 5050 → 5051
```

### Module not found error?

```powershell
pip install -r requirements.txt
```

### Ghostscript not found (for PDF compression)?

Download dan install Ghostscript:

- Windows: https://ghostscript.com/releases/gsdnld.html
- Atau gunakan Docker (sudah include Ghostscript)

## 📚 More Information

- **Full Documentation**: README.md
- **API Examples**: API_EXAMPLES.md
- **Deployment Guide**: DEPLOYMENT.md

## 🎯 Next Steps

1. ✅ Test all endpoints dengan Postman
2. ✅ Integrate dengan Laravel backend
3. ✅ Deploy ke production server dengan Docker
4. ✅ Setup Nginx reverse proxy
5. ✅ Configure SSL dengan Certbot

---

**Happy Testing! 🚀**

Jika ada pertanyaan atau masalah, lihat dokumentasi lengkap di README.md
