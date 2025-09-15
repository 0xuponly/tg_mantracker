# PowerShell launcher for Telegram Message Forwarder
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Telegram Message Forwarder" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting Windows-compatible launcher..." -ForegroundColor Green
Write-Host ""

# Run the Python launcher
python windows_launcher.py

Write-Host ""
Write-Host "Application closed." -ForegroundColor Yellow
Read-Host "Press Enter to continue"

