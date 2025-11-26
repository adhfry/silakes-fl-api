import os
import time
import zipfile
from werkzeug.utils import secure_filename

# Default allowed extensions
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg'}

def allowed_file(filename, allowed_extensions=None):
    """
    Check if file extension is allowed.
    Usage: allowed_file('file.pdf', {'pdf'})
    """
    if allowed_extensions is None:
        allowed_extensions = ALLOWED_EXTENSIONS
        
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

def get_file_size_kb(filepath):
    """Get file size in KB"""
    if os.path.exists(filepath):
        return os.path.getsize(filepath) / 1024
    return 0

def generate_unique_filename(original_filename):
    """
    Generate unique filename with timestamp and proper sanitization.
    Handles filenames with spaces, special characters, and unicode.
    """
    # First, secure the filename (removes dangerous characters)
    safe_name = secure_filename(original_filename)
    
    # If secure_filename returns empty (all special chars), use default
    if not safe_name or safe_name == '':
        safe_name = "file"
    
    # Split name and extension
    if '.' in safe_name:
        name, ext = safe_name.rsplit('.', 1)
        ext = '.' + ext.lower()
    else:
        name = safe_name
        ext = ''
    
    # Remove any remaining problematic characters
    import re
    name = re.sub(r'[^\w\-]', '_', name)  # Replace non-alphanumeric (except - and _) with _
    name = re.sub(r'_+', '_', name)  # Replace multiple underscores with single
    name = name.strip('_')  # Remove leading/trailing underscores
    
    # If name is empty after sanitization, use default
    if not name:
        name = "file"
    
    # Limit name length to 50 characters
    if len(name) > 50:
        name = name[:50]
    
    # Generate timestamp
    timestamp = int(time.time() * 1000)
    
    return f"{name}_{timestamp}{ext}"

def cleanup_temp_files(*filepaths):
    """Remove temporary files"""
    for filepath in filepaths:
        try:
            if filepath and os.path.exists(filepath):
                os.remove(filepath)
        except Exception as e:
            print(f"Error removing file {filepath}: {str(e)}")

def create_zip_from_files(file_paths, output_path):
    """Create a ZIP file from a list of files"""
    with zipfile.ZipFile(output_path, 'w') as zipf:
        for file in file_paths:
            zipf.write(file, os.path.basename(file))
    return output_path

def parse_page_ranges(range_string):
    """
    Parse string like "1-5, 8, 11-13" into list of tuples [(0, 4), (7, 7), (10, 12)]
    Returns None if format is invalid.
    NOTE: User input is 1-based, we convert to 0-based for PyPDF2.
    """
    if not range_string:
        return None
    
    ranges = []
    try:
        parts = range_string.split(',')
        for part in parts:
            part = part.strip()
            if '-' in part:
                start, end = part.split('-')
                # Convert 1-based to 0-based
                ranges.append((int(start) - 1, int(end) - 1))
            else:
                page = int(part) - 1
                ranges.append((page, page))
        return ranges
    except ValueError:
        return None