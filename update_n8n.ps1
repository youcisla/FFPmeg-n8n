Write-Host "Step 1/3: Building n8n-custom image from Dockerfile..."
docker build -t n8n-custom .
if ($LASTEXITCODE -ne 0) {
    Write-Error "Build failed! Checking internet connection or Dockerfile errors."
    exit 1
}

Write-Host "Step 2/3: Stopping and removing old container (n8n-local)..."
docker stop n8n-local
docker rm n8n-local

Write-Host "Step 3/3: Starting new container..."
# Using absolute paths for binds based on current directory
$pwd = Get-Location
docker run -d `
  --name n8n-local `
  -p 5678:5678 `
  -v "$pwd\n8n_data:/home/node/.n8n" `
  -v "$pwd\n8n_files:/files" `
  -e NODE_TLS_REJECT_UNAUTHORIZED=0 `
  --restart unless-stopped `
  n8n-custom

Write-Host "Success! n8n updated and started."
Write-Host "Access it at http://localhost:5678"
