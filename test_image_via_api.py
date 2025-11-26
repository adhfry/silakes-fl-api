import os
import requests
from PIL import Image

# Create test image
test_dir = "uploads"
os.makedirs(test_dir, exist_ok=True)

# Create a test image
test_image_path = os.path.join(test_dir, "api_test_image.jpg")
img = Image.new('RGB', (1920, 1080), color=(100, 150, 200))
img.save(test_image_path, 'JPEG', quality=90)
original_size = os.path.getsize(test_image_path) / 1024

print("=" * 80)
print("IMAGE COMPRESSION API TEST")
print("=" * 80)
print(f"Test image: {test_image_path}")
print(f"Original size: {original_size:.2f} KB")
print(f"Original dimensions: 1920x1080")
print()

# Test via API
api_url = "http://127.0.0.1:5050/api/v1/image/compress"
api_key = "j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0"

print("Sending request to API...")
print(f"URL: {api_url}")
print()

try:
    with open(test_image_path, 'rb') as f:
        files = {'file': ('test.jpg', f, 'image/jpeg')}
        data = {
            'quality': 60,
            'max_width': 800
        }
        headers = {
            'X-API-Key': api_key
        }
        
        response = requests.post(api_url, files=files, data=data, headers=headers)
    
    print(f"Status Code: {response.status_code}")
    print()
    
    if response.status_code == 200:
        # Save compressed image
        output_path = os.path.join(test_dir, "api_compressed_image.jpg")
        with open(output_path, 'wb') as f:
            f.write(response.content)
        
        compressed_size = os.path.getsize(output_path) / 1024
        
        print("✅ SUCCESS!")
        print(f"Compressed size: {compressed_size:.2f} KB")
        print(f"Reduction: {((original_size - compressed_size) / original_size * 100):.1f}%")
        
        # Check headers
        print()
        print("Response Headers:")
        print(f"  X-Original-Size-KB: {response.headers.get('X-Original-Size-KB')}")
        print(f"  X-Compressed-Size-KB: {response.headers.get('X-Compressed-Size-KB')}")
        print(f"  X-Quality: {response.headers.get('X-Quality')}")
        
        # Check image dimensions
        with Image.open(output_path) as img:
            print()
            print(f"Output dimensions: {img.width}x{img.height}")
            print(f"Output mode: {img.mode}")
        
        # Cleanup
        os.remove(output_path)
    else:
        print("❌ FAILED!")
        print(f"Response: {response.text}")

except Exception as e:
    print(f"❌ ERROR: {str(e)}")

finally:
    # Cleanup test image
    if os.path.exists(test_image_path):
        os.remove(test_image_path)
        print()
        print("Test image cleaned up.")

print()
print("=" * 80)
