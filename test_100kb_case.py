import os
import shutil
from core.compressor import PDFCompressor

# Test case: 311 KB -> 100 KB
source = r"D:\Project Web\Fl\lemari arsip.pdf"
test_file = "uploads/lemari_100kb_test.pdf"

if os.path.exists(source):
    shutil.copy(source, test_file)
else:
    print("File not found!")
    exit(1)

original_size = os.path.getsize(test_file) / 1024

print("=" * 80)
print("DEBUG: 311 KB -> 100 KB Case")
print("=" * 80)
print(f"Original: {original_size:.2f} KB")
print(f"Target: 100 KB")
print(f"Expected range: 94-100 KB")
print()

# Create compressor
compressor = PDFCompressor(test_file, "uploads/result_100kb.pdf", max_size_kb=100)

print(f"Ghostscript available: {compressor.use_ghostscript}")
print(f"Ghostscript command: {compressor.gs_command}")
print()

# Test each level manually
print("Testing Ghostscript levels manually:")
print("-" * 80)

# Level 1
from core.compressor import PDFCompressor
comp = PDFCompressor(test_file, "uploads/test_level1.pdf", max_size_kb=100)
result1 = comp._level1_ebook()
print(f"Level 1: success={result1[0]}, size={result1[2]:.2f} KB, level={result1[3]}")

# Level 2
comp = PDFCompressor(test_file, "uploads/test_level2.pdf", max_size_kb=100)
result2 = comp._level2_screen()
print(f"Level 2: success={result2[0]}, size={result2[2]:.2f} KB, level={result2[3]}")

# Level 3
comp = PDFCompressor(test_file, "uploads/test_level3.pdf", max_size_kb=100)
result3 = comp._level3_aggressive()
print(f"Level 3: success={result3[0]}, size={result3[2]:.2f} KB, level={result3[3]}")

# Level 4
comp = PDFCompressor(test_file, "uploads/test_level4.pdf", max_size_kb=100)
result4 = comp._level4_grayscale()
print(f"Level 4: success={result4[0]}, size={result4[2]:.2f} KB, level={result4[3]}")

print()
print("=" * 80)
print("Now running full compress():")
print("=" * 80)

# Run full compression
success, final_path, size_kb, level = compressor.compress()

print(f"Success: {success}")
print(f"Final size: {size_kb:.2f} KB")
print(f"Level: {level}")
print(f"Path: {final_path}")
print()

if size_kb > 100:
    print(f"ERROR: Result {size_kb:.2f} KB EXCEEDS target 100 KB by {size_kb - 100:.2f} KB!")
elif size_kb < 94:
    print(f"WARNING: Result {size_kb:.2f} KB is below minimum 94 KB")
else:
    print(f"SUCCESS: Result {size_kb:.2f} KB is within range 94-100 KB")

print("=" * 80)
