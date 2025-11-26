# Changelog

All notable changes to SiLAKES File Utility API will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2024-05-24

### Added
- Docker support with Dockerfile and docker-compose.yml
- Comprehensive deployment documentation
- API usage examples for multiple languages (PHP, JavaScript, Python, Vue.js)
- Image compression endpoint (`/api/v1/image/compress`)
- Health check endpoint (`/health`)
- Automatic cleanup of temporary files
- Security headers in responses
- Environment variable configuration via .env
- Detailed error handling and logging

### Changed
- Updated compression algorithm with 4-level iterative approach
- Improved PDF compression quality vs size tradeoff
- Enhanced API response with metadata headers
- Optimized Ghostscript parameters for better results

### Security
- API Key authentication middleware
- Port isolation recommendations
- Firewall configuration guidelines
- Security headers implementation

## [1.0.0] - 2024-05-20

### Added
- Initial release
- Basic PDF compression endpoint (`/api/v1/pdf/compress`)
- PDF merge endpoint (`/api/v1/pdf/merge`)
- Smart compression with Ghostscript
- Multi-level compression strategy
- PyPDF2 integration for merging
- Basic error handling
- Flask application structure

### Features
- PDF compression to target size
- Multiple PDF merging
- API key authentication
- File upload handling

---

## [Unreleased]

### Planned for v1.2.0 (Q3 2024)
- PDF split functionality
- Batch processing support
- Async job queue with Celery
- Progress tracking for long operations
- Enhanced image processing (HEIC to JPG conversion)

### Planned for v1.3.0 (Q4 2024)
- OCR integration with Tesseract
- Searchable PDF generation
- Text extraction from scanned documents
- Multi-language OCR support (Indonesian, English)

### Planned for v2.0.0 (Q1 2025)
- Digital watermarking
- QR code generation and embedding
- Document validation system
- Advanced security features
- REST API versioning improvements
- GraphQL API support
- Real-time WebSocket notifications

---

## Version History

| Version | Release Date | Major Changes |
|---------|--------------|---------------|
| 1.1.0   | 2024-05-24   | Docker support, Image compression |
| 1.0.0   | 2024-05-20   | Initial release |

---

## Migration Guides

### Migrating from v1.0.0 to v1.1.0

No breaking changes. All v1.0.0 endpoints remain compatible.

**New features available:**
- Image compression: Use `/api/v1/image/compress`
- Health check: Use `/health` (no auth required)
- Docker deployment: Use provided Dockerfile

**Recommended actions:**
1. Update environment variables (check .env.example)
2. Consider migrating to Docker deployment
3. Update Nginx configuration for better security headers
4. Implement health check monitoring

---

## Support

For issues, feature requests, or questions:
- Create an issue in the repository
- Contact: it@labkesdasumenep.id
- Documentation: [README.md](README.md)

---

**Maintained by:** Tim IT Labkesda Sumenep  
**License:** Proprietary
