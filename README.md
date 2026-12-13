# SmartPick Product Curating System

A full-stack product comparison application with a React frontend, Express backend, and Flask AI/scraper service.

## Project Structure

```text
client/                 React and Vite frontend
server/                 Express API, authentication, and email utilities
ai-service/             Flask product and scraper API
  data/                 Kaggle/CSV and catalog data
  docs/                 Dataset setup guides
  tests/                Manual verification scripts
scripts/                Catalog and dataset utility scripts
```

## Quick Start

From the repository root:

```powershell
npm run install:all
npm install
npm run dev
```

Services:

- Frontend: http://localhost:5173
- Express API: http://localhost:5000
- Flask AI service: http://localhost:5001

## Configuration

Copy the example environment files and fill in real credentials:

- `server/.env.example` to `server/.env`
- `client/.env.example` to `client/.env.local`

The application uses an embedded MongoDB by default when `MONGO_URI` is omitted. Firebase, Gmail SMTP, and Sarvam credentials are optional for core catalog functionality.

## Commands

- `npm run dev` starts all services
- `npm run build` builds the frontend
- `npm run lint` checks frontend code
