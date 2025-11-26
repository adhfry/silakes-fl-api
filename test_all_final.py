import os
import shutil
from core.compressor import PDFCompressor

print("=" * 80)
print("COMPREHENSIVE COMPRESSION TEST - FINAL")
print("=" * 80)

test_cases = [
    {
        "name": "lemari arsip.pdf (Image-heavy)",
        "source": r"D:\Project Web\Fl\lemari arsip.pdf",
        "dest": "uploads/lemari_arsip.pdf",
        "output": "uploads/lemari_compressed.pdf",
        "target": 50
    },
    {
        "name": "ijds PDF (Text-heavy)",
        "source": "uploads/ijds-0202004_1764143714110.pdf",
        "dest": "uploads/ijds-0202004_1764143714110.pdf",
        "output": "uploads/ijds_compressed.pdf",
        "target": 50
    },
    {
        "name": "Article PDF (Mixed)",
        "source": "uploads/5848-Article_Text-22466-1-10-20240903_1764143798500.pdf",
        "dest": "uploads/5848-Article_Text-22466-1-10-20240903_1764143798500.pdf",
        "output": "uploads/article_compressed.pdf",
        "target": 100
    }
]

results = []

for i, test in enumerate(test_cases, 1):
    print(f"\nTest {i}: {test['name']}")
    print("-" * 80)
    
    # Copy if needed
    if test['source'] != test['dest'] and os.path.exists(test['source']):
        shutil.copy(test['source'], test['dest'])
    
    if not os.path.exists(test['dest']):
        print(f"  SKIPPED: File not found")
        continue
    
    original_size = os.path.getsize(test['dest']) / 1024
    print(f"  Original: {original_size:.2f} KB")
    print(f"  Target: {test['target']} KB")
    
    compressor = PDFCompressor(test['dest'], test['output'], max_size_kb=test['target'])
    success, final_path, size_kb, level = compressor.compress()
    
    min_accept = test['target'] * 0.94
    max_accept = test['target'] * 1.05
    in_range = min_accept <= size_kb <= max_accept
    
    print(f"  Result: {size_kb:.2f} KB")
    print(f"  Level: {level}")
    print(f"  Reduction: {((original_size - size_kb) / original_size * 100):.1f}%")
    print(f"  Status: {'PERFECT' if in_range else 'OUT OF RANGE'}")
    print(f"  Range: {min_accept:.1f} - {max_accept:.1f} KB")
    
    results.append({
        "name": test['name'],
        "original": original_size,
        "target": test['target'],
        "result": size_kb,
        "level": level,
        "in_range": in_range
    })

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print(f"{'Test':<30} {'Original':<12} {'Target':<10} {'Result':<12} {'Status'}")
print("-" * 80)

for r in results:
    status = "OK" if r['in_range'] else "FAIL"
    print(f"{r['name']:<30} {r['original']:>8.2f} KB  {r['target']:>5} KB  {r['result']:>8.2f} KB  {status}")

print("=" * 80)

# Check all pass
all_pass = all(r['in_range'] for r in results)
print(f"\nOverall: {'ALL TESTS PASSED' if all_pass else 'SOME TESTS FAILED'}")
print("=" * 80)
