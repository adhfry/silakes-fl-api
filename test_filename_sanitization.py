from core.utils import generate_unique_filename

print("=" * 80)
print("FILENAME SANITIZATION TEST")
print("=" * 80)
print()

test_cases = [
    # (input, description)
    ("WhatsApp Image 2025-11-26 at 19.jpg", "WhatsApp with spaces and 'at'"),
    ("document (1).pdf", "Filename with parentheses"),
    ("file name with spaces.png", "Simple spaces"),
    ("文档.pdf", "Chinese characters"),
    ("café résumé.pdf", "Accented characters"),
    ("file@#$%^&*.jpg", "Special characters"),
    ("very_long_filename_that_exceeds_fifty_characters_and_should_be_truncated_properly.pdf", "Very long name"),
    ("file___with___multiple___underscores.jpg", "Multiple underscores"),
    ("....pdf", "Only dots"),
    ("___file___.png", "Leading/trailing underscores"),
    ("FILE NAME IN CAPS.PDF", "All caps with spaces"),
    ("my-document-2025.pdf", "Hyphens (should be kept)"),
    ("file.tar.gz", "Multiple extensions"),
    ("noextension", "No extension"),
    ("", "Empty filename"),
    ("   ", "Only spaces"),
]

print(f"{'Original':<60} {'Sanitized'}")
print("-" * 80)

for original, description in test_cases:
    try:
        sanitized = generate_unique_filename(original)
        status = "✅"
        
        # Check if filename is safe
        if ' ' in sanitized:
            status = "⚠️ Contains space"
        elif any(c in sanitized for c in ['@', '#', '$', '%', '^', '&', '*', '(', ')', '+', '=', '[', ']', '{', '}', '|', '\\', '/', ':', ';', '"', "'", '<', '>', '?']):
            status = "⚠️ Contains special char"
        
        # Extract just the name without timestamp for display
        import re
        match = re.match(r'(.+?)_\d+(\.\w+)?$', sanitized)
        if match:
            display_name = match.group(1) + (match.group(2) or '')
        else:
            display_name = sanitized
            
        print(f"{original[:55]:<55} {display_name} {status}")
    except Exception as e:
        print(f"{original[:55]:<55} ERROR: {str(e)}")

print("-" * 80)
print()

# Test that files can actually be created
print("Testing file creation:")
print("-" * 80)

import os
test_dir = "uploads"
os.makedirs(test_dir, exist_ok=True)

problem_filenames = [
    "WhatsApp Image 2025-11-26 at 19.jpg",
    "document (1).pdf",
    "file name with spaces.png"
]

for original in problem_filenames:
    try:
        safe_name = generate_unique_filename(original)
        test_path = os.path.join(test_dir, safe_name)
        
        # Try to create file
        with open(test_path, 'w') as f:
            f.write("test")
        
        # Check if file exists
        if os.path.exists(test_path):
            print(f"✅ '{original}' -> Created as '{safe_name}'")
            os.remove(test_path)  # Cleanup
        else:
            print(f"❌ '{original}' -> Failed to create")
            
    except Exception as e:
        print(f"❌ '{original}' -> Error: {str(e)}")

print()
print("=" * 80)
print("TEST COMPLETE")
print("=" * 80)
