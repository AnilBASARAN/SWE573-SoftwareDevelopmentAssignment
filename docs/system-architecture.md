# Initial System Architecture (v0.1)

## Overview
The application follows a client/server architecture with a React + TypeScript single-page frontend, a Django REST Framework backend, and PostgreSQL persistent storage. PostGIS is planned for spatial queries.

```text
Browser (React + TypeScript)
            |
         HTTPS / JSON
            |
Django REST Framework (Python)
       |               |
Authentication     Craft domain logic
       |               |
       +------- PostgreSQL -------+
                   |
                PostGIS

Media storage (planned): uploaded craft photographs
```

## Core Domain Entities (Provisional)
- User: registered contributor or moderator.
- Craft: title, narrative, materials, production methods, optional measurements, creator, timestamps.
- Location: geographic coordinates with publicly visible precision rules.
- Category: moderated taxonomy; new entries can be proposed.
- Tag: flexible contributor-supplied keywords.
- CraftImage: reference and metadata for uploaded images.

## Planned API Responsibilities
- Read craft listings and craft details for visitors.
- Authenticate contributors before write operations.
- Create and update entries with server-side validation.
- Search/filter crafts and later support geographic radius queries.
- Enforce record ownership and moderation permissions.

## Initial Development Strategy
1. Establish local development and database environments.
2. Implement a minimal health endpoint and frontend API request.
3. Model craft records and expose list/detail/create endpoints.
4. Add forms and map visualization with test coverage.
5. Expand based on validated user stories.

## Quality Considerations
- Never commit credentials or secrets.
- Validate file uploads, geographic coordinates, numeric units, and user input.
- Add automated model/API tests as features are implemented.
- Document run commands and dependencies after verified setup.

Status: proposed design, not an as-built system diagram.

## Update for Milestone 2 (implemented architecture)

The implemented MVP differs from the v0.1 plan in these points:

- **PostGIS is not used.** Coordinates are stored as two float fields; spatial queries are not needed yet because filtering is done on the client.
- **Single deployable container.** The React app is built in a Docker build stage and served by Django through WhiteNoise, so the API and frontend share one origin (no CORS configuration needed).
- **Database:** PostgreSQL in deployment (`DATABASE_URL`), SQLite for local development.
- **Authentication:** DRF token authentication; the token is kept in session storage and revoked on logout.
- **Category moderation:** `Category.approved` flag; suggestions are created unapproved and approved in the Django admin.
- **Media:** uploaded photos are stored in PostgreSQL through a custom Django storage backend (`crafts/storage.py`) and served at `/media/...`. The free hosting tier has no persistent disk, so files written to disk were lost on every redeploy. Object storage (e.g. S3) remains the option for a larger system.

```text
Browser (React + TypeScript + Leaflet)
        |  HTTPS, same origin
gunicorn -> Django + DRF  (WhiteNoise serves the built React app and static files)
        |
PostgreSQL (Render): data and uploaded photos
```

Data model: `User 1—* Craft *—1 Category`, `Craft *—* Tag`, `Craft 1—* CraftPart`.

UML diagrams of the implemented system (class, sequence of the add-craft workflow, category state machine): [docs/diagrams](diagrams/README.md).
