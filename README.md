# SmartPick Product Curating System

SmartPick is a full-stack product discovery and comparison application. It combines a React shopping interface, an Express authentication/API server, a Flask product/scraper service, curated catalogs, and optional Gemini/Firebase integrations.

## Features

- Browse and search products across multiple categories.
- View product details, prices, reviews, specifications, and marketplace links.
- Maintain cart and wishlist state.
- Register, log in, and verify users with OTP email authentication.
- Chat with a Gemini-powered shopping assistant.
- Fetch live or catalog-based product data through the Flask AI service.
- Use an embedded MongoDB instance for local development.
- Run the complete application with one root development command.

## Technology Stack

| Layer | Technologies |
| --- | --- |
| Frontend | React 19, Vite 7, React Router, Tailwind CSS, Axios, Firebase, Chart.js |
| API server | Node.js, Express 5, Mongoose, MongoDB, JWT, bcrypt, Nodemailer |
| AI/data service | Python, Flask, Flask-CORS, scraping and catalog utilities |
| Package management | npm workspaces-style multi-package scripts and pip |
| Deployment | Vercel configuration for the frontend |

## Repository Structure

```text
product-curating-system/
├── .github/
│   ├── ISSUE_TEMPLATE/          Bug and feature request forms
│   └── PULL_REQUEST_TEMPLATE.md Pull request checklist
├── ai-service/                  Python Flask, catalog, and scraping service
│   ├── data/
│   │   ├── amazon.csv
│   │   ├── croma.csv
│   │   ├── flipkart.csv
│   │   └── catalogs/           Generated and Kaggle catalog JSON files
│   ├── docs/                    Kaggle setup guides
│   ├── tests/                   API, scraper, image, price, and AI tests
│   ├── app.py                   Flask routes and service entry point
│   ├── scraper.py               Product matching and marketplace scraping
│   ├── curated_products.py      Curated product definitions
│   ├── ai_review_generator.py   Review generation logic
│   ├── product_catalog.py       Catalog access helpers
│   ├── product_index.json       Preprocessed product lookup index
│   └── requirements.txt         Python dependencies
├── api/
│   └── chat.js                  Additional chat/API integration
├── client/                      React 19 and Vite frontend
│   ├── public/
│   │   ├── logos/               Marketplace and brand logos
│   │   └── phones/              Product image assets
│   └── src/
│       ├── assets/              Bundled frontend assets
│       ├── components/          Navbar, footer, cards, chatbot, and shared UI
│       ├── context/             Authentication, cart, and theme state
│       ├── data/               Curated, fallback, and mock product data
│       ├── pages/              Home, products, details, cart, and account pages
│       ├── services/           Axios API client
│       ├── App.jsx              Application routes and providers
│       ├── main.jsx             React browser entry point
│       └── firebase.js          Firebase initialization
├── docs/
│   └── API.md                   Express and Flask API reference
├── scripts/                     Catalog and Kaggle data utilities
├── server/                      Express API and authentication server
│   ├── models/                  Mongoose User and OTP models
│   ├── routes/                  Authentication endpoints
│   ├── scripts/                Database utility scripts
│   ├── utils/                   Email delivery utilities
│   └── server.js                Express entry point
├── .env.example                 Environment variable examples
├── .gitignore                   Repository ignored files
├── ARCHITECTURE.md              Detailed technical architecture
├── CODE_OF_CONDUCT.md           Community standards
├── CONTRIBUTING.md              Development and contribution guide
├── SECURITY.md                  Security and vulnerability policy
├── package.json                 Root development/build commands
├── vercel.json                  Vercel frontend deployment settings
└── README.md                    Project overview and setup guide
```

## Architecture Overview

```mermaid
flowchart LR
    Browser[Web Browser]

    subgraph Frontend[React + Vite Frontend]
        Routes[React Router Pages]
        Providers[Auth, Cart, and Theme Providers]
        State[Local Storage and Browser State]
        ApiClient[Axios API Client]
    end

    subgraph Express[Node.js Express API]
        Auth[OTP and JWT Authentication]
        Chat[Gemini Chat Proxy]
        MongoDB[(MongoDB or Embedded MongoDB)]
    end

    subgraph Flask[Python Flask AI/Data Service]
        Catalog[CSV and JSON Catalogs]
        Index[Product Index]
        Scraper[Marketplace and Smart Matching]
    end

    Firebase[Firebase Authentication and Firestore]
    Gemini[Gemini API]
    Marketplaces[Amazon, Flipkart, Croma, and Meesho]

    Browser --> Routes
    Routes --> Providers
    Providers --> State
    Routes --> ApiClient
    Providers --> Firebase
    ApiClient -->|/api/auth/*| Auth
    ApiClient -->|/api/chat| Chat
    Chat --> Gemini
    Auth --> MongoDB
    ApiClient -->|/scrape and /products| Scraper
    Scraper --> Catalog
    Scraper --> Index
    Scraper --> Marketplaces
```

### Request Flow

1. The React frontend renders pages and manages local cart, wishlist, theme, and authentication state.
2. Firebase handles client authentication where configured.
3. The Express server handles registration, OTP verification, password authentication, JWT issuance, and Gemini chat proxy requests.
4. MongoDB stores Express users and OTP records. Embedded MongoDB is used during local development if `MONGO_URI` is absent.
5. The Flask service searches curated catalogs and the product index, or attempts marketplace scraping and fallback matching.
6. Vercel hosts the frontend build. Express and Flask should be deployed as separate services or through a platform-supported proxy.

For service boundaries, database details, sequence diagrams, and deployment considerations, see [ARCHITECTURE.md](ARCHITECTURE.md).

## Prerequisites

- Node.js 18 or newer
- npm
- Python 3.10 or newer
- A virtual environment is recommended for the Python service

## Installation

Clone the repository and install the root, frontend, backend, and Python dependencies:

```powershell
npm run install:all
npm install
```

The `install:all` command installs dependencies in `client`, `server`, and `ai-service`.

## Environment Configuration

Copy the example environment files:

```powershell
Copy-Item server/.env.example server/.env
Copy-Item client/.env.example client/.env.local
```

### Server environment variables

| Variable | Purpose |
| --- | --- |
| `PORT` | Express server port. Defaults to `5000`. |
| `JWT_SECRET` | Secret used to sign authentication JWTs. |
| `MONGO_URI` | Optional MongoDB connection string. |
| `EMAIL_USER` | Gmail account used to send OTP emails. |
| `EMAIL_PASS` | Gmail app password. |
| `GEMINI_API_KEY` | API key for the server-side Gemini chat proxy. |

If `MONGO_URI` is omitted, the server starts an embedded MongoDB instance for local development.

### Client environment variables

| Variable | Purpose |
| --- | --- |
| `VITE_FIREBASE_*` | Optional Firebase authentication/configuration values. |
| `VITE_API_URL` | Express API base URL, including `/api`. |
| `VITE_AI_URL` | Flask AI service base URL. |

The frontend defaults to `http://localhost:5000/api` for the Express API and `http://localhost:5001` for the Flask service.

## Running the Project

Start the frontend, Express server, and Flask service together:

```powershell
npm run dev
```

The services run at:

| Service | URL |
| --- | --- |
| React frontend | http://localhost:5173 |
| Express API | http://localhost:5000 |
| Flask AI service | http://localhost:5001 |

To run individual services:

```powershell
npm --prefix client run dev
npm --prefix server start
python -X utf8 ai-service/app.py
```

## Available Commands

| Command | Description |
| --- | --- |
| `npm run dev` | Start frontend, backend, and AI services concurrently. |
| `npm run build` | Create the production frontend build. |
| `npm run lint` | Run ESLint for the frontend. |
| `npm run install:all` | Install frontend, server, and Python dependencies. |
| `npm --prefix client run preview` | Preview the built frontend locally. |

## Main Application Routes

| Route | Purpose |
| --- | --- |
| `/` | Home page and product discovery. |
| `/products` | Product listing/search page. |
| `/product/:id` | Product details. |
| `/cart` | Shopping cart. |
| `/wishlist` | Saved products. |
| `/login` | User login. |
| `/register` | User registration. |

## API Endpoints

### Express API

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | API health/status message. |
| `POST` | `/api/chat` | Send a Gemini chat request. |
| `*` | `/api/auth/*` | Registration, login, OTP, and authentication operations. |

### Flask AI service

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/health` | Check service health. |
| `GET` | `/scrape?query=...` | Scrape/catalog-search products for a query. |
| `GET` | `/products?category=...` | Get trending or category-filtered products. |
| `POST` | `/analyze-sentiment` | Analyze a submitted review list; currently returns placeholder output. |

## Data and Catalogs

The repository includes CSV and JSON datasets under `ai-service/data/` and catalog-generation/loading utilities under `scripts/`. Existing catalogs can be used even when live marketplace scraping is unavailable.

## Testing

Verification and diagnostic scripts are available in:

- `ai-service/tests/`
- `server/test-email.js`
- `server/check-db.js`

Run an individual Python test or verification script from the repository root, for example:

```powershell
python ai-service/tests/test_price.py
```

## Deployment

`vercel.json` configures the Vite frontend build and SPA routing. Set the production client environment variables in Vercel, including `VITE_API_URL` and `VITE_AI_URL`.

The Express and Flask services must be hosted separately or proxied by your deployment platform; update `VITE_API_URL` and `VITE_AI_URL` accordingly.

## Security Notes

- Never commit `.env`, `.env.local`, API keys, JWT secrets, or Gmail app passwords.
- Use long random values for `JWT_SECRET`.
- Rotate credentials immediately if they are exposed in source control.
- The Flask development server is for local development; use a production WSGI server for deployment.

## Project Documentation

| Document | Purpose |
| --- | --- |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System diagrams, service boundaries, data flow, and deployment considerations. |
| [docs/API.md](docs/API.md) | Express and Flask endpoint reference. |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Local setup, coding guidelines, checks, and pull request process. |
| [SECURITY.md](SECURITY.md) | Vulnerability reporting and secret-handling guidance. |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Community participation standards. |

## GitHub Repository Structure

- `.github/ISSUE_TEMPLATE/` contains bug and feature issue forms.
- `.github/PULL_REQUEST_TEMPLATE.md` provides pull request review criteria.
- `ARCHITECTURE.md` documents the complete technical architecture.
- `CONTRIBUTING.md` describes how to develop and submit changes.
- `SECURITY.md` defines vulnerability-reporting and security practices.
- `CODE_OF_CONDUCT.md` defines repository participation standards.
