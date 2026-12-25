# MediConnect AI — Django starter

A customisable hospital patient-flow assistant prototype built with Python and Django.

## Features
- Bilingual English / Arabic chat demo
- Browser voice input (Web Speech API; Chrome support varies by platform/language)
- Appointment booking and listing
- Medical-question handover to a staff queue
- Hospital branding customisation (name, tagline, colours, logo, hero image)
- Dashboard with a transparent demo attendance indicator
- Django Admin for managing records

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/

## MySQL (optional)
Install a compatible MySQL client, then set:
```bash
export DB_ENGINE=mysql
export MYSQL_DATABASE=mediconnect_ai
export MYSQL_USER=root
export MYSQL_PASSWORD=your_password
export MYSQL_HOST=127.0.0.1
export MYSQL_PORT=3306
python manage.py migrate
```
SQLite is the default so the project runs immediately without database setup.

## Customise
Visit **Customize** to change the hospital name, tagline, theme colours, logo and hero image. Upload your own image files.

## Important prototype limitations
- Chat responses are simple rule-based demo logic, not a connected LLM.
- Voice recognition uses the browser's speech recognition API and is not available in every browser.
- The no-show indicator is illustrative, not a trained or validated predictive model. Real prediction requires historical attendance data, evaluation, fairness checks and clinical/operational approval.
- Medical questions are escalated; the assistant must not diagnose or prescribe.
- Add authentication, role-based permissions, audit logs, consent, encryption, secure hosting and UAE privacy/legal review before using real patient data.
