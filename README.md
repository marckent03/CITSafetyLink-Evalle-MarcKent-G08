# CIT SafetyLink
Campus Safety and Emergency Communication System

## Core Feature: Incident Reporting
This system features a complete Incident Reporting vertical slice. 
- **Students/Faculty** can file safety reports (CRUD) and track their status.
- **Security/Admin** can view all reports, update their statuses, and manage the database.
- All records are tied to the authenticated user via ForeignKey.

## Setup Instructions
1. Clone the repository: `git clone https://github.com/marckent03/CITSafetyLink-Evalle-MarcKent-G08.git`
2. Create and activate a virtual environment: `python -m venv venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Create a `.env` file with your Supabase credentials (`DEBUG`, `SECRET_KEY`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`).
5. Run migrations: `python manage.py migrate`
6. Run the server: `python manage.py runserver`

## Running Automated Tests
To run the 8 automated tests for the Incident Reporting feature, run:
```bash
python manage.py test --keepdb