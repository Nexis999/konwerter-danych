# installResources.ps1
# Skrypt instalacyjny - lista wymaganych komponentów Python
# Uruchom przed pierwszym użyciem projektu

Write-Host "Instalacja wymaganych komponentów Python..." -ForegroundColor Cyan

pip install pyyaml
pip install pyinstaller

Write-Host "Instalacja zakonczona." -ForegroundColor Green
