import fitz
import os
from PIL import Image
from core.utils import get_file_size_kb

doc = fitz.open('uploads/lemari_arsip.pdf')

print('Testing LARGER scales for image-heavy PDF:')
print(f"{'Scale':<10} {'Quality':<10} {'Size (KB)':<15} {'Status'}")
print('-' * 70)

scales = [
    (1.0, 85),
    (0.95, 80),
    (0.9, 75),
    (0.85, 70),
    (0.8, 65),
    (0.75, 60)
]

for scale, quality in scales:
    temp_output = f'uploads/test_s{int(scale*100)}.pdf'
    writer = fitz.open()
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        mat = fitz.Matrix(scale, scale)
        pix = page.get_pixmap(matrix=mat, alpha=False)
        img = Image.frombytes('RGB', [pix.width, pix.height], pix.samples)
        
        import io
        img_bytes = io.BytesIO()
        img.save(img_bytes, format='JPEG', quality=quality, optimize=True)
        img_bytes.seek(0)
        
        new_page = writer.new_page(width=page.rect.width, height=page.rect.height)
        new_page.insert_image(new_page.rect, stream=img_bytes.getvalue())
    
    writer.save(temp_output, garbage=4, deflate=True, clean=True)
    writer.close()
    
    size_kb = get_file_size_kb(temp_output)
    
    status = ''
    if 47 <= size_kb <= 52.5:
        status = '✅ PERFECT'
    elif size_kb < 47:
        status = '⚠️ Too small'
    else:
        status = '⚠️ Too large'
    
    print(f'{scale:<10.2f} {quality:<10} {size_kb:<15.2f} {status}')
    
    if os.path.exists(temp_output):
        os.remove(temp_output)

doc.close()
