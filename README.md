# Personal Expense Tracker

## Project Overview
Personal Expense Tracker is a server-based web application developed using Python and Django. It helps users manage their daily expenses, track spending and view expense reports.

## Technologies Used
- Python
- Django
- HTML
- CSS
- SQLite
- Git and GitHub

## Features
- Add new expenses
- View expense history
- Update existing expenses
- Delete expenses
- Calculate total expenses
- Find highest expenses
- Search expenses by category
- Monthly expense reports
- Category-wise expense reports

## Project Structure
```text
personal_expense_tracker_django/
│
├── expense_tracker/
├── expenses/
├── templates/
├── static/
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository
```bash
git clone https://github.com/vmundhe594-glitch/Expense-Tracker.git
```

### 2. Navigate to the project folder
```bash
cd personal_expense_tracker_django
```

### 3. Create a virtual environment
```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:
```bash
venv\Scripts\activate
```

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

### 6. Apply database migrations
```bash
python manage.py migrate
```

### 7. Run the development server
```bash
python manage.py runserver
```

Open your browser and visit:
http://127.0.0.1:8000/

## Database
SQLite is used to store expense records.

## Learning Outcomes
- Understanding Django architecture
- Working with Django models, views and templates
- Performing CRUD operations
- Connecting a web application with a database
- Understanding server-side web development

## Author
Vaishnavi Mundhe

GitHub: https://github.com/vmundhe594-glitch
