Set-Location $PSScriptRoot
Write-Host "Sayt basladi. Brauzerde ac: http://127.0.0.1:8000  (dayandirmaq ucun CTRL+C)"
& ".\.venv\Scripts\python.exe" manage.py runserver
