import os
from core.compressor import PDFCompressor

# Test dengan file 513 KB
test_file = "uploads/5848-Article_Text-22466-1-10-20240903_1764143798500.pdf"

if os.path.exists(test_file):
    original_size = os.path.getsize(test_file) / 1024
    print(f"Testing compression on: {test_file}")
    print(f"Original size: {original_size:.2f} KB")
    
    output_file = "uploads/test_compressed_513.pdf"
    
    compressor = PDFCompressor(test_file, output_file, max_size_kb=100)
    success, final_path, size_kb, level = compressor.compress()
    
    if success:
        print(f"\n✅ Compression SUCCESS!")
        print(f"Output file: {final_path}")
        print(f"Original: {original_size:.2f} KB")
        print(f"Compressed: {size_kb:.2f} KB") 
        print(f"Reduction: {((original_size - size_kb) / original_size * 100):.1f}%")
        print(f"Level used: {level}")
        print(f"Target: 100 KB")
        print(f"\nTarget achieved: {'✅ YES' if size_kb <= 100 else '❌ NO'}")
    else:
        print(f"\n❌ Compression FAILED")
        print(f"Size: {size_kb:.2f} KB")
        print(f"Level: {level}")
else:
    print(f"Test file not found: {test_file}")
