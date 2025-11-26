from PIL import Image
import os

os.makedirs('uploads', exist_ok=True)
img = Image.new('RGB', (1920, 1080), (100, 150, 200))
img.save('uploads/curl_test.jpg', 'JPEG', quality=90)
print(f'Created: uploads/curl_test.jpg ({os.path.getsize("uploads/curl_test.jpg") / 1024:.2f} KB)')
