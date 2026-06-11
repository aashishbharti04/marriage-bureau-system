# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 2.x     | ✅        |
| 1.x (legacy CLI) | ❌ |

## Reporting a Vulnerability

We take the security of Marriage Bureau System seriously. If you discover a vulnerability,
**please do not open a public issue**.

Instead, report it privately:

- 📧 Email **aashish@marketdoctorsonline.com** with the subject `SECURITY: <short summary>`, or
- Use GitHub's [private vulnerability reporting](https://github.com/aashishbharti04/marriage-bureau-system/security/advisories/new).

Please include:

- A description of the vulnerability and its impact
- Steps to reproduce (proof-of-concept if possible)
- Affected version/commit and environment

### What to expect

- **Acknowledgement** within 72 hours.
- An assessment and, where valid, a fix timeline.
- Credit in the release notes once resolved (unless you prefer to remain anonymous).

Please act in good faith — give us reasonable time to fix the issue before any public disclosure,
and avoid privacy violations, data destruction, or service degradation while testing.

## Security measures in this project

- Passwords hashed with Werkzeug (never stored in plaintext).
- All database access via the SQLAlchemy ORM (parameterised — no SQL injection).
- CSRF protection on all state-changing browser requests (Flask-WTF).
- Server-side input validation (WTForms) on every form and API endpoint.
- Hardened, signed, `HttpOnly` session cookies; `Secure` + `SameSite` in production.
- Security headers: Content-Security-Policy, X-Frame-Options, X-Content-Type-Options,
  Referrer-Policy.
- Rate limiting on authentication endpoints (Flask-Limiter).
- Secrets supplied via environment variables — never committed to source control.
