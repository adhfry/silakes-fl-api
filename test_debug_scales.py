import os
import fitz
from PIL import Image
from core.utils import get_file_size_kb

test_file = 'uploads/ijds-0202004_1764143714110.pdf'
target_kb = 50

doc = fitz.open(test_file)
original_size = os.path.getsize(test_file) / 1024

print(f"Original: {original_size:.2f} KB")
print(f"Target: {target_kb} KB")
print(f"Min acceptable: {target_kb * 0.94:.2f} KB")
print(f"Max acceptable: {target_kb * 1.05:.2f} KB")
print()
print("=" * 70)
print(f"{'Scale':<10} {'Quality':<10} {'Size (KB)':<15} {'Status'}")
print("=" * 70)

configs = [
    {"scale": 0.5, "quality": 40},
    {"scale": 0.48, "quality": 38},
    {"scale": 0.45, "quality": 35},
    {"scale": 0.42, "quality": 32},
    {"scale": 0.4, "quality": 30},
    {"scale": 0.38, "quality": 28},
    {"scale": 0.35, "quality": 25},
    {"scale": 0.32, "quality": 22},
    {"scale": 0.3, "quality": 20}
]

for config in configs:
    scale = config["scale"]
    quality = config["quality"]
    temp_output = f'uploads/debug_s{int(scale*100)}.pdf'
    
    writer = fitz.open()
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        mat = fitz.Matrix(scale, scale)
        pix = page.get_pixmap(matrix=mat, alpha=False)
        
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        
        import io
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='JPEG', quality=quality, optimize=True)
        img_bytes.seek(0)
        
        new_page = writer.new_page(width=page.rect.width, height=page.rect.height)
        new_page.insert_image(new_page.rect, stream=img_bytes.getvalue())
    
    writer.save(temp_output, garbage=4, deflate=True, clean=True)
    writer.close()
    
    size_kb = get_file_size_kb(temp_output)
    
    status = ""
    if target_kb * 0.94 <= size_kb <= target_kb * 1.05:
        status = "✅ PERFECT"
    elif size_kb < target_kb * 0.94:
        status = "⚠️  Terlalu kecil"
    else:
        status = "⚠️  Terlalu besar"
    
    print(f"{scale:<10.2f} {quality:<10} {size_kb:<15.2f} {status}")
    
    # Cleanup
    if os.path.exists(temp_output):
        os.remove(temp_output)

doc.close()
print("=" * 70)
