# SWE573 - Software Development Practice

This repository was created for the SWE573 – Software Development Practice course project as part of the Master's Program in Software Engineering at Boğaziçi University.

## Project: Local Craft Discovery Guide

Local Craft Discovery Guide is a location-based web application for discovering handmade and indigenous craft items around places users are visiting or planning to visit.

The application aims to help travelers discover authentic local crafts, learn about their cultural background, find where they are available, and rate or review their experiences.

The idea is similar to a travel guide such as the Michelin Guide, but instead of focusing on restaurants and local cuisine, the platform focuses on local crafts, traditional products, and culturally significant handmade items.

## Problem

Information about authentic local crafts and traditional products is often scattered across travel websites, blogs, social media, and local sources.

This project aims to provide a single location-based platform where travelers can discover and evaluate local crafts near their current or planned travel destinations.

## Target Users

The primary users are travelers interested in authentic local experiences, handmade products, traditional craftsmanship, and cultural heritage.

## Project Goals

- Help travelers discover authentic handmade and local crafts based on location.
- Provide information about the cultural background and origin of local crafts.
- Allow users to rate and review crafts they have discovered.
- Make traditional and culturally significant products easier to discover while traveling.
## Installation

### System requirements
- Docker 24+ with Docker Compose v2 (recommended), **or**
- Python 3.12+ and Node.js 20+ for local development without Docker
- ~2 GB free disk space

### Run with Docker (PostgreSQL included)
```bash
git clone https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment.git
cd SWE573-SoftwareDevelopmentAssignment
docker compose up --build
```
Open http://localhost:8000 (API docs: http://localhost:8000/api/docs/). On start-up the container applies migrations and creates demo data: 12 sample crafts with photos (see [photo attribution](crafts/seed_images/ATTRIBUTION.md)) and the test users `demo` and `traveler` (password `CraftDemo2026!`).

### Build and run the image alone
```bash
docker build -t local-craft-guide .
docker run -p 8000:8000 -e DJANGO_SECRET_KEY=change-me -e DATABASE_URL=postgres://USER:PASSWORD@HOST:5432/DB local-craft-guide
```

### Environment variables
| Variable | Required | Default | Purpose |
| --- | --- | --- | --- |
| `DJANGO_SECRET_KEY` | yes (production) | insecure dev key | Django secret key |
| `DJANGO_DEBUG` | no | `True` (`False` in the Docker image) | Debug mode |
| `DJANGO_ALLOWED_HOSTS` | no | `localhost,127.0.0.1` | Comma-separated host names |
| `DATABASE_URL` | no | local SQLite file | PostgreSQL connection URL |
| `DEMO_USERNAME`, `DEMO_PASSWORD` | no | `demo`, `CraftDemo2026!` | Test user created by `seed_demo` (owns the sample crafts) |
| `DEMO2_USERNAME`, `DEMO2_PASSWORD` | no | `traveler`, `CraftDemo2026!` | Second test user, to check that crafts of others cannot be edited |
| `ADMIN_USERNAME`, `ADMIN_PASSWORD` | no | `admin`, – | Admin for approving category suggestions at `/admin/`; created only when `ADMIN_PASSWORD` is set (generated on Render) |
| `RENDER_EXTERNAL_HOSTNAME` | set by Render | – | Added to allowed hosts automatically |

### Deploy to Render
The repository contains a `render.yaml` blueprint (web service + PostgreSQL). In Render: **New → Blueprint →** select this repository, branch `main` → **Apply**.

### Local development without Docker
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate && python manage.py seed_demo
python manage.py runserver
```
In a second terminal:
```bash
cd frontend && npm ci && npm run dev
```
Open http://localhost:5173 (Vite proxies `/api` and `/media` to Django).

### Tests
```bash
python manage.py test crafts -v 2
cd frontend && npm test && npm run build && npm run lint
```
