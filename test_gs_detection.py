import os
from core.compressor import PDFCompressor

# Test deteksi Ghostscript
test_file = "uploads/ijds-0202004_1764143714110.pdf"
output_file = "uploads/test_gs_compressed.pdf"

compressor = PDFCompressor(test_file, output_file, max_size_kb=100)

print("=" * 60)
print("GHOSTSCRIPT DETECTION TEST")
print("=" * 60)
print(f"Ghostscript available: {compressor.use_ghostscript}")
print(f"Ghostscript command: {compressor.gs_command if compressor.use_ghostscript else 'N/A'}")
print()

if os.path.exists(test_file):
    original_size = os.path.getsize(test_file) / 1024
    print(f"Testing compression on: {test_file}")
    print(f"Original size: {original_size:.2f} KB")
    print(f"Target: 100 KB")
    print(f"Method: {'Ghostscript' if compressor.use_ghostscript else 'PyMuPDF Fallback'}")
    print()
    print("Compressing...")
    
    success, final_path, size_kb, level = compressor.compress()
    
    if success:
        print(f"\n✅ Compression SUCCESS!")
        print(f"Final size: {size_kb:.2f} KB")
        print(f"Reduction: {((original_size - size_kb) / original_size * 100):.1f}%")
        print(f"Level used: {level}")
        print(f"Target achieved: {'✅ YES' if size_kb <= 100 else '❌ NO'}")
    else:
        print(f"\n❌ Compression FAILED")
else:
    print(f"Test file not found: {test_file}")
