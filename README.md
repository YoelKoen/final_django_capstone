# Django Capstone Project

## Setup with Virtual Environment
1. Create venv: `python -m venv venv`
2. Activate: `.\venv\Scripts\activate`
3. Install: `pip install -r requirements.txt`
4. Run: `python manage.py runserver`

## Setup with Docker
1. Build: `docker build -t django-capstone .`
2. Run: `docker run -p 8000:8000 django-capstone`