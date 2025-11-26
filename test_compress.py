import os
from core.compressor import PDFCompressor

# Test dengan file PDF yang ada
test_file = "uploads/ijds-0202004_1764143714110.pdf"

if os.path.exists(test_file):
    print(f"Testing compression on: {test_file}")
    print(f"Original size: {os.path.getsize(test_file) / 1024:.2f} KB")
    
    output_file = "uploads/test_compressed.pdf"
    
    compressor = PDFCompressor(test_file, output_file, max_size_kb=100)
    success, final_path, size_kb, level = compressor.compress()
    
    if success:
        print(f"\n✅ Compression SUCCESS!")
        print(f"Output file: {final_path}")
        print(f"Final size: {size_kb:.2f} KB")
        print(f"Level used: {level}")
        print(f"Target: 100 KB")
    else:
        print(f"\n❌ Compression FAILED")
        print(f"Size: {size_kb:.2f} KB")
        print(f"Level: {level}")
else:
    print(f"Test file not found: {test_file}")
    print("\nAvailable files:")
    if os.path.exists("uploads"):
        for f in os.listdir("uploads"):
            if f.endswith('.pdf'):
                print(f"  - {f} ({os.path.getsize(os.path.join('uploads', f)) / 1024:.2f} KB)")
