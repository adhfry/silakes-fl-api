import os
import shutil
from core.compressor import PDFCompressor

# Copy file to uploads folder
source = r"D:\Project Web\Fl\lemari arsip.pdf"
dest = "uploads/lemari_arsip.pdf"

if os.path.exists(source):
    shutil.copy(source, dest)
    print(f"File copied to: {dest}")
else:
    print(f"Source not found: {source}")
    exit(1)

# Test compression
compressor = PDFCompressor(dest, "uploads/lemari_arsip_compressed.pdf", max_size_kb=50)

original_size = os.path.getsize(dest) / 1024

print("=" * 70)
print("TEST: lemari arsip.pdf (311 KB -> Target 50 KB)")
print("=" * 70)
print(f"Ghostscript: {compressor.use_ghostscript} ({compressor.gs_command})")
print(f"Original: {original_size:.2f} KB")
print(f"Target: 50 KB")
print(f"Acceptable range: 47-52.5 KB")
print()
print("Processing...")
print()

success, final_path, size_kb, level = compressor.compress()

print("=" * 70)
print("RESULT:")
print("=" * 70)

if success:
    reduction = ((original_size - size_kb) / original_size * 100)
    in_range = 47 <= size_kb <= 52.5
    
    print(f"Status: {'✅ SUCCESS' if in_range else '⚠️ WARNING'}")
    print(f"Final size: {size_kb:.2f} KB")
    print(f"Reduction: {reduction:.1f}%")
    print(f"Level: {level}")
    print()
    
    if in_range:
        print(f"✅ PERFECT! Result in range 47-52.5 KB")
    elif size_kb < 47:
        print(f"❌ TOO SMALL! {size_kb:.2f} KB < 47 KB (too blurry)")
        print(f"   Gap from target: {50 - size_kb:.2f} KB")
    else:
        print(f"⚠️ TOO LARGE! {size_kb:.2f} KB > 52.5 KB")
        print(f"   Gap from target: {size_kb - 50:.2f} KB")
else:
    print(f"❌ FAILED")
    print(f"Size: {size_kb:.2f} KB")
    print(f"Level: {level}")

print("=" * 70)
