# Perbandingan Kompresi: Dengan vs Tanpa Ghostscript

## Status Instalasi
✅ **Ghostscript Terdeteksi:** `gswin64c` (v10.06.0)

## Hasil Testing dengan File 513.63 KB

| Method | Level Tercepat | Size Akhir | Reduksi | Target 100KB |
|--------|---------------|------------|---------|--------------|
| **Dengan Ghostscript** | Level 5 (Extreme) | 84.42 KB | 83.6% | ✅ Tercapai |
| **Tanpa Ghostscript (PyMuPDF)** | Level 5 (Extreme) | 84.45 KB | 83.6% | ✅ Tercapai |

## Hasil Testing dengan File 420.17 KB

| Method | Level Tercepat | Size Akhir | Reduksi | Target 100KB |
|--------|---------------|------------|---------|--------------|
| **Dengan Ghostscript** | Level 5 (Extreme) | 76.86 KB | 81.7% | ✅ Tercapai |
| **Tanpa Ghostscript (PyMuPDF)** | Level 5 (Extreme) | 76.98 KB | 81.7% | ✅ Tercapai |

## Strategi Kompresi yang Digunakan

### Dengan Ghostscript (Level 1-4)
Sistem akan mencoba level 1-4 menggunakan Ghostscript terlebih dahulu:

1. **Level 1:** 150 DPI, JPEG Q=80 (Kualitas tinggi)
2. **Level 2:** 120 DPI, JPEG Q=65 (Kualitas sedang)
3. **Level 3:** 96 DPI, JPEG Q=50 (Kualitas rendah)
4. **Level 4:** 72 DPI, JPEG Q=35 (Kualitas sangat rendah)

Jika Level 1-4 tidak mencapai target:

5. **Level 5 (Extreme):** Fallback ke PyMuPDF dengan scale 40% + JPEG Q=30

### Tanpa Ghostscript (Semua Level PyMuPDF)
Sistem langsung menggunakan PyMuPDF dengan 5 level:

1. **Level 1:** Scale 100%, JPEG Q=75
2. **Level 2:** Scale 80%, JPEG Q=65
3. **Level 3:** Scale 65%, JPEG Q=50
4. **Level 4:** Scale 50%, JPEG Q=40
5. **Level 5:** Scale 40%, JPEG Q=30

## Keuntungan Setelah Install Ghostscript

✅ **Kualitas lebih baik pada level rendah** - Level 1-3 Ghostscript menghasilkan kualitas lebih baik daripada PyMuPDF  
✅ **Kompresi lebih presisi** - Ghostscript punya kontrol DPI yang lebih baik untuk dokumen text-heavy  
✅ **Compatibility** - Hasil Ghostscript lebih compatible dengan berbagai PDF reader  
✅ **Fallback otomatis** - Jika Ghostscript gagal, sistem otomatis fallback ke PyMuPDF

## Rekomendasi

### Kapan Hasil Ghostscript Lebih Baik?
- ✅ PDF dengan banyak teks (paper, dokumen, artikel)
- ✅ Target size tidak terlalu agresif (>50 KB)
- ✅ Butuh compatibility tinggi

### Kapan Hasil PyMuPDF Lebih Baik?
- ✅ PDF dengan banyak gambar/foto
- ✅ Target size sangat kecil (<50 KB)
- ✅ Speed lebih penting dari kualitas

## Kesimpulan

Untuk kasus file 513 KB → 100 KB:
- **Kedua metode mencapai target dengan hasil hampir identik (84.4 KB)**
- **Level 5 (Extreme) PyMuPDF** yang digunakan di kedua skenario
- **Ghostscript memberikan opsi level 1-4 yang lebih berkualitas** jika target tidak terlalu agresif

---
**Tested:** 2025-11-26  
**Ghostscript Version:** 10.06.0  
**PyMuPDF Version:** fitz (bundled)
