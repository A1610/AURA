$python = "D:\\Aura\\venv\\Scripts\\python.exe"
if (-not (Test-Path $python)) {
    Write-Error "Global venv python not found at $python"
    exit 1
}

Push-Location -Path (Split-Path -Path $MyInvocation.MyCommand.Definition -Parent)
& $python -m uvicorn app.main:app --reload
Pop-Location
