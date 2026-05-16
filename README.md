# Mugify 👒🏴‍☠️🎵

Mugify is a modern web application that bridges your music taste with artificial intelligence. By leveraging the **Spotify API**, the app retrieves your top-listened artists and songs, then hands that data over to a **Large Language Model (LLM)** to provide personalized, witty, or rule-based reactions to your musical identity.

This project is built as a practical exploration of **FastAPI** development and the integration of cutting-edge LLM APIs like **Gemini** or **Claude**.

---

## ✨ Features

- **Spotify Integration**: Seamlessly connect your Spotify account to fetch your most-played tracks and artists.
- **AI Commentary**: An LLM analyzes your music taste and reacts according to a specific set of rules (be it roasting your taste, praising it, or finding hidden patterns).
- **Interactive Dashboard**: A sleek interface to visualize your stats and interact with the AI.

---

## 🛠️ Tech Stack

### Backend
- **[FastAPI](https://fastapi.tiangolo.com/)**: High-performance Python framework for building APIs.
- **LLM APIs**: Integration with Google Gemini or Anthropic Claude.
- **Spotify Web API**: For retrieving user listening data.

### Frontend
- **[React](https://reactjs.org/)**: For a dynamic and responsive user interface.
- **[React Router](https://reactrouter.com/)**: Handling navigation and routing.
- **[Tailwind CSS](https://tailwindcss.com/)**: Utility-first CSS framework for rapid UI development.
- **[shadcn/ui](https://ui.shadcn.com/)**: Beautifully designed, accessible components.
- **[TanStack Query](https://tanstack.com/query/latest)**: Efficient data fetching and state synchronization.
- **[Zustand](https://docs.pmnd.rs/zustand/getting-started/introduction)**: Lightweight state management.
- **[Lucide React](https://lucide.dev/)**: For clean and consistent iconography.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9+
- Node.js & npm/pnpm/yarn
- Spotify Developer Account (for API keys)
- LLM API Key (Gemini or Claude)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/karimfranco/Mugify.git
   cd Mugify
   ```

2. **Backend Setup:**
   ```bash
   cd backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Frontend Setup:**
   ```bash
   cd frontend
   npm install
   ```

4. **Environment Variables:**
   Create a `.env` file in the root/backend directory with:
   - `SPOTIFY_CLIENT_ID`
   - `SPOTIFY_CLIENT_SECRET`
   - `LLM_API_KEY`

---

## 🎯 Learning Objectives
- Master FastAPI for building robust backends.
- Learn OAuth2 flow with the Spotify API.
- Prompt engineering for LLM-based applications.
- Build a polished, enterprise-grade frontend using modern React tools.

---

Made with ❤️ for music and code.
