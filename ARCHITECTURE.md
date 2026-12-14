# System Architecture

## Overview

SmartPick is a three-service product discovery and comparison system:

```mermaid
flowchart LR
    U[User Browser]

    subgraph C[Client - React/Vite]
        P[Pages and Components]
        AC[Auth Context]
        CC[Cart and Wishlist Context]
        API[API Service]
    end

    subgraph E[Express API - Node.js]
        AR[/api/auth/*]
        CH[/api/chat]
        JWT[JWT Authentication]
        DB[(MongoDB / Embedded MongoDB)]
    end

    subgraph F[Flask AI Service - Python]
        HE[/health]
        PR[/products]
        SC[/scrape]
        SE[/analyze-sentiment]
        IDX[Product Index]
        CAT[CSV/JSON Catalogs]
        SCR[Marketplace Scraper]
    end

    FB[Firebase Auth / Firestore]
    GM[Gemini API]
    MP[Marketplace Websites]

    U --> P
    P --> AC
    P --> CC
    P --> API
    AC --> FB
    API -->|HTTP| AR
    API -->|HTTP| CH
    AR --> JWT
    AR --> DB
    CH --> GM
    P -->|VITE_AI_URL| PR
    P -->|VITE_AI_URL| SC
    PR --> IDX
    PR --> CAT
    SC --> SCR
    SCR --> MP
```

## Repository Structure

```text
.
├── client/                 React 19 + Vite frontend
│   ├── public/             Static images and logos
│   └── src/
│       ├── components/     Reusable UI components
│       ├── context/        Authentication, cart, theme state
│       ├── data/           Local/fallback catalog data
│       ├── pages/          Route-level views
│       ├── services/       HTTP API client
│       ├── App.jsx         Route composition and providers
│       └── main.jsx        React entry point
├── server/                 Express REST API
│   ├── models/             Mongoose User and OTP models
│   ├── routes/             Authentication routes
│   ├── scripts/            Database and utility scripts
│   └── utils/              Email helper
├── ai-service/             Flask product and scraping API
│   ├── data/               CSV/JSON catalogs
│   ├── docs/               Dataset setup guides
│   ├── tests/              Verification scripts
│   ├── app.py              Flask route definitions
│   ├── scraper.py          Matching and marketplace scraping
│   └── product_index.json  Preprocessed product lookup index
├── api/                    Additional API integration code
├── scripts/                Catalog generation/loading utilities
├── docs/                   Technical project documentation
└── .github/                GitHub templates and automation metadata
```

## Frontend Architecture

The frontend is a single-page application built with React and React Router.

- `App.jsx` defines page routes and global providers.
- `ThemeContext` manages visual theme state.
- `AuthContext` uses Firebase Authentication and optionally stores profiles in Firestore.
- `CartContext` persists cart and wishlist state in browser `localStorage`.
- `pages/` contains route-level screens for home, products, details, cart, wishlist, login, and registration.
- `components/` contains shared UI elements such as navigation, cards, footer, and chatbot.
- `services/api.js` creates the Axios client and attaches JWT tokens when available.

## Express API Architecture

`server/server.js` creates the HTTP application and owns process-level configuration.

- CORS and JSON middleware are enabled globally.
- `/api/auth/*` is handled by `server/routes/auth.js`.
- `/api/chat` proxies chat requests to Gemini using `GEMINI_API_KEY`.
- MongoDB is used through Mongoose.
- If `MONGO_URI` is absent, `mongodb-memory-server` starts an embedded database.
- Passwords are hashed with bcrypt.
- Login sessions use short-lived JWTs signed by `JWT_SECRET`.

## Authentication Data Models

### User

Stores user name, email, password hash, verification status, wishlist identifiers, search history, and timestamps.

### OTP

Stores a single active OTP per email. Records expire automatically after 10 minutes.

## Flask AI/Data Architecture

`ai-service/app.py` provides small HTTP endpoints around the Python data layer.

- `/health` reports service availability.
- `/products` loads trending products and optional category filtering.
- `/scrape` searches the catalog/index or performs marketplace data retrieval.
- `/analyze-sentiment` is currently a placeholder and must not be treated as real sentiment analysis.

`ai-service/scraper.py` may:

1. Search the preprocessed `product_index.json` for normalized product matches.
2. Retrieve live Amazon data with Playwright.
3. Generate best-effort dynamic prices/images through DuckDuckGo.
4. Produce smart fallback data when external sources fail.

## Request Flows

### Product Search

```mermaid
sequenceDiagram
    participant User
    participant React
    participant Flask
    participant Catalog
    participant Marketplace

    User->>React: Search for a product
    React->>Flask: GET /scrape?query=...
    Flask->>Catalog: Normalize query and find index match
    alt Marketplace scrape succeeds
        Flask->>Marketplace: Playwright search
        Marketplace-->>Flask: Product details
    else Scrape unavailable
        Flask->>Catalog: Generate smart fallback
    end
    Catalog-->>Flask: Product candidates
    Flask-->>React: JSON comparison data
    React-->>User: Render comparison cards
```

### OTP Registration

```mermaid
sequenceDiagram
    participant User
    participant React
    participant Express
    participant MongoDB
    participant SMTP

    User->>React: Submit registration details
    React->>Express: POST /api/auth/send-otp
    Express->>MongoDB: Store/update OTP
    Express->>SMTP: Send verification email
    SMTP-->>User: Email containing OTP
    React->>Express: POST /api/auth/register
    Express->>MongoDB: Validate OTP and create User
    MongoDB-->>Express: Success
    Express-->>React: Registration result
```

### Chat Request

```mermaid
sequenceDiagram
    participant User
    participant React
    participant Express
    participant Gemini

    User->>React: Submit chat message
    React->>Express: POST /api/chat
    Express->>Gemini: Send conversation and system instruction
    Gemini-->>Express: Generated response
    Express-->>React: reply JSON
    React-->>User: Display assistant message
```

## Configuration Boundaries

| Concern | Location |
| --- | --- |
| Frontend variables | `client/.env.local` |
| Express variables | `server/.env` |
| Python runtime variables | Shell environment or service platform |
| Firebase setup | `client/src/firebase.js` |
| API routes | `server/server.js`, `server/routes/` |
| Flask routes | `ai-service/app.py` |
| Frontend routes | `client/src/App.jsx` |
| Deployment output | `vercel.json` |

## Scaling and Deployment Considerations

- Deploy the React build separately to a static host or Vercel.
- Deploy Express and Flask as separate persistent services.
- Configure CORS for each production frontend origin.
- Replace embedded MongoDB with a managed MongoDB deployment.
- Keep API and AI service URLs in environment variables.
- Add provider-level rate limits and request caching for scraper endpoints.
- Replace placeholder sentiment analysis before claiming AI review analysis.
- Avoid using Playwright scraping in serverless environments that lack browser binaries.

## Security Boundaries

- Never expose server secrets in `VITE_*` variables.
- Store passwords only as bcrypt hashes.
- Use a strong, production-specific `JWT_SECRET`.
- Store Gmail app passwords and Gemini keys outside source control.
- Validate request bodies and origin policies before public deployment.
- Add authorization middleware to protected routes as the API expands.

## Related Documentation

- [README](README.md)
- [API Reference](docs/API.md)
- [Development and Contribution Guide](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
