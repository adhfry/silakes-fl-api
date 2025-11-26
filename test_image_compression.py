import os
from PIL import Image
from core.compressor import ImageCompressor

# Create test images
test_dir = "uploads"
os.makedirs(test_dir, exist_ok=True)

print("=" * 80)
print("IMAGE COMPRESSION TEST")
print("=" * 80)

# Test 1: Create RGB image
print("\nTest 1: RGB Image (1920x1080)")
print("-" * 80)
img_rgb = Image.new('RGB', (1920, 1080), color=(73, 109, 137))
test_rgb = os.path.join(test_dir, "test_rgb.jpg")
img_rgb.save(test_rgb, 'JPEG', quality=95)
original_size = os.path.getsize(test_rgb) / 1024
print(f"Original: {original_size:.2f} KB")

output_rgb = os.path.join(test_dir, "compressed_rgb.jpg")
success, path, size = ImageCompressor.compress(test_rgb, output_rgb, quality=60, max_width=800)

if success:
    print(f"✅ Success!")
    print(f"   Compressed: {size:.2f} KB")
    print(f"   Reduction: {((original_size - size) / original_size * 100):.1f}%")
    if os.path.exists(path):
        img = Image.open(path)
        print(f"   Size: {img.width}x{img.height}")
        img.close()
else:
    print(f"❌ Failed")

# Test 2: Create RGBA (PNG with transparency)
print("\nTest 2: RGBA Image (PNG with transparency)")
print("-" * 80)
img_rgba = Image.new('RGBA', (1200, 800), color=(255, 0, 0, 128))
test_rgba = os.path.join(test_dir, "test_rgba.png")
img_rgba.save(test_rgba, 'PNG')
original_size = os.path.getsize(test_rgba) / 1024
print(f"Original: {original_size:.2f} KB (PNG)")

output_rgba = os.path.join(test_dir, "compressed_rgba.jpg")
success, path, size = ImageCompressor.compress(test_rgba, output_rgba, quality=70, max_width=800)

if success:
    print(f"✅ Success!")
    print(f"   Compressed: {size:.2f} KB (JPEG)")
    print(f"   Reduction: {((original_size - size) / original_size * 100):.1f}%")
    if os.path.exists(path):
        img = Image.open(path)
        print(f"   Size: {img.width}x{img.height}")
        print(f"   Mode: {img.mode}")
        img.close()
else:
    print(f"❌ Failed")

# Test 3: Palette mode
print("\nTest 3: Palette (P) Mode Image")
print("-" * 80)
img_p = Image.new('P', (800, 600))
img_p.putpalette([i for i in range(256)] * 3)
test_p = os.path.join(test_dir, "test_palette.png")
img_p.save(test_p, 'PNG')
original_size = os.path.getsize(test_p) / 1024
print(f"Original: {original_size:.2f} KB (Palette)")

output_p = os.path.join(test_dir, "compressed_palette.jpg")
success, path, size = ImageCompressor.compress(test_p, output_p, quality=80, max_width=600)

if success:
    print(f"✅ Success!")
    print(f"   Compressed: {size:.2f} KB")
    if os.path.exists(path):
        img = Image.open(path)
        print(f"   Size: {img.width}x{img.height}")
        print(f"   Mode: {img.mode}")
        img.close()
else:
    print(f"❌ Failed")

# Test 4: No resize (small image)
print("\nTest 4: Small Image (no resize)")
print("-" * 80)
img_small = Image.new('RGB', (400, 300), color=(0, 255, 0))
test_small = os.path.join(test_dir, "test_small.jpg")
img_small.save(test_small, 'JPEG', quality=95)
original_size = os.path.getsize(test_small) / 1024
print(f"Original: {original_size:.2f} KB (400x300)")

output_small = os.path.join(test_dir, "compressed_small.jpg")
success, path, size = ImageCompressor.compress(test_small, output_small, quality=60, max_width=800)

if success:
    print(f"✅ Success!")
    print(f"   Compressed: {size:.2f} KB")
    if os.path.exists(path):
        img = Image.open(path)
        print(f"   Size: {img.width}x{img.height} (not resized)")
        img.close()
else:
    print(f"❌ Failed")

# Test 5: Error handling (non-existent file)
print("\nTest 5: Error Handling (non-existent file)")
print("-" * 80)
success, path, size = ImageCompressor.compress("nonexistent.jpg", "output.jpg", quality=60)
if not success:
    print(f"✅ Error handled correctly")
else:
    print(f"❌ Should have failed but didn't")

print("\n" + "=" * 80)
print("TEST COMPLETE")
print("=" * 80)

# Cleanup test files
print("\nCleaning up test files...")
for f in ["test_rgb.jpg", "test_rgba.png", "test_palette.png", "test_small.jpg",
          "compressed_rgb.jpg", "compressed_rgba.jpg", "compressed_palette.jpg", "compressed_small.jpg"]:
    fpath = os.path.join(test_dir, f)
    if os.path.exists(fpath):
        os.remove(fpath)
        print(f"  Removed: {f}")

print("Done!")
