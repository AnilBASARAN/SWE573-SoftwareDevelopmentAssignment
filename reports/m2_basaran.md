# SWE573 — MVP Milestone Report (Milestone 2)

**Project:** Local Craft Discovery Guide
**Student:** Anıl Başaran
**Course:** SWE573 Software Development Practice, Boğaziçi University, Fall 2026
**Release:** `0.2.0-beta` (tag `milestone-2`)
**Date:** 30 November 2026

## 1. Deliverables

| Deliverable | Link |
| --- | --- |
| Repository | https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment |
| Deployment | `<DEPLOYMENT_URL>` |
| API documentation (Swagger UI) | `<DEPLOYMENT_URL>/api/docs/` (ReDoc: `/api/redoc/`, OpenAPI schema: `/api/schema/`) |
| Pre-release | https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/releases/tag/milestone-2 |
| Demo video | `<DEMO_VIDEO_URL>` |
| Test credentials | username `demo`, password `CraftDemo2026!` |

> The deployment runs on a free hosting tier, so the first request after a period of inactivity can take up to a minute.

## 2. MVP Summary

Local Craft Discovery Guide is a location-based web application where travellers discover handmade and traditional crafts on a world map, and registered contributors document crafts with photos, materials, production process, optional measurements, categories and tags.

In this milestone, the project moved from an initial prototype (read-only craft list on a map) to a working MVP:

- visitors browse and search crafts on a world map without an account,
- users register, log in and log out (token authentication, token revoked on logout),
- authenticated users create crafts with photo, approximate location, materials, production process, weight and volume,
- only the owner of a craft can edit or delete it,
- categories come from a moderated catalogue; users can propose new categories, which appear after admin approval,
- users attach free-form tags to crafts,
- the application is containerised, uses PostgreSQL in deployment and exposes OpenAPI documentation.

## 3. Requirements Status

| ID | Requirement | Status | Notes |
| --- | --- | --- | --- |
| FR-01 | Visitors can browse crafts without logging in | Done | Public list and map |
| FR-02 | Search crafts by name, category or tag | Done | Client-side search over name, category, location, materials and tags; category filter; "my crafts" filter |
| FR-03 | Register and log in | Done | Token auth; Django password validators; logout revokes the token |
| FR-04 | Logged-in users add a craft with name, description, location | Done | Server-side validation |
| FR-05 | Upload at least one photo | Done (one photo) | Max 5 MB; multiple photos planned |
| FR-06 | Enter materials and production process | Done | |
| FR-07 | Optional weight (g) and volume (L) | Done | Non-negative validation |
| FR-08 | Select an existing category or suggest a new one | Done | Suggestions need admin approval in Django admin |
| FR-09 | Add tags | Done | Up to 10 tags, normalised to lower case, reused across crafts |
| FR-10 | See approximate location on a map | Done | Leaflet map; coordinates chosen by clicking the map, rounded to 2 decimals (~1 km) |
| FR-11 | Edit or delete own crafts | Done | Owner-only controls in UI and API |
| NFR-01 | Desktop and mobile browsers | Partially verified | Responsive layout; full mobile acceptance test pending |
| NFR-02 | Passwords not stored in plain text | Done | Django PBKDF2 hashing |
| NFR-03 | Only owner edits/deletes | Done | `IsOwnerOrReadOnly` permission, covered by tests |
| NFR-04 | Validate required fields and measurements | Done | Serializer validation (coordinates, image size, measurements, tags) |
| NFR-05 | Simple interface for first-time visitors | Done | Single-page map + list layout |
| NFR-06 | Exact private addresses not shown automatically | Partially | Free-text location and rounded map coordinates; automatic obfuscation planned |

Deferred beyond MVP (as defined in the project scope): ratings and reviews, comments, following users, recommendations, multiple photos per craft, server-side search and pagination.

## 4. Architecture and Deployment

```text
Browser (React 19 + TypeScript + Leaflet)
        │  HTTPS / JSON (same origin)
Django 6 + Django REST Framework  (gunicorn, WhiteNoise serves the built React app)
        │
PostgreSQL (deployment) / SQLite (local development)
Media: uploaded photos stored on the application server
```

- **Single container:** a multi-stage `Dockerfile` builds the React app with Node and serves it from Django with WhiteNoise, so the frontend and API share one origin (no CORS).
- **Configuration through environment variables:** `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`, `DATABASE_URL`.
- **Hosting:** Render (`render.yaml` blueprint: web service + managed PostgreSQL). On start-up the container runs migrations and the idempotent `seed_demo` command (approved categories, demo user, sample crafts).
- **Local run with Docker:** `docker compose up --build`, then open http://localhost:8000.
- **Local development without Docker:** `python manage.py runserver` and `npm run dev` in `frontend/` (Vite proxies `/api` and `/media` to Django).

## 5. API Documentation

The API is documented with OpenAPI 3 generated by drf-spectacular:

| Method | Endpoint | Auth | Purpose |
| --- | --- | --- | --- |
| POST | `/api/auth/register/` | – | Create an account, returns a token |
| POST | `/api/auth/login/` | – | Obtain a token |
| POST | `/api/auth/logout/` | Token | Revoke the token |
| GET | `/api/crafts/` | – | List crafts |
| POST | `/api/crafts/` | Token | Create a craft (multipart, optional image) |
| GET | `/api/crafts/{id}/` | – | Craft detail |
| PATCH/PUT | `/api/crafts/{id}/` | Owner | Update a craft |
| DELETE | `/api/crafts/{id}/` | Owner | Delete a craft |
| GET | `/api/crafts/categories/` | – | Approved categories |
| POST | `/api/crafts/categories/suggest/` | Token | Propose a category |

Interactive documentation: `/api/docs/` (Swagger UI), `/api/redoc/` (ReDoc).

## 6. Testing

- **Backend:** 11 automated API tests (`python manage.py test crafts`) covering registration, login/logout, authenticated craft creation, coordinate validation, owner-only update/delete, tags and category moderation. All pass.
- **Frontend:** TypeScript build (`npm run build`) and ESLint (`npm run lint`) pass without errors.
- **Production smoke test:** the production configuration (`DJANGO_DEBUG=False`, gunicorn) was started locally; `/`, `/api/crafts/`, `/api/crafts/categories/`, `/api/docs/` and `/api/schema/` returned HTTP 200 and the demo user could log in.
- **Manual acceptance checks:** register → log in → create craft with photo → reload and confirm persistence → edit → delete; search with matching and non-matching terms; category filter.

## 7. Project Management

- Work is tracked in GitHub issues (#1–#15) with the "Project Planning" milestone; commits reference issue numbers.
- Development log for iteration 1 and an iteration 2 report are in `docs/`.
- Design documents: project scope, requirements, user stories, use cases, wireframes, system architecture and technology evaluation in `docs/`.

## 8. Known Limitations

- Uploaded photos are stored on the application server; on the free hosting tier they are not persistent across redeploys. Object storage is planned.
- Search and filtering are client-side; server-side search and pagination are needed as data grows.
- Category approval is done through the Django admin; there is no moderator UI yet.
- No rate limiting on authentication endpoints yet.
- The frontend is a single large component; it will be split into components with frontend tests.

## 9. Plan for the Final Milestone

1. Ratings and reviews for crafts.
2. Multiple photos per craft and persistent object storage.
3. Server-side search, filtering by tag and pagination.
4. Automatic location obfuscation (NFR-06) and a moderator view for category proposals.
5. Frontend refactoring into components with tests; CI pipeline for tests and lint.
6. UML diagrams (class, sequence, deployment) and a user manual.

## 10. Use of AI Tools

AI assistance (Claude Code) was used for code review, preparing the deployment configuration (Dockerfile, Render blueprint, production settings, API documentation setup) and drafting this report. All generated changes were reviewed, run and tested locally before being committed; the requirements status above reflects the tested behaviour.
