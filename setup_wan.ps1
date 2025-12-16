# setup_wan.ps1
$ErrorActionPreference = "Stop"
$pythonPath = "C:\Users\Y.chehboub\AppData\Local\Python\pythoncore-3.14-64\python.exe"

Write-Host "Installing dependencies..."
& $pythonPath -m pip install "huggingface_hub[cli]"

Write-Host "Downloading T2V Model (This is huge, please wait)..."
& $pythonPath -m huggingface_hub.cli download Wan-AI/Wan2.1-T2V-14B --local-dir .\Wan2.1\Wan2.1-T2V-14B

Write-Host "Downloading I2V Model (This is huge, please wait)..."
& $pythonPath -m huggingface_hub.cli download Wan-AI/Wan2.1-I2V-14B-720P --local-dir .\Wan2.1\Wan2.1-I2V-14B-720P

Write-Host "Building and Starting Docker Containers..."
docker-compose up -d --build

Write-Host "Setup Complete! Services should be running."
