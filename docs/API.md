# JSON API Reference

Base path: **`/api/v1`**

All endpoints except `/health` require an authenticated session (the same session cookie the
dashboard uses — sign in via the web UI or `POST /login`). The API uses session auth and is
**CSRF-exempt** (it's intended for same-origin scripts and tools that send the session cookie).

Responses are JSON. Errors use appropriate HTTP status codes.

---

## Authentication

```bash
# Obtain a session cookie by logging in, saving cookies to a jar:
curl -c cookies.txt -X POST http://127.0.0.1:5000/login \
  -d "username=demo&password=demo123"

# Reuse the cookie jar on API calls:
curl -b cookies.txt http://127.0.0.1:5000/api/v1/stats
```

---

## Endpoints

### `GET /api/v1/health`
Public liveness probe.

**200 OK**
```json
{ "status": "ok" }
```

---

### `GET /api/v1/stats`
Dashboard counters. _Auth required._

**200 OK**
```json
{ "total": 8, "grooms": 4, "brides": 4 }
```

---

### `GET /api/v1/candidates`
List/search candidates. _Auth required._

**Query parameters** (all optional):

| Param | Type | Description |
|-------|------|-------------|
| `q` | string | Free-text search across name, profession, caste, appearance, address |
| `gender` | `male` \| `female` | Filter by role (groom/bride) |
| `profession` | string | Filter by profession (partial match) |
| `appearance` | string | Filter by appearance (partial match) |

**200 OK**
```json
{
  "count": 1,
  "candidates": [
    {
      "id": 5,
      "name": "Priya Nair",
      "gender": "female",
      "role": "Bride",
      "address": "Kochi, Kerala",
      "caste": "Nair",
      "appearance": "Fair, Slim",
      "age": 26,
      "profession": "Teacher",
      "phone": "+91 94470 22113",
      "created_at": "2026-06-11T10:15:00+00:00"
    }
  ]
}
```

---

### `POST /api/v1/candidates`
Create a candidate. _Auth required._

**Request body** (`application/json`):
```json
{
  "name": "Arjun Mehta",
  "gender": "male",
  "address": "Pune, Maharashtra",
  "caste": "Maratha",
  "appearance": "Tall, Fair",
  "age": 29,
  "profession": "Software Engineer",
  "phone": "+91 98200 11223"
}
```

**201 Created** → the created candidate object.

**422 Unprocessable Entity** → validation errors:
```json
{ "errors": { "phone": ["Enter a valid phone number."] } }
```

---

### `GET /api/v1/candidates/{id}`
Fetch a single candidate. _Auth required._

- **200 OK** → candidate object
- **404 Not Found** → `{ "error": "Candidate not found" }`

---

### `DELETE /api/v1/candidates/{id}`
Delete a candidate. _Auth required._

- **200 OK** → `{ "deleted": 5 }`
- **404 Not Found** → `{ "error": "Candidate not found" }`

---

## Status codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 201 | Created |
| 302 | Redirect to login (unauthenticated) |
| 404 | Resource not found |
| 422 | Validation failed |
| 429 | Rate limit exceeded |

## Field reference

| Field | Rules |
|-------|-------|
| `name` | required, ≤ 120 chars |
| `gender` | required, `male` or `female` |
| `address` | required, ≤ 255 chars |
| `caste` | required, ≤ 100 chars |
| `appearance` | required, ≤ 100 chars |
| `age` | required integer, 18–120 |
| `profession` | required, ≤ 120 chars |
| `phone` | required, matches `^\+?[0-9\s\-]{7,20}$` |
