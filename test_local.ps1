# Test Script untuk SiLAKES File Utility API
# Usage: .\test_local.ps1

$API_URL = "http://localhost:5050"
$API_KEY = "j3EorKEJeMPiVbbfwCfbDO2Dykr9SpOPPfKdzmD7kY0"

Write-Host ""
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  SiLAKES API - Local Test" -ForegroundColor Green
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

# Test Health Check
Write-Host "Testing Health Check..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "$API_URL/health" -Method Get
    Write-Host "✓ Status: $($health.status)" -ForegroundColor Green
    Write-Host "✓ Service: $($health.service)" -ForegroundColor Green
    Write-Host "✓ Version: $($health.version)" -ForegroundColor Green
} catch {
    Write-Host "✗ Health check failed: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "API is ready to use!" -ForegroundColor Green
Write-Host ""
Write-Host "To test PDF compression, use:" -ForegroundColor Yellow
Write-Host ""
Write-Host '$headers = @{' -ForegroundColor White
Write-Host '    "X-API-Key" = "' -NoNewline -ForegroundColor White
Write-Host "$API_KEY" -NoNewline -ForegroundColor Cyan
Write-Host '"' -ForegroundColor White
Write-Host '}' -ForegroundColor White
Write-Host ""
Write-Host '$response = Invoke-WebRequest `' -ForegroundColor White
Write-Host '    -Uri "http://localhost:5050/api/v1/pdf/compress" `' -ForegroundColor White
Write-Host '    -Method Post `' -ForegroundColor White
Write-Host '    -Headers $headers `' -ForegroundColor White
Write-Host '    -Form @{' -ForegroundColor White
Write-Host '        file = Get-Item "path\to\your.pdf"' -ForegroundColor White
Write-Host '        max_size_kb = "100"' -ForegroundColor White
Write-Host '    } `' -ForegroundColor White
Write-Host '    -OutFile "compressed.pdf"' -ForegroundColor White
Write-Host ""
Write-Host "Or use the Python test script:" -ForegroundColor Yellow
Write-Host "  python test_api.py path/to/test.pdf" -ForegroundColor White
Write-Host ""
