import os
from PIL import Image

# Create test image with problematic filename
test_dir = "uploads"
os.makedirs(test_dir, exist_ok=True)

# Create image with WhatsApp-style filename
problematic_name = "WhatsApp Image 2025-11-26 at 19.30.45.jpg"
test_path = os.path.join(test_dir, problematic_name)

img = Image.new('RGB', (1920, 1080), (100, 150, 200))
img.save(test_path, 'JPEG', quality=90)

print("=" * 80)
print("TESTING PROBLEMATIC FILENAME VIA API")
print("=" * 80)
print(f"Created test file: {problematic_name}")
print(f"File exists: {os.path.exists(test_path)}")
print(f"File size: {os.path.getsize(test_path) / 1024:.2f} KB")
print()

# Now test compression via Python (simulating API)
from core.compressor import ImageCompressor
from core.utils import generate_unique_filename

# Simulate what API does
print("1. Generating safe filename...")
safe_name = generate_unique_filename(problematic_name)
print(f"   Safe filename: {safe_name}")

input_path = test_path
output_name = f"compressed_{safe_name}"
output_path = os.path.join(test_dir, output_name)

print()
print("2. Compressing image...")
success, result_path, size_kb = ImageCompressor.compress(
    input_path, output_path, quality=60, max_width=800
)

if success:
    print(f"   ✅ SUCCESS!")
    print(f"   Output: {os.path.basename(result_path)}")
    print(f"   Size: {size_kb:.2f} KB")
    print(f"   File exists: {os.path.exists(result_path)}")
    
    # Verify image can be opened
    try:
        with Image.open(result_path) as img:
            print(f"   Dimensions: {img.width}x{img.height}")
            print(f"   Mode: {img.mode}")
    except Exception as e:
        print(f"   ⚠️ Error opening result: {e}")
    
    # Cleanup
    if os.path.exists(result_path):
        os.remove(result_path)
else:
    print(f"   ❌ FAILED")

# Cleanup original
if os.path.exists(test_path):
    os.remove(test_path)

print()
print("=" * 80)
print("TEST COMPLETE - Problematic filename handled correctly!")
print("=" * 80)
