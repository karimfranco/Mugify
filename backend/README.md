# Backend Architecture

This FastAPI backend uses a **Domain-Driven / Modular** monolith architecture, chosen specifically to handle the complexities of integrating with the Spotify Web API.

## Directory Structure

```text
backend/
├── app/
│   ├── core/                  
│   │   ├── config.py          # Centralizes env vars (Spotify Client ID/Secret)
│   │   └── database.py        # SQLAlchemy setup (for saving user Spotify tokens)
│   ├── api/                   
│   │   ├── dependencies.py    # Global dependencies (e.g., getting a validated Spotify HTTP client)
│   │   └── router.py          # The main router that aggregates all module routers
│   ├── modules/               
│   │   ├── auth/              # Handles the Spotify OAuth2 flow (login, callback, refresh tokens)
│   │   │   ├── router.py      
│   │   │   ├── schemas.py     
│   │   │   └── service.py     
│   │   └── spotify/           # Wraps Spotify Web API interactions (playlists, tracks, profile)
│   │       ├── router.py      
│   │       ├── schemas.py     
│   │       └── service.py     
│   └── main.py                # FastAPI app entrypoint
└── tests/                     
    ├── conftest.py            # Pytest fixtures (mocking Spotify API calls)
    └── modules/               
```

## Architectural Justifications

### 1. The `auth` Module
Integrating with Spotify requires handling their specific OAuth 2.0 Authorization Code flow. This module exclusively handles the `/login` redirect, the `/callback` from Spotify to exchange the authorization code for access/refresh tokens, and token serialization. By isolating this, the rest of the app doesn't need to worry about the mechanics of OAuth.

### 2. The `spotify` Module
This isolates all direct communication with the Spotify Web API. Instead of littering `httpx` or external API calls across various parts of the application, `spotify/service.py` acts as an internal SDK wrapper. It centrally manages external interactions, pagination, rate limits, and caching.

### 3. Omission of Local `models.py` (Currently)
There are no `models.py` files in the domain modules yet. If the application primarily visualizes Spotify data on the fly (acting as a dashboard proxy), a local database might be unnecessary overhead. If we later decide to save user profiles, cache playlists, or store token states persistently, we can easily add `models.py` inside the respective modules.

### 4. Omission of a Dedicated `users` Module
In many Spotify applications, the concept of a "User" is entirely dictated by the Spotify Access Token. A local registration/login system with passwords is often redundant. The `auth` module handling Spotify tokens is usually sufficient unless custom, local user data needs to be aggregated alongside Spotify data.

### 5. Role of `api/dependencies.py`
When an endpoint requires access to user-specific Spotify data (e.g., "get my playlists"), it must ensure the user has a valid, unexpired Spotify token. We use FastAPI dependency injection here (such as a `get_spotify_client` dependency). This dependency intercepts the request, validates the token, refreshes it if necessary, and automatically passes a ready-to-use authenticated HTTP client down to the endpoint, keeping the routers incredibly clean.
