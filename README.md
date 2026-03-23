# Final Django Capstone

## How to Run (Local venv)
1. **Create Environment:** `python -m venv venv`
2. **Activate:** `.\venv\Scripts\activate`
3. **Install Dependencies:** `pip install -r requirements.txt`
4. **Run Server:** `python manage.py runserver`

## How to Run (Docker)
1. **Build Image:** `docker build -t capstone-app .`
2. **Run Container:** `docker run -p 8000:8000 capstone-app`

## Documentation
The Sphinx documentation can be found in the `docs/build/html` directory.