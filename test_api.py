#!/usr/bin/env python3
"""
Simple API test script for SiLAKES File Utility API
Usage: python test_api.py
"""

import os
import sys
import requests
from pathlib import Path

# Configuration
API_URL = os.getenv('API_URL', 'http://localhost:5050')
API_KEY = os.getenv('API_KEY', 'default_secret_key')

# Colors for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_success(message):
    print(f"{GREEN}✓{RESET} {message}")

def print_error(message):
    print(f"{RED}✗{RESET} {message}")

def print_info(message):
    print(f"{BLUE}ℹ{RESET} {message}")

def print_warning(message):
    print(f"{YELLOW}⚠{RESET} {message}")

def test_health_check():
    """Test health check endpoint"""
    print(f"\n{BLUE}Testing Health Check...{RESET}")
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print_success(f"Health check passed: {data}")
            return True
        else:
            print_error(f"Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Health check error: {str(e)}")
        return False

def test_unauthorized_access():
    """Test API without key"""
    print(f"\n{BLUE}Testing Unauthorized Access...{RESET}")
    try:
        response = requests.post(f"{API_URL}/api/v1/pdf/compress", timeout=5)
        if response.status_code == 401:
            print_success("Unauthorized access correctly blocked")
            return True
        else:
            print_error(f"Unexpected status code: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Test error: {str(e)}")
        return False

def test_compress_pdf(test_file=None):
    """Test PDF compression"""
    print(f"\n{BLUE}Testing PDF Compression...{RESET}")
    
    if not test_file or not os.path.exists(test_file):
        print_warning("No test PDF file provided. Skipping compression test.")
        print_info("To test compression, run: python test_api.py path/to/test.pdf")
        return None
    
    try:
        headers = {'X-API-Key': API_KEY}
        files = {'file': open(test_file, 'rb')}
        data = {'max_size_kb': 100}
        
        print_info(f"Compressing {test_file}...")
        original_size = os.path.getsize(test_file) / 1024
        print_info(f"Original size: {original_size:.2f} KB")
        
        response = requests.post(
            f"{API_URL}/api/v1/pdf/compress",
            headers=headers,
            files=files,
            data=data,
            timeout=120
        )
        
        if response.status_code == 200:
            output_file = 'test_compressed.pdf'
            with open(output_file, 'wb') as f:
                f.write(response.content)
            
            compressed_size = os.path.getsize(output_file) / 1024
            reduction = ((original_size - compressed_size) / original_size) * 100
            
            print_success(f"Compression successful!")
            print_info(f"Compressed size: {compressed_size:.2f} KB")
            print_info(f"Reduction: {reduction:.1f}%")
            print_info(f"Level used: {response.headers.get('X-Compression-Level', 'unknown')}")
            print_info(f"Output saved to: {output_file}")
            return True
        else:
            print_error(f"Compression failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Test error: {str(e)}")
        return False

def test_merge_pdfs(test_files=None):
    """Test PDF merging"""
    print(f"\n{BLUE}Testing PDF Merge...{RESET}")
    
    if not test_files or len(test_files) < 2:
        print_warning("Need at least 2 PDF files to test merge. Skipping.")
        return None
    
    try:
        headers = {'X-API-Key': API_KEY}
        files = [('files', open(f, 'rb')) for f in test_files if os.path.exists(f)]
        
        if len(files) < 2:
            print_warning("Not enough valid PDF files found. Skipping.")
            return None
        
        print_info(f"Merging {len(files)} PDF files...")
        
        response = requests.post(
            f"{API_URL}/api/v1/pdf/merge",
            headers=headers,
            files=files,
            timeout=120
        )
        
        # Close file handles
        for _, f in files:
            f.close()
        
        if response.status_code == 200:
            output_file = 'test_merged.pdf'
            with open(output_file, 'wb') as f:
                f.write(response.content)
            
            size = os.path.getsize(output_file) / 1024
            pages = response.headers.get('X-Total-Pages', 'unknown')
            
            print_success("Merge successful!")
            print_info(f"Merged size: {size:.2f} KB")
            print_info(f"Total pages: {pages}")
            print_info(f"Output saved to: {output_file}")
            return True
        else:
            print_error(f"Merge failed: {response.status_code}")
            print_error(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print_error(f"Test error: {str(e)}")
        return False

def main():
    """Main test runner"""
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}SiLAKES File Utility API - Test Suite{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    print_info(f"API URL: {API_URL}")
    print_info(f"API Key: {'*' * len(API_KEY)}")
    
    results = []
    
    # Run tests
    results.append(("Health Check", test_health_check()))
    results.append(("Unauthorized Access", test_unauthorized_access()))
    
    # Check for test files in arguments
    if len(sys.argv) > 1:
        test_file = sys.argv[1]
        if os.path.exists(test_file):
            results.append(("PDF Compression", test_compress_pdf(test_file)))
            
            # If multiple files provided, test merge
            if len(sys.argv) > 2:
                merge_files = sys.argv[1:]
                results.append(("PDF Merge", test_merge_pdfs(merge_files)))
    else:
        results.append(("PDF Compression", test_compress_pdf()))
        results.append(("PDF Merge", test_merge_pdfs()))
    
    # Summary
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}Test Summary{RESET}")
    print(f"{BLUE}{'='*60}{RESET}")
    
    passed = sum(1 for _, result in results if result is True)
    failed = sum(1 for _, result in results if result is False)
    skipped = sum(1 for _, result in results if result is None)
    
    for name, result in results:
        if result is True:
            print_success(f"{name}: PASSED")
        elif result is False:
            print_error(f"{name}: FAILED")
        else:
            print_warning(f"{name}: SKIPPED")
    
    print(f"\n{BLUE}Total:{RESET} {len(results)} | ", end="")
    print(f"{GREEN}Passed:{RESET} {passed} | ", end="")
    print(f"{RED}Failed:{RESET} {failed} | ", end="")
    print(f"{YELLOW}Skipped:{RESET} {skipped}")
    
    print(f"\n{BLUE}{'='*60}{RESET}\n")
    
    return 0 if failed == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
