# AI Usage

This file records how AI tools were used in this project, as required by the course. Each entry lists the tool, the task, the level of reliance, and how the output was validated and modified.

## Milestone 1 (requirements and planning)

No per-task log was kept before 30 November, so this row summarises a group of tasks (same declaration as Section 3 of the final report).

| Period | Tool | Task | Reliance | Validation and modification |
| --- | --- | --- | --- | --- |
| Sep–Oct 2026 | Claude (Anthropic) | Concept, survey questions, requirements, user stories, use cases, wireframes, development log | Major generation | I chose the idea and scope, ran the survey myself, edited the documents and checked the requirements against the survey answers |

## Milestone 2 (MVP)

No per-task log was kept before 30 November, so this row summarises a group of tasks (same declaration as Section 3 of the final report).

| Period | Tool | Task | Reliance | Validation and modification |
| --- | --- | --- | --- | --- |
| Oct – 29 Nov 2026 | Claude (Anthropic) | Django backend, React map, search, authentication, craft form, ownership, tags, categories, first tests (issues #4–#14) | Major generation | Ran the application and the tests locally after each step, fixed errors with the assistant, committed the working result |

| Date | Tool | Task | Reliance | Validation and modification |
| --- | --- | --- | --- | --- |
| 30.11.2026 | Claude Code (Anthropic) | Reviewed the repository against the milestone and listed missing deliverables | Medium: suggestions, decisions made by me | Compared the list with the MVP specification myself |
| 30.11.2026 | Claude Code | Production deployment setup: `Dockerfile`, `docker-compose.yml`, `render.yaml`, environment-based settings (`DATABASE_URL`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`), WhiteNoise, gunicorn | High: generated code | Ran the test suite, ran the production configuration locally (gunicorn, `DEBUG=False`) and checked `/`, `/api/crafts/`, `/api/docs/` and login; deployed to Render |
| 30.11.2026 | Claude Code | OpenAPI/Swagger documentation with drf-spectacular (`/api/docs/`) | High: generated configuration | Opened the schema and Swagger UI, checked every endpoint is listed |
| 30.11.2026 | Claude Code | `seed_demo` management command (categories, demo user, sample crafts) | High: generated code | Ran it twice to confirm it is idempotent; logged in with the demo user |
| 30.11.2026 | Claude Code | Drafting this milestone report, the SRS changelog and the architecture update | High: draft text | Checked every claim against the code and test output; corrected the requirement statuses |
| 30.11.2026 | Claude Code | Shortened the Milestone 1 survey into a 10-question image form and summarised the collected answers in docs/user-survey/results.md | Medium: wording and summary drafted by AI; responses collected by me from real people | I sent the form myself and pasted the real answers; counts were computed from the raw answers and checked |
| 05.12.2026 | Claude Code | Drafting the MVP milestone review (docs/milestone-review.md) | Medium: draft text; feedback and decisions are mine | Checked every claim against the code, tests, issues, PRs and commits; statuses aligned with the MVP report |

## Final milestone

Entries up to 15 December follow Section 3 of the [final report](deliverables/Basaran_LocalCraftGuide_Final_Report.pdf).

| Date | Tool | Task | Reliance | Validation and modification |
| --- | --- | --- | --- | --- |
| 30.11.–01.12.2026 | Claude Code | Craft detail page, sectioned form, hover previews, parts (FR-12), photo storage in PostgreSQL, UML diagrams | Major generation (code), partial generation (documents) | Unit tests added; checked in a browser against the production configuration and on the live system |
| 05.–06.12.2026 | Claude Code | Part weight/volume, Turkish-aware search and material filter, API coordinate rounding, Swagger examples, units, deliverables folder, CI workflow | Major generation | 16 backend and 8 frontend tests; automated end-to-end check of 32 items on the live system |
| 01.–08.12.2026 | Claude Code | Presentation slides, demo scripts, study notes | Major generation | Rehearsed and presented by me |
| 10.12.2026 | Claude Code | Project wiki pages and final-milestone issues #35–#39 | Major generation | Links checked automatically; content reviewed by me |
| 13.12.2026 | Claude Code | Demo video and the video window on the home page (PRs #40, #41) | Major generation | Watched and checked on the live system |
| 15.12.2026 | Claude Code | Compiling the final report from the repository, the wiki and recorded test runs | Major generation | Claims checked against the frozen code, tests, issues and pull requests |
| 20.12.2026 | Claude Code | Adding the report to the repository, updating this file, the test result files (from the CI log of v0.9) and the wiki | Major generation | CI run on the pull request |

## Summary

AI assistance was used heavily in every phase of the project: Claude generated most of the implementation, deployment setup, tests, documentation, slides and demo video. I directed the work, made the product decisions, collected the survey answers, and reviewed, ran and merged the changes. Disclosure does not reduce my responsibility for the submitted work.
