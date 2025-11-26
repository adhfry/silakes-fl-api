# Virtual Environment Guide

Panduan lengkap penggunaan Virtual Environment untuk SiLAKES File Utility API.

## 🎯 Kenapa Menggunakan Virtual Environment?

Virtual environment (venv) memastikan:
- ✅ Dependencies terisolasi dari Python global
- ✅ Tidak ada konflik dengan package lain
- ✅ Reproducible environment
- ✅ Mudah di-manage dan di-cleanup

## 📦 Setup Virtual Environment

### Otomatis (Recommended)

Virtual environment akan **otomatis dibuat** saat Anda menjalankan:

**Windows:**
```batch
run.bat
```

**Linux/Mac:**
```bash
./run.sh
```

Script akan:
1. Check apakah `.venv` sudah ada
2. Jika belum, buat venv baru
3. Install semua dependencies
4. Activate dan jalankan server

### Manual Setup

Jika ingin membuat venv secara manual:

**Windows:**
```powershell
# 1. Create venv
python -m venv .venv

# 2. Activate venv
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt
```

**Linux/Mac:**
```bash
# 1. Create venv
python3 -m venv .venv

# 2. Activate venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

## 🔧 Menggunakan Virtual Environment

### Activate venv

**Windows:**
```powershell
# Cara 1: Langsung
.\.venv\Scripts\Activate.ps1

# Cara 2: Dengan script helper
.\activate_venv.bat
```

**Linux/Mac:**
```bash
# Cara 1: Langsung
source .venv/bin/activate

# Cara 2: Dengan script helper
source activate_venv.sh
```

Setelah activated, Anda akan melihat `(.venv)` di awal command prompt:
```
(.venv) PS D:\Project Web\Fl\silakes-fl-api>
```

### Deactivate venv

```bash
deactivate
```

### Check venv status

```powershell
# Check if venv is active
python --version
pip list
```

## 🚀 Running Server dengan venv

### Metode 1: Script Otomatis (Easiest)

**Windows:**
```batch
run.bat
```

**Linux/Mac:**
```bash
./run.sh
```

Script ini akan:
- ✅ Auto-create venv jika belum ada
- ✅ Auto-activate venv
- ✅ Auto-install dependencies
- ✅ Start server

### Metode 2: Manual

```powershell
# 1. Activate venv
.\.venv\Scripts\Activate.ps1

# 2. Run server
python app.py
```

### Metode 3: Direct Python

```powershell
# Langsung tanpa activate (Windows)
.\.venv\Scripts\python.exe app.py

# Langsung tanpa activate (Linux/Mac)
.venv/bin/python app.py
```

## 🧪 Testing dengan venv

### Health Check

```powershell
# Activate venv dulu
.\.venv\Scripts\Activate.ps1

# Run test
python test_api.py
```

### Test dengan file PDF

```powershell
(.venv) PS> python test_api.py "path/to/test.pdf"
```

## 📋 Managing Dependencies

### Install package baru

```powershell
# Activate venv
.\.venv\Scripts\Activate.ps1

# Install package
pip install package-name

# Update requirements.txt
pip freeze > requirements.txt
```

### Update dependencies

```powershell
# Activate venv
.\.venv\Scripts\Activate.ps1

# Update all packages
pip install --upgrade -r requirements.txt
```

### List installed packages

```powershell
(.venv) PS> pip list
```

## 🗑️ Cleanup & Rebuild

### Remove venv

**Windows:**
```powershell
# Deactivate dulu jika active
deactivate

# Hapus folder
Remove-Item -Recurse -Force .venv
```

**Linux/Mac:**
```bash
# Deactivate dulu jika active
deactivate

# Hapus folder
rm -rf .venv
```

### Rebuild venv

```powershell
# 1. Hapus venv lama
Remove-Item -Recurse -Force .venv

# 2. Buat venv baru
python -m venv .venv

# 3. Activate
.\.venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt
```

Atau cukup jalankan:
```batch
run.bat
```
Script akan detect tidak ada venv dan create otomatis.

## 🐛 Troubleshooting

### "execution of scripts is disabled"

**Problem:** PowerShell execution policy blocking activation

**Solution:**
```powershell
# Run as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Atau gunakan bypass
PowerShell -ExecutionPolicy Bypass -File run.bat
```

### venv tidak terdeteksi

**Problem:** Prompt tidak menampilkan `(.venv)`

**Check:**
```powershell
# Check Python location
Get-Command python | Select-Object Source

# Should show:
# D:\Project Web\Fl\silakes-fl-api\.venv\Scripts\python.exe
```

### Package not found setelah install

**Problem:** Install di Python global, bukan venv

**Solution:**
```powershell
# Pastikan venv active
.\.venv\Scripts\Activate.ps1

# Check pip location
pip --version
# Should show path to .venv

# Install ulang
pip install -r requirements.txt
```

### Import error saat run

**Problem:** Dependencies tidak terinstall di venv

**Solution:**
```powershell
# Activate venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Verify
pip list
```

## 📂 venv Structure

```
.venv/
├── Include/           # C headers
├── Lib/              # Python libraries
│   └── site-packages/ # Installed packages
├── Scripts/          # Executables (Windows)
│   ├── Activate.ps1  # PowerShell activation
│   ├── activate.bat  # CMD activation
│   ├── python.exe    # Python interpreter
│   └── pip.exe       # Package installer
└── pyvenv.cfg        # Configuration
```

## ⚙️ Configuration

### VS Code

VS Code auto-detect venv di folder `.venv`:

1. Open folder di VS Code
2. Select Python interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter"
3. Pilih `.venv\Scripts\python.exe`

### PyCharm

1. File → Settings → Project → Python Interpreter
2. Add Interpreter → Existing Environment
3. Browse ke `.venv\Scripts\python.exe`

### Git

`.venv` folder sudah di-ignore di `.gitignore`:
```
.venv/
venv/
ENV/
```

## 🔐 Best Practices

1. **Always use venv** untuk development
2. **Never commit** `.venv` folder ke git
3. **Always update** `requirements.txt` setelah install package baru
4. **Use run.bat/run.sh** untuk consistency
5. **Recreate venv** jika ada masalah dependency

## 📊 Quick Reference

| Task | Windows | Linux/Mac |
|------|---------|-----------|
| Create venv | `python -m venv .venv` | `python3 -m venv .venv` |
| Activate | `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| Deactivate | `deactivate` | `deactivate` |
| Run server | `run.bat` | `./run.sh` |
| Install deps | `pip install -r requirements.txt` | `pip install -r requirements.txt` |
| Remove venv | `Remove-Item -Recurse .venv` | `rm -rf .venv` |

## 💡 Tips

1. **Auto-activation di VSCode:**
   - VS Code otomatis activate venv saat buka integrated terminal

2. **Check venv active:**
   ```powershell
   # Lihat prompt
   (.venv) PS>  # ✓ Active
   PS>          # ✗ Not active
   ```

3. **Fast rebuild:**
   ```powershell
   Remove-Item -Recurse .venv; python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
   ```

4. **Python version:**
   venv menggunakan Python version yang digunakan untuk membuatnya

---

**Sekarang Anda siap menggunakan virtual environment! 🎉**

Untuk mulai, cukup jalankan:
```batch
run.bat
```
