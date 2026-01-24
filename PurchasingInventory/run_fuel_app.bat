@echo off
TITLE Fuel Inventory System - Auto Starter

:: 1. Move to the Project Directory
cd /d "D:\Project\MyProject\PurchasingInventory"

:: 2. Activate the Virtual Environment
call "D:\Project\MyProject\Scripts\activate.bat"

:: 3. Open the Dashboard in your default browser
:: This opens the browser immediately before the server locks the terminal
start http://127.0.0.1:8000/login/

:: 4. Start the Django Server
echo Starting Server...
python manage.py runserver

pause