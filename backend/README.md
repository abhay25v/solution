# ResQ AI Backend (Django + DRF)

## 1) Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and fill in real keys.
4. Run migrations:

```bash
python manage.py migrate
```

5. Start server:

```bash
python manage.py runserver 0.0.0.0:8000
```

## 2) API Endpoints

- `POST /api/upload-report/`
  - Form-data field: `image`
  - Runs Gemini extraction/classification and saves result to Firestore.
- `GET /api/reports/`
  - Returns recent reports from Firestore for dashboard rendering.

## 3) Required Environment Variables

- `DEBUG`
- `SECRET_KEY`
- `ALLOWED_HOSTS`
- `CORS_ALLOWED_ORIGINS`
- `GEMINI_API_KEY`
- `GEMINI_MODEL`
- `FIREBASE_PROJECT_ID`
- `FIREBASE_CLIENT_EMAIL`
- `FIREBASE_PRIVATE_KEY`
