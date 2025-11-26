@echo off
echo ========================================
echo Script Push Pertama Kali ke GitHub
echo ========================================
echo.

REM Ganti dengan informasi GitHub Anda
set GITHUB_USERNAME=your_github_username
set REPO_NAME=silakes-fl-api

echo [1/6] Mengecek status git...
git status
echo.

echo [2/6] Menambahkan semua file...
git add .
echo.

echo [3/6] Membuat commit pertama...
git commit -m "Initial commit: SiLAKES File Utility API v1.1"
echo.

echo [4/6] Menambahkan remote GitHub...
echo URL: https://github.com/adhfry/silakes-fl-api.git
git remote add origin https://github.com/adhfry/silakes-fl-api.git
echo.

echo [5/6] Mengubah branch menjadi main...
git branch -M main
echo.

echo [6/6] Push ke GitHub...
git push -u origin main
echo.

echo ========================================
echo Selesai!
echo ========================================
echo.
echo Buka browser: https://github.com/adhfry/silakes-fl-api.git
pause
