@echo off
set "PY=D:\\Aura\\venv\\Scripts\\python.exe"
if not exist "%PY%" (
  echo Global venv python not found at %PY%
  exit /b 1
)

pushd %~dp0
"%PY%" -m uvicorn app.main:app --reload
popd
