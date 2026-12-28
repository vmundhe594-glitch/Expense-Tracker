# Personal Expense Tracker (Django)

Converted from a Python console and CSV project into a Django web application.

Features: add, view, edit, delete, total expenses, highest expense, category search, category-wise report and monthly report.

Windows PowerShell:
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

This Django version stores records in SQLite instead of the original CSV file.
