# Contributing

Thank you for contributing to SmartPick.

## Getting Started

### 1. Install prerequisites

- Node.js 18+
- npm
- Python 3.10+
- Git

### 2. Install dependencies

```powershell
npm run install:all
npm install
```

### 3. Configure environment files

```powershell
Copy-Item server/.env.example server/.env
Copy-Item client/.env.example client/.env.local
```

### 4. Start local development

```powershell
npm run dev
```

## Development Areas

| Area | Working directory |
| --- | --- |
| React UI | `client/src/` |
| Express API | `server/` |
| Flask/data service | `ai-service/` |
| Data generation | `scripts/` |
| Documentation | `README.md`, `ARCHITECTURE.md`, `docs/` |

## Code Guidelines

- Keep React components focused and reusable.
- Put shared state in an existing context provider.
- Use `services/api.js` for Express API calls.
- Keep Flask endpoints small; put reusable logic in Python modules.
- Validate input at API boundaries.
- Do not commit secrets or environment files.
- Mark mock/fallback data clearly where external scraping fails.
- Use descriptive names and preserve the existing project style.

## Before Submitting

Run checks from the repository root:

```powershell
npm run lint
npm run build
```

For backend changes, run the relevant available verification scripts:

```powershell
python ai-service/tests/test_price.py
node server/check-db.js
```

For a pull request:

1. Create a focused branch.
2. Describe the problem and solution.
3. Add screenshots for UI changes.
4. Document API or environment changes.
5. Ensure no secrets or generated environment files are included.
6. Confirm all relevant checks pass.

## Reporting Bugs

Use the GitHub bug issue template and include:

- Exact reproduction steps
- Expected and actual behavior
- Frontend, API, and AI service logs
- Operating system and browser
- Relevant environment configuration names, never secret values

## Security

Do not report vulnerabilities in public issues. Follow `SECURITY.md`.
