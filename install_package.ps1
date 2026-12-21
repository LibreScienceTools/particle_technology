# PowerShell script to install pythonscripts package
# This script sets up the pythonscripts directory as an editable Python package
# Add the path to this directory to .vscode/settings.json if intellisense does not work: Add "python.analysis.extraPaths": ["E:\\Matthias\\Dokumente\\GitHub\\pythonscripts"]


Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Installing pythonscripts Package" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Get the directory where this script is located
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Write-Host "Package directory: $ScriptDir" -ForegroundColor Yellow
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Green
try {
    $PythonVersion = python --version 2>&1
    Write-Host "Found: $PythonVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python first: https://www.python.org/downloads/" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Check if pip is installed
Write-Host "Checking pip installation..." -ForegroundColor Green
try {
    $PipVersion = pip --version 2>&1
    Write-Host "Found: $PipVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: pip is not installed" -ForegroundColor Red
    Write-Host "Please install pip first" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Check if __init__.py exists, create if not
# $InitFile = Join-Path $ScriptDir "__init__.py"
# if (-Not (Test-Path $InitFile)) {
#     Write-Host "Creating __init__.py..." -ForegroundColor Yellow
#     @"
# # This file makes pythonscripts a proper Python package
# # Individual modules can be imported directly, e.g.:
# # from pythonscripts import openfoam_util
# "@ | Out-File -FilePath $InitFile -Encoding UTF8
#     Write-Host "Created __init__.py" -ForegroundColor Green
# } else {
#     Write-Host "__init__.py already exists" -ForegroundColor Green
# }
# Write-Host ""

# Check if setup.py exists
$SetupFile = Join-Path $ScriptDir "setup.py"
if (-Not (Test-Path $SetupFile)) {
    Write-Host "ERROR: setup.py not found in $ScriptDir" -ForegroundColor Red
    Write-Host "Please ensure setup.py exists before running this script" -ForegroundColor Red
    exit 1
} else {
    Write-Host "Found setup.py" -ForegroundColor Green
}
Write-Host ""

# Uninstall existing installation (if any)
Write-Host "Checking for existing installation..." -ForegroundColor Green
$Installed = pip list 2>&1 | Select-String "pythonscripts"
if ($Installed) {
    Write-Host "Found existing installation. Uninstalling..." -ForegroundColor Yellow
    pip uninstall particle_technology -y
    Write-Host "Uninstalled previous version" -ForegroundColor Green
} else {
    Write-Host "No existing installation found" -ForegroundColor Green
}
Write-Host ""

# Install the package in editable mode
Write-Host "Installing pythonscripts package in editable mode..." -ForegroundColor Green
Write-Host "Running: pip install -e `"$ScriptDir`"" -ForegroundColor Yellow
Write-Host ""

pip install -e "$ScriptDir" --config-setting editable_mode=strict

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "============================================" -ForegroundColor Cyan
    Write-Host "Installation completed successfully!" -ForegroundColor Green
    Write-Host "============================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "You can now import modules from anywhere:" -ForegroundColor Yellow
    Write-Host "    Installed aerosol_mechanics module" - ForegroundColor White
    Write-Host "Note: The package is installed in editable mode," -ForegroundColor Cyan
    Write-Host "so any changes to the source files will be" -ForegroundColor Cyan
    Write-Host "immediately available without reinstalling." -ForegroundColor Cyan
    Write-Host ""

    # Test the installation
    Write-Host "Testing installation..." -ForegroundColor Green
    $TestResult = python -c "import particle_technology; print('Success: particle_technology imported correctly')" 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host $TestResult -ForegroundColor Green
        Write-Host ""
        Write-Host "Installation verified!" -ForegroundColor Green
    } else {
        Write-Host "Warning: Import test failed" -ForegroundColor Yellow
        Write-Host $TestResult -ForegroundColor Yellow
        Write-Host ""
        Write-Host "You may need to restart your terminal or IDE" -ForegroundColor Yellow
    }
} else {
    Write-Host ""
    Write-Host "============================================" -ForegroundColor Red
    Write-Host "Installation failed!" -ForegroundColor Red
    Write-Host "============================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please check the error messages above" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
