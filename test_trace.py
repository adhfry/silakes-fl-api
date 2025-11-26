import os
import shutil
from core.compressor import PDFCompressor

# Patch untuk trace
original_level5 = PDFCompressor._level5_extreme

def traced_level5(self):
    print(">>> ENTERING Level 5")
    result = original_level5(self)
    print(f">>> Level 5 returned: success={result[0]}, path={result[1]}, size={result[2]:.2f}, level={result[3]}")
    if result[1] and os.path.exists(result[1]):
        actual_size = os.path.getsize(result[1]) / 1024
        print(f">>> Actual file size at {result[1]}: {actual_size:.2f} KB")
    return result

PDFCompressor._level5_extreme = traced_level5

# Test
source = r"D:\Project Web\Fl\lemari arsip.pdf"
test_file = "uploads/trace_test.pdf"
shutil.copy(source, test_file)

compressor = PDFCompressor(test_file, "uploads/trace_result.pdf", max_size_kb=100)

print("Starting compression...")
success, final_path, size_kb, level = compressor.compress()

print(f"\nFinal return: success={success}, size={size_kb:.2f} KB, level={level}")
print(f"Final path: {final_path}")

if os.path.exists(final_path):
    actual = os.path.getsize(final_path) / 1024
    print(f"Actual file at {final_path}: {actual:.2f} KB")
    if abs(actual - size_kb) > 0.1:
        print(f"MISMATCH! Returned size {size_kb:.2f} KB != Actual {actual:.2f} KB")
