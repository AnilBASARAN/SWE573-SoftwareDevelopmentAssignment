# Final Deliverables — Local Craft Discovery Guide

SWE573 Software Development Practice, Boğaziçi University, Fall 2026 · Anıl Başaran
Code freeze: 6 December 2026 · Release: `v0.9` (pre-release on `main`)

All deliverables are in this repository. Links below are relative to the repository root unless they point to the live system.

## Software

| Deliverable | Link |
| --- | --- |
| Live system | https://local-craft-guide.onrender.com (free tier: the first request after inactivity can take about a minute) |
| Test credentials | `demo` / `CraftDemo2026!` (owns the sample crafts) · `traveler` / `CraftDemo2026!` (second user, to check owner-only editing) |
| API documentation (Swagger UI) | https://local-craft-guide.onrender.com/api/docs/ · ReDoc: `/api/redoc/` |
| OpenAPI schema (export) | [api/openapi.yaml](api/openapi.yaml) |
| Pre-release `v0.9` | https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/releases/tag/v0.9 |
| Earlier pre-release `0.2.0-beta` | https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/releases/tag/milestone-2 |
| Installation (Docker, environment variables, system requirements) | [README — Installation](../README.md#installation) |
| Dockerfile / Compose / Render blueprint | [Dockerfile](../Dockerfile) · [docker-compose.yml](../docker-compose.yml) · [render.yaml](../render.yaml) |

## Requirements and design

| Deliverable | Link |
| --- | --- |
| Requirements (SRS) with changelog v0.1 → v0.4 | [docs/requirements.md](../docs/requirements.md) |
| Project scope | [docs/project-scope.md](../docs/project-scope.md) |
| User stories · use cases | [docs/user-stories.md](../docs/user-stories.md) · [docs/use-cases.md](../docs/use-cases.md) |
| Wireframes | [docs/wireframes.md](../docs/wireframes.md) |
| System architecture (planned and implemented) | [docs/system-architecture.md](../docs/system-architecture.md) |
| UML diagrams: class, sequence (add a craft), category state machine | [docs/diagrams](../docs/diagrams/README.md) |
| Technology evaluation | [docs/technology-evaluation.md](../docs/technology-evaluation.md) |
| Potential user survey (5 respondents) | [docs/user-survey/results.md](../docs/user-survey/results.md) |

## Reports

| Deliverable | Link |
| --- | --- |
| **Final project report** (signed, PDF) | [Basaran_LocalCraftGuide_Final_Report.pdf](Basaran_LocalCraftGuide_Final_Report.pdf) |
| Demo video (4 min 38 s) | https://local-craft-guide.onrender.com/demo/local-craft-demo.mp4 · [file](../frontend/public/demo/local-craft-demo.mp4) |
| Milestone 1 development logs | [PDF](../docs/SWE573_Project_Development_Log_Iteration_1_FINAL.pdf) |
| MVP milestone report (Milestone 2) | [reports/m2_basaran.md](../reports/m2_basaran.md) |
| MVP milestone review (after the presentation) | [docs/milestone-review.md](../docs/milestone-review.md) |
| AI usage declaration | [AI_USAGE.md](../AI_USAGE.md) |
| Sample photo attribution (Wikimedia Commons licences) | [crafts/seed_images/ATTRIBUTION.md](../crafts/seed_images/ATTRIBUTION.md) |

## Tests

| Deliverable | Link |
| --- | --- |
| Backend API tests (verbose output) | [test-results/backend-tests.txt](test-results/backend-tests.txt) |
| Frontend unit tests, type-check build and lint | [test-results/frontend-tests-build-lint.txt](test-results/frontend-tests-build-lint.txt) |
| Earlier results (MVP) | [docs/test-results](../docs/test-results) |

Run them: `python manage.py test crafts -v 2` and `cd frontend && npm test && npm run build && npm run lint`.

## Screenshots of the live system

| | |
| --- | --- |
| [Map with hover preview](screenshots/01-map-hover-preview.png) | [Craft detail page with parts](screenshots/02-craft-detail.png) |
| [Add-craft form with parts](screenshots/03-add-craft-form-parts.png) | [Craft page on a phone](screenshots/04-craft-detail-phone.png) |

## Project management

| Deliverable | Link |
| --- | --- |
| Issues | https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues?q=is%3Aissue |
| Pull requests | https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pulls?q=is%3Apr |
| Wiki (deliverables page) | https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/wiki/Deliverables |
