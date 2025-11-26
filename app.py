import os
import shutil
import sys
from flask import Flask, request, send_file, jsonify
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from core.compressor import PDFCompressor, ImageCompressor
from core.merger import PDFMerger
from core.utils import allowed_file, create_zip_from_files, generate_unique_filename, cleanup_temp_files, parse_page_ranges

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = int(os.getenv('MAX_CONTENT_LENGTH', 52428800))  # 50MB default
app.config['UPLOAD_FOLDER'] = os.getenv('UPLOAD_FOLDER', 'uploads')
app.config['SECRET_KEY'] = os.getenv('SILAKES_SECRET_KEY', 'default_secret_key')

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


# Middleware: API Key Authorization
@app.before_request
def authorize():
    """Check API Key for all requests except health check"""
    if request.path == '/health':
        return None
    
    api_key = request.headers.get('X-API-Key')
    if api_key != app.config['SECRET_KEY']:
        return jsonify({'error': 'Unauthorized', 'message': 'Invalid or missing API Key'}), 401


# Health Check Endpoint
@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'SiLAKES File Utility API',
        'version': '1.1'
    }), 200


# API v1 Routes
@app.route('/api/v1/pdf/compress', methods=['POST'])
def compress_pdf():
    try:
        if 'file' not in request.files: return jsonify({'error': 'No file'}), 400
        file = request.files['file']
        
        # FIX: Tambahkan parameter kedua {'pdf'} agar JPG tidak masuk ke sini
        if file.filename == '' or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid file. Only PDF allowed'}), 400
        
        # --- DEBUGGING SECTION ---
        # Kode ini akan mencetak data yang diterima ke terminal/log container
        raw_max_size = request.form.get('max_size_kb', '100')
        print(f"DEBUG LOG: Filename: {file.filename}", file=sys.stderr)
        print(f"DEBUG LOG: Target Size: {raw_max_size} KB", file=sys.stderr)
        # -------------------------

        try:
            max_size_kb = int(raw_max_size)
        except ValueError:
            return jsonify({'error': 'max_size_kb must be an integer'}), 400

        input_filename = generate_unique_filename(file.filename)
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], input_filename)
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], f"compressed_{input_filename}")
        
        file.save(input_path)
        
        compressor = PDFCompressor(input_path, output_path, max_size_kb)
        success, final_path, size, level = compressor.compress()
        
        if success:
            response = send_file(final_path, mimetype='application/pdf', as_attachment=True, download_name=f"compressed_{secure_filename(file.filename)}")
            
            # Header ini bisa Anda cek di Inspect Element -> Network (Response Headers)
            response.headers['X-Original-Size-KB'] = f"{os.path.getsize(input_path) / 1024:.2f}"
            response.headers['X-Compressed-Size-KB'] = f"{size:.2f}"
            response.headers['X-Target-Size-KB'] = str(max_size_kb) 
            response.headers['X-Compression-Level'] = level
            
            @response.call_on_close
            def cleanup(): cleanup_temp_files(input_path, final_path)
            return response
        else:
            cleanup_temp_files(input_path)
            return jsonify({'error': 'Compression failed'}), 500
    except Exception as e:
        # Cetak error detail ke log server
        print(f"ERROR LOG: {str(e)}", file=sys.stderr)
        return jsonify({'error': str(e)}), 500


@app.route('/api/v1/pdf/merge', methods=['POST'])
def merge_pdf():
    """
    Merge multiple PDF files into one
    Body params:
        - files: List of PDF files (required, minimum 2 files)
    """
    try:
        # Validate files
        if 'files' not in request.files:
            return jsonify({'error': 'No files provided'}), 400
        
        files = request.files.getlist('files')
        
        if len(files) < 2:
            return jsonify({'error': 'At least 2 files required for merging'}), 400
        
        # Save uploaded files
        input_paths = []
        for file in files:
            if file.filename == '':
                continue
            
            if not allowed_file(file.filename):
                cleanup_temp_files(*input_paths)
                return jsonify({'error': f'File type not allowed: {file.filename}'}), 400
            
            filename = generate_unique_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            input_paths.append(filepath)
        
        if len(input_paths) < 2:
            cleanup_temp_files(*input_paths)
            return jsonify({'error': 'At least 2 valid PDF files required'}), 400
        
        # Merge PDFs
        output_filename = f"merged_{generate_unique_filename('document.pdf')}"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        success, final_path, size_kb, page_count = PDFMerger.merge(input_paths, output_path)
        
        if success:
            # Send merged file
            response = send_file(
                final_path,
                mimetype='application/pdf',
                as_attachment=True,
                download_name='merged_document.pdf'
            )
            
            # Add metadata headers
            response.headers['X-Merged-Size-KB'] = f"{size_kb:.2f}"
            response.headers['X-Total-Pages'] = str(page_count)
            response.headers['X-Files-Merged'] = str(len(input_paths))
            
            # Cleanup after response
            @response.call_on_close
            def cleanup():
                cleanup_temp_files(final_path, *input_paths)
            
            return response
        else:
            cleanup_temp_files(*input_paths)
            return jsonify({'error': 'Merge failed'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
@app.route('/api/v1/pdf/split', methods=['POST'])
def split_pdf():
    try:
        if 'file' not in request.files: return jsonify({'error': 'No file'}), 400
        file = request.files['file']
        pages_str = request.form.get('pages') # "1-3, 5"
        
        if file.filename == '' or not allowed_file(file.filename, {'pdf'}):
            return jsonify({'error': 'Invalid PDF'}), 400
            
        page_ranges = parse_page_ranges(pages_str)
        if not page_ranges:
            return jsonify({'error': 'Invalid page format. Use "1-5, 8"'}), 400
            
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], generate_unique_filename(file.filename))
        file.save(input_path)
        
        # Create temp dir for split files
        split_dir = os.path.join(app.config['UPLOAD_FOLDER'], f"split_{int(os.path.getmtime(input_path))}")
        os.makedirs(split_dir, exist_ok=True)
        
        success, output_files = PDFMerger.split(input_path, split_dir, page_ranges)
        
        if success and output_files:
            # If single file, return it directly
            if len(output_files) == 1:
                final_path = output_files[0]
                response = send_file(final_path, mimetype='application/pdf', as_attachment=True, download_name='split_document.pdf')
                @response.call_on_close
                def cleanup(): 
                    cleanup_temp_files(input_path)
                    shutil.rmtree(split_dir)
                return response
            else:
                # If multiple files, zip them
                zip_path = os.path.join(app.config['UPLOAD_FOLDER'], f"split_files_{int(os.path.getmtime(input_path))}.zip")
                create_zip_from_files(output_files, zip_path)
                
                response = send_file(zip_path, mimetype='application/zip', as_attachment=True, download_name='split_documents.zip')
                @response.call_on_close
                def cleanup():
                    cleanup_temp_files(input_path, zip_path)
                    shutil.rmtree(split_dir)
                return response
        else:
            cleanup_temp_files(input_path)
            shutil.rmtree(split_dir)
            return jsonify({'error': 'Split failed'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/v1/image/compress', methods=['POST'])
def compress_image():
    """
    Compress image file (JPG/PNG)
    Body params:
        - file: Image file (required)
        - quality: JPEG quality 0-100 (optional, default: 60)
        - max_width: Maximum width in pixels (optional, default: 800)
    """
    try:
        # Validate file
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'Empty filename'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed. Only JPG/PNG accepted'}), 400
        
        # Get parameters
        quality = int(request.form.get('quality', 60))
        max_width = int(request.form.get('max_width', 800))
        
        # Validate parameters
        if quality < 0 or quality > 100:
            return jsonify({'error': 'Quality must be between 0 and 100'}), 400
        
        # Generate unique filenames
        input_filename = generate_unique_filename(file.filename)
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], input_filename)
        output_filename = f"compressed_{input_filename.rsplit('.', 1)[0]}.jpg"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        # Save uploaded file
        file.save(input_path)
        
        # Compress image
        success, final_path, final_size_kb = ImageCompressor.compress(
            input_path, output_path, quality, max_width
        )
        
        if success:
            # Send compressed file
            response = send_file(
                final_path,
                mimetype='image/jpeg',
                as_attachment=True,
                download_name=f"compressed_{secure_filename(file.filename.rsplit('.', 1)[0])}.jpg"
            )
            
            # Add metadata headers
            response.headers['X-Original-Size-KB'] = f"{os.path.getsize(input_path) / 1024:.2f}"
            response.headers['X-Compressed-Size-KB'] = f"{final_size_kb:.2f}"
            response.headers['X-Quality'] = str(quality)
            
            # Cleanup after response
            @response.call_on_close
            def cleanup():
                cleanup_temp_files(input_path, final_path)
            
            return response
        else:
            cleanup_temp_files(input_path)
            return jsonify({'error': 'Image compression failed'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# Error Handlers
@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({
        'error': 'File too large',
        'message': f'Maximum file size is {app.config["MAX_CONTENT_LENGTH"] / 1024 / 1024}MB'
    }), 413


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Development server
    app.run(host='0.0.0.0', port=5050, debug=os.getenv('FLASK_ENV') == 'development')
