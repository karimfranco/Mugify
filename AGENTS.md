# Agent Instructions

## Git Commit Convention

Always follow **Conventional Commits** for every commit message:

```text
<type>(<scope>): <short imperative lowercase description>
```

- **Types:** `feat`, `fix`, `chore`, `docs`, `refactor`, `test`, `style`, `perf`, `build`, `ci`
- **Scope:** optional area/track (e.g., `backend`, `frontend`, `auth`, `spotify`, `critic`, `cache`)
- **Description:** concise, imperative mood, lowercase start, no trailing period

### Examples

- `feat(backend): add FastAPI project with health endpoint`
- `chore(backend): add .env.example scaffold`
- `docs: update README setup instructions`
- `fix(auth): handle missing state parameter in callback`

### Staging Rule

Only stage and commit the specific files requested for the task. Do not bundle unrelated files (such as local config or docs) into the same commit unless explicitly asked.

## Environment Files

- Never commit, read, or modify real `.env` / `.env.*` files (e.g., `.env.local`).
- Only `backend/.env.example` should be updated and tracked in git.
