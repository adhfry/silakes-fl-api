# API Usage Examples

Contoh penggunaan API SiLAKES File Utility dalam berbagai bahasa pemrograman.

## Environment Setup

```bash
export API_URL="https://fl.silakes.labkesdasumenep.id"
export API_KEY="your_secret_key_here"
```

---

## 1. cURL Examples

### Health Check
```bash
curl -X GET \
  $API_URL/health
```

### Compress PDF
```bash
curl -X POST \
  $API_URL/api/v1/pdf/compress \
  -H "X-API-Key: $API_KEY" \
  -F "file=@document.pdf" \
  -F "max_size_kb=50" \
  -o compressed_output.pdf \
  -v
```

### Merge PDFs
```bash
curl -X POST \
  $API_URL/api/v1/pdf/merge \
  -H "X-API-Key: $API_KEY" \
  -F "files=@file1.pdf" \
  -F "files=@file2.pdf" \
  -F "files=@file3.pdf" \
  -o merged_output.pdf
```

### Compress Image
```bash
curl -X POST \
  $API_URL/api/v1/image/compress \
  -H "X-API-Key: $API_KEY" \
  -F "file=@photo.jpg" \
  -F "quality=70" \
  -F "max_width=1024" \
  -o compressed_photo.jpg
```

---

## 2. PHP (Laravel) Example

### Service Class

```php
<?php

namespace App\Services;

use Illuminate\Support\Facades\Http;
use Illuminate\Http\UploadedFile;

class FileUtilityService
{
    private $apiUrl;
    private $apiKey;

    public function __construct()
    {
        $this->apiUrl = config('services.file_utility.url');
        $this->apiKey = config('services.file_utility.key');
    }

    /**
     * Compress PDF file
     */
    public function compressPdf(UploadedFile $file, int $maxSizeKb = 100)
    {
        $response = Http::withHeaders([
                'X-API-Key' => $this->apiKey
            ])
            ->attach('file', file_get_contents($file->getRealPath()), $file->getClientOriginalName())
            ->post("{$this->apiUrl}/api/v1/pdf/compress", [
                'max_size_kb' => $maxSizeKb
            ]);

        if ($response->successful()) {
            return [
                'success' => true,
                'content' => $response->body(),
                'original_size' => $response->header('X-Original-Size-KB'),
                'compressed_size' => $response->header('X-Compressed-Size-KB'),
                'level' => $response->header('X-Compression-Level')
            ];
        }

        return [
            'success' => false,
            'error' => $response->json()['error'] ?? 'Compression failed'
        ];
    }

    /**
     * Merge multiple PDFs
     */
    public function mergePdfs(array $files)
    {
        $request = Http::withHeaders([
            'X-API-Key' => $this->apiKey
        ]);

        foreach ($files as $file) {
            $request->attach(
                'files',
                file_get_contents($file->getRealPath()),
                $file->getClientOriginalName()
            );
        }

        $response = $request->post("{$this->apiUrl}/api/v1/pdf/merge");

        if ($response->successful()) {
            return [
                'success' => true,
                'content' => $response->body(),
                'size' => $response->header('X-Merged-Size-KB'),
                'pages' => $response->header('X-Total-Pages')
            ];
        }

        return [
            'success' => false,
            'error' => $response->json()['error'] ?? 'Merge failed'
        ];
    }

    /**
     * Compress image
     */
    public function compressImage(UploadedFile $file, int $quality = 60, int $maxWidth = 800)
    {
        $response = Http::withHeaders([
                'X-API-Key' => $this->apiKey
            ])
            ->attach('file', file_get_contents($file->getRealPath()), $file->getClientOriginalName())
            ->post("{$this->apiUrl}/api/v1/image/compress", [
                'quality' => $quality,
                'max_width' => $maxWidth
            ]);

        if ($response->successful()) {
            return [
                'success' => true,
                'content' => $response->body(),
                'original_size' => $response->header('X-Original-Size-KB'),
                'compressed_size' => $response->header('X-Compressed-Size-KB')
            ];
        }

        return [
            'success' => false,
            'error' => $response->json()['error'] ?? 'Compression failed'
        ];
    }
}
```

### Controller Usage

```php
<?php

namespace App\Http\Controllers;

use App\Services\FileUtilityService;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Storage;

class DocumentController extends Controller
{
    protected $fileUtility;

    public function __construct(FileUtilityService $fileUtility)
    {
        $this->fileUtility = $fileUtility;
    }

    public function uploadDocument(Request $request)
    {
        $request->validate([
            'document' => 'required|file|mimes:pdf|max:51200' // 50MB
        ]);

        $file = $request->file('document');

        // Compress PDF to 100KB
        $result = $this->fileUtility->compressPdf($file, 100);

        if ($result['success']) {
            // Save compressed file
            $filename = 'documents/' . uniqid() . '.pdf';
            Storage::put($filename, $result['content']);

            return response()->json([
                'message' => 'Document uploaded and compressed successfully',
                'filename' => $filename,
                'original_size' => $result['original_size'] . ' KB',
                'compressed_size' => $result['compressed_size'] . ' KB',
                'compression_level' => $result['level']
            ]);
        }

        return response()->json([
            'message' => 'Compression failed',
            'error' => $result['error']
        ], 500);
    }
}
```

### Config (config/services.php)

```php
'file_utility' => [
    'url' => env('FILE_UTILITY_URL', 'https://fl.silakes.labkesdasumenep.id'),
    'key' => env('FILE_UTILITY_KEY'),
],
```

---

## 3. JavaScript (Node.js) Example

```javascript
const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');

const API_URL = 'https://fl.silakes.labkesdasumenep.id';
const API_KEY = 'your_secret_key_here';

/**
 * Compress PDF
 */
async function compressPdf(filePath, maxSizeKb = 100) {
    try {
        const form = new FormData();
        form.append('file', fs.createReadStream(filePath));
        form.append('max_size_kb', maxSizeKb);

        const response = await axios.post(
            `${API_URL}/api/v1/pdf/compress`,
            form,
            {
                headers: {
                    ...form.getHeaders(),
                    'X-API-Key': API_KEY
                },
                responseType: 'arraybuffer'
            }
        );

        // Save compressed file
        fs.writeFileSync('compressed_output.pdf', response.data);

        console.log('Compression successful!');
        console.log('Original Size:', response.headers['x-original-size-kb'], 'KB');
        console.log('Compressed Size:', response.headers['x-compressed-size-kb'], 'KB');
        console.log('Level:', response.headers['x-compression-level']);

        return response.data;
    } catch (error) {
        console.error('Compression failed:', error.response?.data || error.message);
        throw error;
    }
}

/**
 * Merge PDFs
 */
async function mergePdfs(filePaths) {
    try {
        const form = new FormData();
        
        filePaths.forEach(filePath => {
            form.append('files', fs.createReadStream(filePath));
        });

        const response = await axios.post(
            `${API_URL}/api/v1/pdf/merge`,
            form,
            {
                headers: {
                    ...form.getHeaders(),
                    'X-API-Key': API_KEY
                },
                responseType: 'arraybuffer'
            }
        );

        fs.writeFileSync('merged_output.pdf', response.data);

        console.log('Merge successful!');
        console.log('Size:', response.headers['x-merged-size-kb'], 'KB');
        console.log('Pages:', response.headers['x-total-pages']);

        return response.data;
    } catch (error) {
        console.error('Merge failed:', error.response?.data || error.message);
        throw error;
    }
}

// Usage
compressPdf('./document.pdf', 50);
mergePdfs(['./file1.pdf', './file2.pdf', './file3.pdf']);
```

---

## 4. Python Example

```python
import requests
import os

API_URL = "https://fl.silakes.labkesdasumenep.id"
API_KEY = "your_secret_key_here"

def compress_pdf(file_path, max_size_kb=100):
    """Compress PDF file"""
    url = f"{API_URL}/api/v1/pdf/compress"
    headers = {"X-API-Key": API_KEY}
    
    with open(file_path, 'rb') as f:
        files = {'file': f}
        data = {'max_size_kb': max_size_kb}
        
        response = requests.post(url, headers=headers, files=files, data=data)
    
    if response.status_code == 200:
        output_path = 'compressed_output.pdf'
        with open(output_path, 'wb') as f:
            f.write(response.content)
        
        print(f"Compression successful!")
        print(f"Original Size: {response.headers.get('X-Original-Size-KB')} KB")
        print(f"Compressed Size: {response.headers.get('X-Compressed-Size-KB')} KB")
        print(f"Level: {response.headers.get('X-Compression-Level')}")
        
        return output_path
    else:
        print(f"Compression failed: {response.json()}")
        return None

def merge_pdfs(file_paths):
    """Merge multiple PDF files"""
    url = f"{API_URL}/api/v1/pdf/merge"
    headers = {"X-API-Key": API_KEY}
    
    files = [('files', open(path, 'rb')) for path in file_paths]
    
    response = requests.post(url, headers=headers, files=files)
    
    # Close all file handles
    for _, f in files:
        f.close()
    
    if response.status_code == 200:
        output_path = 'merged_output.pdf'
        with open(output_path, 'wb') as f:
            f.write(response.content)
        
        print(f"Merge successful!")
        print(f"Size: {response.headers.get('X-Merged-Size-KB')} KB")
        print(f"Pages: {response.headers.get('X-Total-Pages')}")
        
        return output_path
    else:
        print(f"Merge failed: {response.json()}")
        return None

# Usage
compress_pdf('./document.pdf', 50)
merge_pdfs(['./file1.pdf', './file2.pdf', './file3.pdf'])
```

---

## 5. Vue.js (Frontend) Example

```vue
<template>
  <div class="file-upload">
    <h3>Upload & Compress PDF</h3>
    
    <input
      type="file"
      ref="fileInput"
      @change="handleFileSelect"
      accept=".pdf"
    />
    
    <div v-if="selectedFile">
      <p>Selected: {{ selectedFile.name }} ({{ formatSize(selectedFile.size) }})</p>
      
      <label>
        Target Size (KB):
        <input v-model.number="maxSizeKb" type="number" min="10" />
      </label>
      
      <button @click="compressPdf" :disabled="uploading">
        {{ uploading ? 'Processing...' : 'Compress & Upload' }}
      </button>
    </div>
    
    <div v-if="result" class="result">
      <h4>Compression Result:</h4>
      <p>Original: {{ result.originalSize }} KB</p>
      <p>Compressed: {{ result.compressedSize }} KB</p>
      <p>Level: {{ result.level }}</p>
      <p>Reduction: {{ result.reduction }}%</p>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'FileUpload',
  data() {
    return {
      selectedFile: null,
      maxSizeKb: 100,
      uploading: false,
      result: null
    };
  },
  methods: {
    handleFileSelect(event) {
      this.selectedFile = event.target.files[0];
      this.result = null;
    },
    
    async compressPdf() {
      if (!this.selectedFile) return;
      
      this.uploading = true;
      this.result = null;
      
      try {
        const formData = new FormData();
        formData.append('file', this.selectedFile);
        formData.append('max_size_kb', this.maxSizeKb);
        
        // First, call backend Laravel API
        const response = await axios.post('/api/documents/compress', formData, {
          headers: {
            'Content-Type': 'multipart/form-data'
          },
          responseType: 'blob'
        });
        
        // Get metadata from response headers
        const originalSize = response.headers['x-original-size-kb'];
        const compressedSize = response.headers['x-compressed-size-kb'];
        const level = response.headers['x-compression-level'];
        
        this.result = {
          originalSize: parseFloat(originalSize).toFixed(2),
          compressedSize: parseFloat(compressedSize).toFixed(2),
          level: level,
          reduction: (((originalSize - compressedSize) / originalSize) * 100).toFixed(1)
        };
        
        // Download compressed file
        const url = window.URL.createObjectURL(response.data);
        const link = document.createElement('a');
        link.href = url;
        link.setAttribute('download', `compressed_${this.selectedFile.name}`);
        document.body.appendChild(link);
        link.click();
        link.remove();
        
        this.$toast.success('File compressed successfully!');
        
      } catch (error) {
        console.error('Compression failed:', error);
        this.$toast.error(error.response?.data?.message || 'Compression failed');
      } finally {
        this.uploading = false;
      }
    },
    
    formatSize(bytes) {
      return (bytes / 1024).toFixed(2) + ' KB';
    }
  }
};
</script>
```

---

## Error Handling

### Common Errors

```json
// 401 - Unauthorized
{
  "error": "Unauthorized",
  "message": "Invalid or missing API Key"
}

// 400 - Bad Request
{
  "error": "No file provided"
}

// 413 - File Too Large
{
  "error": "File too large",
  "message": "Maximum file size is 50MB"
}

// 500 - Internal Error
{
  "error": "Compression failed",
  "details": "level3_failed: ..."
}
```

---

## Rate Limiting

Untuk production, pertimbangkan implementasi rate limiting:

```nginx
# Di Nginx config
limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/s;
limit_req zone=api_limit burst=20 nodelay;
```

---

## Best Practices

1. **Always handle errors gracefully**
2. **Set appropriate timeouts** (compress can take time)
3. **Validate file types** before sending
4. **Use async/await** for better code readability
5. **Stream large files** instead of loading into memory
6. **Implement retry logic** for network failures
7. **Log all API calls** for debugging

---

Untuk contoh lebih lanjut, lihat dokumentasi di [README.md](README.md)
