# ResQ AI Frontend (Next.js + Tailwind)

## 1) Setup

1. Install dependencies:

```bash
npm install
```

2. Copy `.env.local.example` to `.env.local` and set values.

3. Start dev server:

```bash
npm run dev
```

## 2) Required Environment Variables

- `NEXT_PUBLIC_BACKEND_URL` (ex: `http://localhost:8000`)
- `NEXT_PUBLIC_GOOGLE_MAPS_API_KEY`

## 3) Pages

- `/` Upload page for survey/supply-list image analysis
- `/dashboard` Report list + urgency map visualization
