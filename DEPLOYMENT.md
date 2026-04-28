# Deploying this project (Vercel + Render)

This repository contains a Next.js frontend in `frontend/` and a Django backend in `backend/`.
This guide describes the minimal steps to deploy the frontend to Vercel and the backend to Render.

1) Backend — Render (recommended)

- Create a new **Web Service** on Render and connect your GitHub repo.
- Set the **Root Directory** for the service to `backend` (this ensures `requirements.txt` and `manage.py` are used).
- Use these build/start settings:

  - Build Command: `pip install -r requirements.txt`
  - Start Command: `gunicorn resq_ai_backend.wsgi:application --bind 0.0.0.0:$PORT`

- Environment variables to add in Render (configure as secrets):
  - `GEMINI_API_KEY` — your Google Gemini key
  - `GEMINI_MODEL` — optional; default used in repo: `gemini-2.5-flash`
  - `FIREBASE_PROJECT_ID`
  - `FIREBASE_CLIENT_EMAIL`
  - `FIREBASE_PRIVATE_KEY` — IMPORTANT: Render supports multi-line values; paste the key so newlines are preserved, or replace `\n` with actual newlines when adding the secret.
  - `DJANGO_SETTINGS_MODULE` — `resq_ai_backend.settings` (already set in backend/render.yaml example)
  - `SECRET_KEY` — your Django secret (set a strong random value)
  - `ALLOWED_HOSTS` — optional; or leave default and configure later

- (Optional) Add a health check path if you expose one (e.g. `/health`).
- Run database migrations after deployment (Render allows a one-off job or a pre-deploy script):

  ```bash
  # from your local machine pointing at Render's PostgreSQL (if used) or run on Render as a one-off job
  python manage.py migrate --noinput
  ```

Notes:
- Ensure the `backend/.env` values required by the app are set as Render env vars rather than relying on a file in Git.
- The included `backend/render.yaml` documents the build/start commands as an example; Render's dashboard will store secrets securely.

2) Frontend — Vercel

- In Vercel, import this GitHub repository as a new project.
- Set the **Root Directory** to `frontend` so Vercel builds the Next app in that folder.
- Environment variables to set in Vercel Project Settings:
  - `NEXT_PUBLIC_BACKEND_URL` — the public URL of your Render backend (e.g. `https://resq-ai-backend.onrender.com`)
  - `NEXT_PUBLIC_GOOGLE_MAPS_API_KEY` — optional, only if you want maps shown

- Vercel will auto-detect Next.js and set build settings. You can leave the build command blank or use `npm run build` and the output directory is automatically handled.

### Monorepo notes

- A `vercel.json` file has been added at the repository root to make the `frontend` app the Vercel entrypoint. It instructs Vercel to build using `frontend/package.json` and rewrites root requests to the `frontend` directory.
- If you prefer to set the project root in the Vercel dashboard rather than using `vercel.json`, set the project Root to `frontend` during import.
- Recommended Vercel build settings (if not using `vercel.json`):
  - Build Command: `npm --prefix frontend run build`
  - Output Directory: `frontend/.next`

3) Quick local verification before deploy

On your development machine (recommended using the project `.venv`):

```powershell
# from repository root
cd backend
. .venv\Scripts\Activate.ps1   # or activate your virtualenv
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

# in a separate shell
cd frontend
npm install
npm run build
npm run start
```

4) Common deployment gotchas

- `FIREBASE_PRIVATE_KEY` newline handling: when copy/pasting into Render or Vercel, ensure the private key value contains actual newlines. If your key in `.env` uses `\n` escapes, convert them to real newlines when entering the secret.
- `GEMINI_MODEL` must be one supported by your Gemini API key. Default in repo is `gemini-2.5-flash` which is commonly available on free keys; if you see 404 model-not-found errors, update `GEMINI_MODEL` to one listed by `google.generativeai.list_models()` for your key.
- If you serve static files (Django `collectstatic`) you might need an object storage (S3) or Render's static file settings; for small projects you can serve media via Firebase/Firestore or keep them on the frontend.

5) Post-deploy: set `NEXT_PUBLIC_BACKEND_URL` in Vercel to the Render service URL and trigger a new deploy.

6) Manual deployments (free Render tier)

**To redeploy after code changes:**
- **Render:** Push to GitHub → Render auto-detects and deploys (takes 2-5 min)
- **Vercel:** Push to GitHub → Vercel auto-deploys (takes 1-2 min)

Or manually in dashboards:
- Render: Click **Manual Deploy** → **Deploy latest commit**
- Vercel: Click **Redeploy** in dashboard

**Free tier tip:** Services spin down after 15 min idle. First request wakes them (~30 sec delay). Consider periodic health checks if needed.
