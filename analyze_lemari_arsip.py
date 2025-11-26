import fitz
import os
from PIL import Image
from core.utils import get_file_size_kb

pdf_file = "uploads/lemari_arsip.pdf"
doc = fitz.open(pdf_file)

print("=" * 70)
print("ANALISIS: lemari arsip.pdf")
print("=" * 70)
print(f"File size: {os.path.getsize(pdf_file) / 1024:.2f} KB")
print(f"Pages: {len(doc)}")
print()

# Analyze each page
for page_num in range(len(doc)):
    page = doc[page_num]
    print(f"Page {page_num + 1}:")
    print(f"  Size: {page.rect.width:.0f} x {page.rect.height:.0f}")
    
    # Get images
    image_list = page.get_images()
    print(f"  Images: {len(image_list)}")
    
    # Get text
    text = page.get_text()
    print(f"  Text length: {len(text)} characters")
    print()

doc.close()

# Test different scales manually
print("=" * 70)
print("TESTING DIFFERENT SCALES:")
print("=" * 70)
print(f"{'Scale':<10} {'Quality':<10} {'Size (KB)':<15} {'Status'}")
print("-" * 70)

doc = fitz.open(pdf_file)
target = 50

scales_to_test = [
    (0.7, 60),
    (0.65, 55),
    (0.6, 50),
    (0.55, 45),
    (0.5, 40),
    (0.45, 35),
    (0.4, 30)
]

for scale, quality in scales_to_test:
    temp_output = f'uploads/test_lemari_s{int(scale*100)}.pdf'
    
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
    if 47 <= size_kb <= 52.5:
        status = "✅ PERFECT"
    elif size_kb < 47:
        status = "⚠️ Too small"
    else:
        status = "⚠️ Too large"
    
    print(f"{scale:<10.2f} {quality:<10} {size_kb:<15.2f} {status}")
    
    # Cleanup
    if os.path.exists(temp_output):
        os.remove(temp_output)

doc.close()
print("=" * 70)
