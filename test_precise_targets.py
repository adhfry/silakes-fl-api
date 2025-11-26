import os
import shutil
from core.compressor import PDFCompressor

# Test file
source = r"D:\Project Web\Fl\lemari arsip.pdf"
test_file = "uploads/lemari_arsip_test.pdf"

if os.path.exists(source):
    shutil.copy(source, test_file)
else:
    print("Source file not found!")
    exit(1)

original_size = os.path.getsize(test_file) / 1024

print("=" * 80)
print("PRECISE TARGET TESTING")
print("=" * 80)
print(f"Original file: lemari arsip.pdf ({original_size:.2f} KB)")
print()

# Test different targets
targets = [30, 40, 47, 49, 50, 60, 70, 80, 90, 100]

results = []

for target in targets:
    print(f"Testing target: {target} KB")
    print("-" * 80)
    
    output_file = f"uploads/test_target_{target}.pdf"
    
    compressor = PDFCompressor(test_file, output_file, max_size_kb=target)
    success, final_path, size_kb, level = compressor.compress()
    
    min_accept = target * 0.94
    max_accept = target  # NEVER exceed
    
    in_range = min_accept <= size_kb <= max_accept
    exceeded = size_kb > max_accept
    too_small = size_kb < min_accept
    
    status = "OK" if in_range else ("EXCEED!" if exceeded else "TOO SMALL")
    
    print(f"  Result: {size_kb:.2f} KB")
    print(f"  Acceptable range: {min_accept:.2f} - {max_accept:.2f} KB")
    print(f"  Status: {status}")
    print(f"  Level: {level}")
    
    if exceeded:
        print(f"  ERROR: Exceeded target by {size_kb - max_accept:.2f} KB!")
    elif too_small:
        print(f"  WARNING: Below minimum by {min_accept - size_kb:.2f} KB")
    
    print()
    
    results.append({
        "target": target,
        "result": size_kb,
        "min": min_accept,
        "max": max_accept,
        "status": status,
        "exceeded": exceeded,
        "level": level
    })
    
    # Cleanup
    if os.path.exists(output_file):
        os.remove(output_file)

print("=" * 80)
print("SUMMARY")
print("=" * 80)
print(f"{'Target':<10} {'Min':<10} {'Result':<12} {'Max':<10} {'Status':<12} {'Error'}")
print("-" * 80)

for r in results:
    error = ""
    if r["exceeded"]:
        error = f"+{r['result'] - r['max']:.2f} KB (OVER!)"
    elif r["result"] < r["min"]:
        error = f"-{r['min'] - r['result']:.2f} KB"
    
    print(f"{r['target']:<10} {r['min']:<10.2f} {r['result']:<12.2f} {r['max']:<10.2f} {r['status']:<12} {error}")

print("=" * 80)

# Count issues
exceeds = sum(1 for r in results if r["exceeded"])
too_small = sum(1 for r in results if r["result"] < r["min"])
ok = sum(1 for r in results if r["status"] == "OK")

print(f"\nResults: {ok}/{len(results)} OK")
print(f"Exceeded target: {exceeds}")
print(f"Below minimum: {too_small}")

if exceeds > 0:
    print("\nCRITICAL: Some results EXCEEDED target! This must be fixed!")
elif ok == len(results):
    print("\nSUCCESS: All results within acceptable range!")
else:
    print("\nWARNING: Some results below minimum (but didn't exceed target)")

print("=" * 80)
