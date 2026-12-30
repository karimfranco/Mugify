# Mugify

> Sign in with Spotify, let an AI judge your music taste.

**Mugify** is a personal learning project built to practice **Orca worktree** workflows, learn **FastAPI**, integrate the **Spotify Web API**, and use LLM APIs (**Google Gemini** or **Anthropic Claude**) to generate humorous, personalized critiques ("roasts") of a user's listening habits.

---

## Goals

- Practice parallel development using **Orca worktrees** (isolated branches/workspaces per feature).
- Learn **FastAPI** (routing, OAuth flow, async HTTP calls, Pydantic models, CORS, environment config).
- Integrate the **Spotify Web API** to read a signed-in user's listening profile.
- Reforced with **AI prompting & structured outputs** using Gemini or Anthropic.
- *(Optional)* Implement a **simple caching layer** to avoid redundant Spotify and LLM API calls.

---

## Tech Stack

| Layer | Technology | Notes |
| --- | --- | --- |
| **Frontend** | React | UI for Spotify sign-in, viewing listening stats, and reading the AI critique |
| **Backend** | FastAPI (Python) | Handles Spotify OAuth, data fetching, AI prompt orchestration, and caching |
| **Music Data** | Spotify Web API | Top artists, top tracks, recently played, and/or audio features/genres |
| **AI Provider** | Gemini *or* Anthropic | Generates the music taste critique *(TBD: pick one or support both)* |
| **Caching** *(Optional)* | In-memory TTL cache / Redis / SQLite | Caches Spotify snapshots and generated critiques per user & time range |

---

## Planned Flow

```mermaid
flowchart LR
    U[User] --> R[React Frontend]
    R -->|1. Sign in with Spotify| B[FastAPI Backend]
    B -->|2. OAuth & Fetch Listening Data| S[Spotify Web API]
    B <-->|3. Check / Store Snapshot & Roast| C[(Simple Cache)]
    B -->|4. Send Listening Summary| AI[Gemini / Anthropic API]
    AI -->|5. Critique Response| B
    B -->|6. Return Roast + Stats| R
```

---

## Planned Project Structure

```text
Mugify/
├── frontend/          # React application
├── backend/           # FastAPI service
│   ├── app/
│   │   ├── main.py
│   │   ├── routes/    # Auth, Spotify, critique endpoints
│   │   ├── services/  # Spotify client, AI provider, cache
│   │   └── schemas/   # Pydantic models
│   └── ...
├── .env.example       # Sample environment variables (TBD)
└── README.md
```

---

## Features (Draft)

- **Spotify OAuth Login:** Sign in with your Spotify account (with safe session/token handling).
- **Listening Snapshot:** Pull top artists, top tracks, and genres across time ranges (`short_term`, `medium_term`, `long_term`).
- **AI Taste Critique:** Generate a witty roast/analysis based on the user's actual listening data.
- **Roast Style / Intensity** *(Idea):* Mild, honest, or ruthless critique modes.
- **Simple Cache** *(Optional):* Cache fetched Spotify data and recent roasts for a short TTL (e.g., 15–60 minutes) to save API quota and speed up reloads.

---

## Practicing with Orca Worktrees

This repo is intentionally split into clean tracks that can be developed in separate Orca worktrees:

- `feat/backend-auth` — FastAPI setup & Spotify OAuth flow
- `feat/spotify-data` — Fetching and summarizing user top tracks/artists
- `feat/ai-critic` — Gemini/Anthropic prompt design & response formatting
- `feat/frontend-ui` — React app, login flow, and critique display
- `feat/cache` — Simple TTL caching layer *(optional)*

---

## Environment Variables (Draft)

```env
# Spotify Developer App
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
SPOTIFY_REDIRECT_URI=http://localhost:8000/auth/callback

# AI Provider (configure whichever you choose)
GEMINI_API_KEY=your_gemini_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key

# App Config
FRONTEND_URL=http://localhost:5173
CACHE_TTL_SECONDS=1800
```

---

## Getting Started (TBD)

Setup commands will be added once the `backend/` and `frontend/` directories are scaffolded.

### Prerequisites
- Python 3.11+
- Node.js 18+
- A [Spotify Developer](https://developer.spotify.com/dashboard) app
- An API key for Google Gemini or Anthropic

---

## Roadmap

- [ ] Set up Spotify Developer app & redirect URI
- [ ] Scaffold FastAPI backend
- [ ] Implement Spotify OAuth login & callback
- [ ] Fetch and normalize top artists, tracks, and genres
- [ ] Integrate Gemini or Anthropic for music taste critiques
- [ ] Scaffold React frontend & connect to FastAPI
- [ ] Add simple caching layer (optional)
- [ ] Polish UI & add shareable critique cards (optional)

---

## License

TBD
