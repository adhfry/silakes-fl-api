import os
from core.compressor import PDFCompressor

test_file = 'uploads/5848-Article_Text-22466-1-10-20240903_1764143798500.pdf'
output_file = 'uploads/test_gs_513kb.pdf'

compressor = PDFCompressor(test_file, output_file, max_size_kb=100)

print('=' * 60)
print(f'Ghostscript: {compressor.use_ghostscript} ({compressor.gs_command})')
print('=' * 60)

original_size = os.path.getsize(test_file) / 1024
print(f'Original: {original_size:.2f} KB')
print(f'Target: 100 KB\n')

success, final_path, size_kb, level = compressor.compress()

if success:
    print(f'✅ SUCCESS!')
    print(f'Compressed: {size_kb:.2f} KB')
    print(f'Reduction: {((original_size - size_kb) / original_size * 100):.1f}%')
    print(f'Level: {level}')
    achieved = '✅ YES' if size_kb <= 100 else '❌ NO'
    print(f'Target achieved: {achieved}')
