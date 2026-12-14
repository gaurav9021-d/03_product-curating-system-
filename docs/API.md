# API Reference

## Base URLs

| Service | Local URL | Environment variable |
| --- | --- | --- |
| Express API | `http://localhost:5000` | `VITE_API_URL` |
| Flask AI service | `http://localhost:5001` | `VITE_AI_URL` |

## Express API

### Health status

```http
GET /
```

**Response:** plain-text API running message.

### Send registration OTP

```http
POST /api/auth/send-otp
Content-Type: application/json

{
  "email": "user@example.com"
}
```

**Success:** `200 OK`

```json
{
  "message": "OTP sent successfully"
}
```

### Register user

```http
POST /api/auth/register
Content-Type: application/json

{
  "name": "User Name",
  "email": "user@example.com",
  "password": "password123",
  "otp": "123456"
}
```

**Success:** `200 OK`

```json
{
  "message": "Registration successful. Please login."
}
```

### Login

```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

**Success:** `200 OK`

```json
{
  "token": "jwt-token",
  "user": {
    "id": "mongo-user-id",
    "name": "User Name",
    "email": "user@example.com"
  }
}
```

### Gemini chat

```http
POST /api/chat
Content-Type: application/json

{
  "messages": [
    {
      "role": "user",
      "content": "Best phone under 30000?"
    }
  ]
}
```

**Success:** `200 OK`

```json
{
  "reply": "Generated shopping response"
}
```

If Gemini is not configured, the endpoint returns `503`.

## Flask AI Service

### Health

```http
GET /health
```

```json
{
  "status": "healthy",
  "service": "ai-service"
}
```

### Scrape or match products

```http
GET /scrape?query=iPhone%2013
```

Returns a JSON product/comparison payload. External data may be live, catalog-derived, or a clearly marked fallback depending on scraper availability.

### Get products

```http
GET /products
GET /products?category=smartphones
```

Returns a JSON array of trending or category-filtered products.

### Sentiment analysis

```http
POST /analyze-sentiment
Content-Type: application/json

{
  "reviews": ["Great product", "Battery could be better"]
}
```

> This endpoint currently returns placeholder sentiment data and is not a production AI analysis implementation.

## Error Conventions

- `400` — missing or invalid input
- `401/403` — authentication or authorization failure, as routes are expanded
- `500` — server-side processing failure
- `503` — optional provider or integration not configured

## Frontend Integration

The Express Axios client is configured in `client/src/services/api.js`. It attaches `localStorage.token` as a bearer token.

Set `VITE_API_URL` to the production Express `/api` base URL and `VITE_AI_URL` to the production Flask base URL.
