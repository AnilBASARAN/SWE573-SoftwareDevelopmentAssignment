# SWE573 — MVP Milestone Report (Milestone 2)

**Project:** Local Craft Discovery Guide
**Student:** Anıl Başaran
**Course:** SWE573 Software Development Practice, Boğaziçi University, Fall 2026
**Release:** `0.2.0-beta` (tag `milestone-2`)
**Date:** 30 November 2026

## 1. Submission Links

| Item | Link |
| --- | --- |
| Repository | https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment |
| Deployment | https://local-craft-guide.onrender.com |
| API documentation (Swagger UI) | https://local-craft-guide.onrender.com/api/docs/ (ReDoc: `/api/redoc/`, OpenAPI schema: `/api/schema/`) |
| Pre-release | https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/releases/tag/milestone-2 |
| Demo video | DEMO_VIDEO_URL |
| Test credentials | username `demo`, password `CraftDemo2026!` (you can also register a new account) |

The deployment runs on Render's free tier: the first request after inactivity can take up to a minute.

## 2. MVP Summary and Core Workflow

Local Craft Discovery Guide is a location-based web application where travellers discover handmade and traditional crafts on a world map, and registered contributors document crafts.

Core workflow a new user can complete without help:

1. Open the deployment URL, browse crafts on the map and in the list, search and filter (no account needed).
2. Register or log in with the test credentials.
3. Add a craft: name, description, approved category, location text, materials, production process, optional weight (g) and volume (L), tags, a photo, and an approximate location chosen by clicking the map.
4. Edit or delete own crafts (other users' crafts cannot be changed).
5. Suggest a new category; it appears in the list after an admin approves it.

## 3. Requirement Status

Completed means documented, tested and deployed. Requirements: [docs/requirements.md](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/requirements.md).

| ID | Requirement | Status | Code | Test | Deployed feature |
| --- | --- | --- | --- | --- | --- |
| FR-01 | Browse crafts without logging in | Completed | [CraftListView](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/views.py#L16) | [test_public_listing](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L13) | Home page, `GET /api/crafts/` |
| FR-02 | Search by name, category or tag | Partial | [client-side filter](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/frontend/src/App.tsx#L167) | Manual only (UT-02) | Search box and category filter on the home page |
| FR-03 | Register and log in | Completed | [RegisterView](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/views.py#L38), [LogoutView](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/views.py#L62) | [test_registration_and_login](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L31), [test_logout_revokes_token](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L63) | Sign up / Log in buttons |
| FR-04 | Add a craft with name, description, location | Completed | [perform_create](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/views.py#L21) | [test_authenticated_creation](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L19), [test_anonymous_creation_denied](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L16) | "Add craft" form |
| FR-05 | Upload a photo | Partial (one photo; no automated upload test) | [validate_image](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/serializers.py#L45) | Manual (UT-03) | Photo field in the craft form |
| FR-06 | Materials and production process | Completed | [CraftSerializer](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/serializers.py#L40) | [test_production_and_volume](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L88) | Craft form and craft card |
| FR-07 | Optional weight (g) and volume (L) | Completed | [CraftSerializer](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/serializers.py#L9) | [test_production_and_volume](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L88) | Craft form and craft card |
| FR-08 | Select a category or suggest a new one | Completed | [CategoryListView](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/views.py#L71), [CategorySuggestionView](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/views.py#L78) | [test_category_suggestion_requires_approval](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L101) | Category select and "Suggest a new category" |
| FR-09 | Add tags | Completed | [validate_tag_names](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/serializers.py#L13) | [test_reusable_tags](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L72) | Tags field and tags on craft cards |
| FR-10 | Approximate location on a map | Partial (map UI tested manually) | [LocationPicker](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/frontend/src/App.tsx#L25), [coordinate validation](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/serializers.py#L50) | [test_invalid_coordinates](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L26) | World map with markers |
| FR-11 | Edit or delete own crafts | Completed | [CraftDetailView](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/views.py#L32) | [test_owner_permissions](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L38) | Edit / Delete on own crafts |
| NFR-01 | Desktop and mobile browsers | Partial | [App.css](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/frontend/src/App.css) | Manual (UT-06) | Responsive layout |
| NFR-02 | Passwords not stored as plain text | Completed | Django `set_password` in [RegisterView](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/views.py#L38) | [test_registration_and_login](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L31) | – |
| NFR-03 | Only the owner can edit/delete | Completed | [IsOwnerOrReadOnly](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/views.py#L25) | [test_owner_permissions](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L38), [test_legacy_craft_cannot_be_claimed](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L55) | – |
| NFR-04 | Validate required fields and measurements | Completed | [CraftSerializer.validate](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/serializers.py#L50) | [test_invalid_coordinates](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L26), [test_production_and_volume](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py#L88) | Form error messages |
| NFR-05 | Simple interface for first-time visitors | Partial | [App.tsx](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/frontend/src/App.tsx) | Manual (UT-01) | Home page |
| NFR-06 | No exact private addresses shown automatically | Partial | Coordinates rounded to 2 decimals in [LocationPicker](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/frontend/src/App.tsx#L25) | Not tested | Map markers |

## 4. Changes Since Milestone 1 (SRS Changelog)

The full changelog is in [docs/requirements.md](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/requirements.md#changelog). In short: tags are searchable, one photo per craft, new categories need approval, location is picked on the map and rounded for privacy, ratings and comments stay deferred, PostgreSQL is used in deployment.

## 5. Design Documents

- [System architecture (with Milestone 2 update)](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/system-architecture.md)
- [Use cases](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/use-cases.md), [user stories](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/user-stories.md), [wireframes](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/wireframes.md), [technology evaluation](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/technology-evaluation.md), [project scope](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/project-scope.md)

Main design changes: no PostGIS (plain float coordinates are enough while filtering is client-side), a single Docker container serving both the React build and the API, and an `approved` flag on categories for moderation.

## 6. API Documentation

Swagger UI: https://local-craft-guide.onrender.com/api/docs/ — generated from the code with drf-spectacular and covers all endpoints of this release.

| Method | Endpoint | Auth | Purpose |
| --- | --- | --- | --- |
| POST | `/api/auth/register/` | – | Create an account, returns a token |
| POST | `/api/auth/login/` | – | Obtain a token |
| POST | `/api/auth/logout/` | Token | Revoke the token |
| GET | `/api/crafts/` | – | List crafts |
| POST | `/api/crafts/` | Token | Create a craft (multipart, optional image) |
| GET | `/api/crafts/{id}/` | – | Craft detail |
| PUT / PATCH | `/api/crafts/{id}/` | Owner | Update a craft |
| DELETE | `/api/crafts/{id}/` | Owner | Delete a craft |
| GET | `/api/crafts/categories/` | – | Approved categories |
| POST | `/api/crafts/categories/suggest/` | Token | Propose a category |

### Example 1 — Log in (User)

```http
POST /api/auth/login/
Content-Type: application/json

{"username": "demo", "password": "CraftDemo2026!"}
```
```json
200 OK
{"token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"}
```

### Example 2 — Create a craft (Craft, Tag, Category)

```http
POST /api/crafts/
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
Content-Type: application/json

{"name": "Hand-woven Kilim", "description": "Flat-woven wool rug.", "category": "Textiles",
 "location": "Usak, Turkey", "materials": "Wool, natural dyes",
 "production_process": "Woven on a vertical loom.", "weight": 2500,
 "latitude": 38.68, "longitude": 29.41, "tag_names": "rug, wool"}
```
```json
201 Created
{"id": 4, "name": "Hand-woven Kilim", "description": "Flat-woven wool rug.", "category": "Textiles",
 "location": "Usak, Turkey", "materials": "Wool, natural dyes", "weight": 2500, "volume": null,
 "production_process": "Woven on a vertical loom.", "image": null, "latitude": 38.68,
 "longitude": 29.41, "can_edit": true, "tags": ["rug", "wool"]}
```
Errors: `401` without a token; `400` for an unapproved category, missing fields, only one coordinate, latitude outside ±85, or more than 10 tags.

### Example 3 — Suggest a category (Category)

```http
POST /api/crafts/categories/suggest/
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
Content-Type: application/json

{"name": "Basketry"}
```
```json
201 Created
{"name": "Basketry", "approved": false}
```
If the category already exists (case-insensitive), the existing one is returned with `200 OK`.

## 7. Test Plan and Results

### Unit / API tests
11 automated API tests in [crafts/test_api.py](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/crafts/test_api.py), run with `python manage.py test crafts -v 2`. **Result: 11 passed, 0 failed.** Verbose output: [docs/test-results/m2-backend-tests-verbose.txt](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/test-results/m2-backend-tests-verbose.txt).

Covered: public listing, anonymous creation denied, authenticated creation, coordinate validation, registration and login, token revocation on logout, owner-only update/delete, legacy crafts without owner, tags, production process and volume, category suggestion and approval.

Frontend: TypeScript build and ESLint pass, output in [docs/test-results/m2-frontend-build-lint.txt](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/test-results/m2-frontend-build-lint.txt).

Not covered by automated tests (and why): client-side search and filters, the map component and the React forms. There is no frontend test framework yet; these are covered by the user tests below and planned for the final milestone (Vitest + React Testing Library).

### User tests (manual, on the deployment)

| ID | Scenario | Expected | Result |
| --- | --- | --- | --- |
| UT-01 | Open the site without logging in | Map and craft list visible | To be confirmed on deployment |
| UT-02 | Search "glass", then a non-matching word, then clear filters | Matching craft only; empty state; all crafts | To be confirmed on deployment |
| UT-03 | Log in as `demo`, add a craft with photo and map location, reload | Craft persists with photo and marker | To be confirmed on deployment |
| UT-04 | Edit and delete own craft | Changes saved; craft removed | To be confirmed on deployment |
| UT-05 | Log in as another user | No edit/delete buttons on demo's crafts | To be confirmed on deployment |
| UT-06 | Open the site on a phone | Layout usable | To be confirmed on deployment |

## 8. Installation

Docker, system requirements and all environment variables: [README — Installation](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/README.md#installation).

Quick start: `docker compose up --build`, then open http://localhost:8000.

## 9. Deployment

- URL: https://local-craft-guide.onrender.com (Render, free tier) — Docker image built from the repository's [Dockerfile](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/Dockerfile) using the [render.yaml](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/render.yaml) blueprint, with managed PostgreSQL.
- On start-up: migrations, then the idempotent `seed_demo` command (approved categories, demo user, 3 sample crafts).
- Known issues: uploaded photos are not persistent across redeploys on the free tier; cold start after inactivity.

## 10. Milestone Review

To be added after the presentation on 01.12.2026 (due 05.12.2026), reflecting the feedback received.

## 11. Individual Contributions

- **Member:** Anıl Başaran
- **Responsibilities:** All parts of the project (single-member project): requirements, design, backend, frontend, tests, deployment and documentation.
- **Main contributions:** Django REST API for crafts, categories, tags and authentication; owner-based permissions; React + Leaflet frontend with map, search, filters and craft form; API tests; Docker and Render deployment; documentation in `docs/`.
- **API contribution:** `POST /api/crafts/` (Example 2 above). It is used by the "Add craft" form: the frontend sends multipart form data with the token; the serializer validates coordinates, image size and tags, reuses existing tags, and saves the craft with the logged-in user as owner.
- **Code-related significant issues:** [#6](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/6) search and filtering, [#7](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/7) map layout, [#8](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/8) registration and login, [#9](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/9) craft submission with photo and location, [#10](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/10) ownership and permissions, [#11](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/11) categories and tags, [#14](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/14) map location picker, [#13](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/13) tests and deployment.
- **Non-code-related significant issues:** [#1](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/1)–[#3](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/3) concept, survey and requirements (Milestone 1); [#12](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/12) architecture and development documents; [#15](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/15) presentation and demo.
- **Pull requests:** Until this milestone, work was committed directly to `main` (commits reference issue numbers). From this milestone on, changes are merged through pull requests; the milestone documentation was merged through the first PR. No merge conflicts occurred.
- **Additional information:** –

## 12. AI Usage Summary

Details: [AI_USAGE.md](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/AI_USAGE.md). In this milestone, Claude Code was used to review the repository against the specification, to generate the deployment configuration (Dockerfile, Render blueprint, production settings), the Swagger setup and the demo seed command, and to draft documentation. All generated code was run, tested locally and on the deployment, and reviewed so that I can explain it.
