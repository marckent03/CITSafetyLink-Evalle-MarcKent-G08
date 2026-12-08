# CIT SafetyLink
Campus Safety and Emergency Communication System

## Live Deployment
- **URL:** https://citsafetylink.onrender.com

## Test Accounts
*(Use these to test the deployed system)*
- **Security/Admin:** 
  - Username: `safetyadmin`
  - Password: `S4fetyp4ssword`
- **Student/Faculty:** 
  - Username: `jhushllorando`
  - Password: `jhushpassword`

## Deployment Steps Followed
1. Configured `settings.py` for production (WhiteNoise, Gunicorn, environment variables).
2. Created a `build.sh` script to install requirements, collect static files, and run migrations.
3. Deployed the `main` branch to Render.com as a Web Service.
4. Connected to a Supabase PostgreSQL database using the Session Pooler URI.
5. Set environment variables (`DEBUG`, `SECRET_KEY`, `DATABASE_URL`) on Render.

## Core Features
- **Incident Reporting:** Students can file reports, track their statuses, and view community reports marked as "Public" by Security. Security can manage all reports and toggle their visibility.