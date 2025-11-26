import os
from core.compressor import PDFCompressor

# Simulasi dengan file yang ada (kita pakai file 420 KB untuk test logika)
test_file = 'uploads/ijds-0202004_1764143714110.pdf'
output_file = 'uploads/test_319_to_50.pdf'

if os.path.exists(test_file):
    compressor = PDFCompressor(test_file, output_file, max_size_kb=50)
    
    original_size = os.path.getsize(test_file) / 1024
    
    print("=" * 70)
    print("TEST: Kompresi dengan Target Ketat (50 KB)")
    print("=" * 70)
    print(f"Ghostscript: {compressor.use_ghostscript} ({compressor.gs_command})")
    print(f"Original: {original_size:.2f} KB")
    print(f"Target: 50 KB (harus antara 47-50 KB)")
    print()
    print("Memproses...")
    print()
    
    success, final_path, size_kb, level = compressor.compress()
    
    print("=" * 70)
    print("HASIL:")
    print("=" * 70)
    
    if success:
        reduction = ((original_size - size_kb) / original_size * 100)
        in_range = 47 <= size_kb <= 50
        
        print(f"✅ Status: SUCCESS")
        print(f"📄 Size: {size_kb:.2f} KB")
        print(f"📊 Reduksi: {reduction:.1f}%")
        print(f"🔧 Level: {level}")
        print()
        
        if in_range:
            print(f"✅ PERFECT! Hasil dalam range 47-50 KB")
        elif size_kb < 47:
            print(f"⚠️  TERLALU KECIL! Hasil {size_kb:.2f} KB < 47 KB (terlalu blur)")
        else:
            print(f"⚠️  TERLALU BESAR! Hasil {size_kb:.2f} KB > 50 KB")
        
        print()
        print("Toleransi yang diharapkan:")
        print(f"  - Minimum: 47 KB (94% dari target)")
        print(f"  - Target: 50 KB")
        print(f"  - Maksimum: 52.5 KB (105% dari target)")
    else:
        print(f"❌ GAGAL")
        print(f"Size: {size_kb:.2f} KB")
        print(f"Level: {level}")
else:
    print(f"File test tidak ditemukan: {test_file}")
