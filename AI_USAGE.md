# AI Usage

This file records how AI tools were used in this project, as required by the course. Each entry lists the tool, the task, the level of reliance, and how the output was validated and modified.

## Milestone 1 (requirements and planning)

> **TODO (student):** add the AI usage from Milestone 1 here (tool, task, reliance, validation).

## Milestone 2 (MVP)

> **TODO (student):** add any AI use while implementing issues #6–#11 and #14 (search, map, auth, craft submission, ownership, categories/tags), if any.

| Date | Tool | Task | Reliance | Validation and modification |
| --- | --- | --- | --- | --- |
| 30.11.2026 | Claude Code (Anthropic) | Reviewed the repository against the milestone and listed missing deliverables | Medium: suggestions, decisions made by me | Compared the list with the MVP specification myself |
| 30.11.2026 | Claude Code | Production deployment setup: `Dockerfile`, `docker-compose.yml`, `render.yaml`, environment-based settings (`DATABASE_URL`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`), WhiteNoise, gunicorn | High: generated code | Ran the test suite, ran the production configuration locally (gunicorn, `DEBUG=False`) and checked `/`, `/api/crafts/`, `/api/docs/` and login; deployed to Render |
| 30.11.2026 | Claude Code | OpenAPI/Swagger documentation with drf-spectacular (`/api/docs/`) | High: generated configuration | Opened the schema and Swagger UI, checked every endpoint is listed |
| 30.11.2026 | Claude Code | `seed_demo` management command (categories, demo user, sample crafts) | High: generated code | Ran it twice to confirm it is idempotent; logged in with the demo user |
| 30.11.2026 | Claude Code | Drafting this milestone report, the SRS changelog and the architecture update | High: draft text | Checked every claim against the code and test output; corrected the requirement statuses |
| 30.11.2026 | Claude Code | Shortened the Milestone 1 survey into a 10-question image form and summarised the collected answers in docs/user-survey/results.md | Medium: wording and summary drafted by AI; responses collected by me from real people | I sent the form myself and pasted the real answers; counts were computed from the raw answers and checked |
| 05.12.2026 | Claude Code | Drafting the MVP milestone review (docs/milestone-review.md) | Medium: draft text; feedback and decisions are mine | Checked every claim against the code, tests, issues, PRs and commits; statuses aligned with the MVP report |

## Summary

AI was used mainly as an assistant for deployment configuration and documentation in the last days of the MVP milestone. All AI-generated code was run and tested before merging, and I reviewed each file so that I can explain and modify it.
