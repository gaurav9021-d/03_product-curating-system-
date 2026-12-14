# Security Policy

## Supported Code

Security fixes should target the current repository state and active development branch.

## Reporting a Vulnerability

Please report suspected vulnerabilities privately to the repository maintainers. Do not publish secrets, exploit details, or proof-of-concept code in a public issue until a fix is available.

Include:

- A description of the issue and affected component
- Steps to reproduce or a minimal example
- Potential impact
- Suggested remediation, if available
- Relevant logs with secrets removed

## Protected Information

Never commit:

- `.env` or `.env.local` files
- JWT secrets
- MongoDB credentials
- Gemini API keys
- Gmail application passwords
- Firebase private credentials
- Access tokens or session secrets

Use repository example files only for variable names and non-secret placeholders.

## Data Handling

- Passwords must remain bcrypt hashes.
- OTPs must expire and be removed after verification.
- User-facing cart and wishlist data is currently browser-local.
- External marketplace scrapers should avoid collecting unnecessary personal data.

## Production Requirements

Before production deployment:

- Set a strong `JWT_SECRET`.
- Use a managed MongoDB database.
- Restrict CORS origins.
- Configure HTTPS.
- Rate-limit authentication and chat endpoints.
- Store provider credentials in a secret manager or deployment environment.
- Review third-party scraping terms and robots.txt requirements.
- Replace placeholder AI endpoints before relying on their output.
