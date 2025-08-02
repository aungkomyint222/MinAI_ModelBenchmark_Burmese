# Quick Start Script for PowerShell
Write-Host "Starting Burmese Language Model Benchmarking Tool..." -ForegroundColor Green
Write-Host ""
Write-Host "Make sure you have:" -ForegroundColor Yellow
Write-Host "1. Copied .env.example to .env" -ForegroundColor Yellow
Write-Host "2. Added your API keys to .env file" -ForegroundColor Yellow
Write-Host ""
Read-Host "Press Enter to continue"
Write-Host ""
Write-Host "Starting Streamlit application..." -ForegroundColor Green
& "C:/Users/OS/Documents/GitHub/MinAI_ModelBenchmark_Burmese/.venv/Scripts/streamlit.exe" run app.py
