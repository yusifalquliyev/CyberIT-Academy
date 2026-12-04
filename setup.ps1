Set-Location $PSScriptRoot
$py = ".\.venv\Scripts\python.exe"
if (-not (Test-Path $py)) { python -m venv .venv }
& $py -m pip install -r requirements.txt
& $py manage.py migrate
& $py manage.py seed_all
Write-Host ""
Write-Host "=== ADMIN HESABI YARAT: username, email, parol yaz ==="
& $py manage.py createsuperuser
Write-Host ""
Write-Host "Sayt basladi. Brauzerde ac: http://127.0.0.1:8000"
& $py manage.py runserver
