# Milestone Review — MVP

**Project:** Local Craft Discovery Guide · SWE573 Software Development Practice, 2026/2027-1 · Anıl Başaran
**Live system:** https://local-craft-guide.onrender.com · API docs: https://local-craft-guide.onrender.com/api/docs/ · demo login `demo` / `CraftDemo2026!`
**Repository:** https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment

This review was written **after the MVP presentation** and reflects the feedback received there.

### Feedback from the presentation
- **Measurements should be flexible:** the user should be able to choose the unit for weight and volume, not only grams and litres.
- **Several materials per craft, each with optional measurements:** a craft can have more than one material, and each material can optionally have its own weight and volume.

The parts feature (FR-12: each part with its own materials) is the first step; per-part weight and volume and unit choice are planned in §8.

---

## 1. Project status

### What works
| Feature | Evidence |
| --- | --- |
| Browse crafts on a world map without logging in; popups with hover previews | [#7](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/7), PR [#18](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/18) (commit [54207bc](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/commit/54207bc)) |
| Search by name, category, location, materials and tags; "my crafts" filter | [#6](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/6) |
| Register, log in, log out (token revoked on logout) | [#8](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/8), test `test_logout_revokes_token` |
| Create a craft in a sectioned form: name, description, category, tags, region, map-click location, materials, production process, parts + materials, weight, volume, photo | [#9](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/9), PRs [#21](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/21), [#22](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/22) |
| Edit / delete own crafts only | [#10](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/10), test `test_owner_permissions` |
| Moderated category catalog: users suggest a category, admin approves | [#11](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/11), test `test_category_suggestion_requires_approval` |
| Craft detail page | PR [#20](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/20) |
| Location picked on the map and rounded to 2 decimals (≈ 1 km) in the browser | [requirements changelog v0.2](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/requirements.md) |
| Photos survive redeploys | PR [#23](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/23) |

### What does not work yet
- Ratings and comments (deferred, see §3).
- Only one photo per craft.
- Search and filtering run in the browser; there is no server-side search or pagination.
- The API does not round coordinates itself; a client that bypasses the map can store a precise location (NFR-06 partial).
- Category approval is only possible in the Django admin.

### What changed since Milestone 1
- All Milestone 1 "Questions to decide later" were answered: new categories need admin approval; the location is approximate (rounded); ratings and comments are deferred ([changelog v0.2](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/requirements.md)).
- FR-02 extended: search also covers location, materials and tags; "my crafts" filter added.
- FR-12 (**parts with their own materials**) added after instructor feedback ([changelog v0.3](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/requirements.md)).
- Moved from a local SQLite prototype to a **dockerized deployment on Render with PostgreSQL**.

## 2. Requirements addressed (with evidence)

Same definition as in the MVP report: **completed** means documented, tested and deployed; otherwise **partial**.

| Requirement | Status | Evidence |
| --- | --- | --- |
| FR-01 Browse without login | ✅ Completed | `test_public_listing` |
| FR-02 Search by name, category, tag | 🟡 Partial | Works in the deployed app ([#6](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/6)), but search runs in the browser and has no automated test |
| FR-03 Register / log in | ✅ Completed | `test_registration_and_login`, `test_logout_revokes_token` |
| FR-04 Add a craft | ✅ Completed | `test_authenticated_creation`, `test_anonymous_creation_denied` |
| FR-05 Upload a photo | ✅ Completed (one photo) | `test_uploaded_photo_is_stored_in_database_and_served` (`crafts/test_storage.py`), PR [#23](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/23). Was partial in the MVP report: the upload test was added since |
| FR-06 Materials and production process | ✅ Completed | `test_production_and_volume` |
| FR-07 Weight and volume | ✅ Completed | `test_production_and_volume` |
| FR-08 Existing category or suggestion | ✅ Completed (admin approval) | `test_category_suggestion_requires_approval` |
| FR-09 Tags | ✅ Completed | `test_reusable_tags` |
| FR-10 Approximate location on a map | 🟡 Partial | Coordinate validation tested (`test_invalid_coordinates`); the map picker is checked manually only |
| FR-11 Edit / delete own crafts | ✅ Completed | `test_owner_permissions`, `test_legacy_craft_cannot_be_claimed` |
| FR-12 Parts with materials (new) | ✅ Completed | `test_craft_parts`, PR [#22](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/22) |
| NFR-01 Desktop and mobile | 🟡 Partial | Responsive layout ([#7](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/7)); phone width checked manually, no full mobile acceptance test |
| NFR-02 Hashed passwords | ✅ Completed | Django PBKDF2 via `set_password`; `test_registration_and_login` |
| NFR-03 Only owner edits | ✅ Completed | `test_owner_permissions` |
| NFR-04 Validation | ✅ Completed | `test_invalid_coordinates`, `test_craft_parts`, `test_production_and_volume` |
| NFR-05 Simple interface for first-time visitors | 🟡 Partial | Sectioned form and detail page (PRs [#20](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/20), [#21](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/21)); no usability test yet |
| NFR-06 No exact address shown | 🟡 Partial | Region text instead of an address; the map picker rounds to 2 decimals in the browser, but the API stores what it receives |

Test output: [docs/test-results/m2-review-backend-tests-verbose.txt](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/test-results/m2-review-backend-tests-verbose.txt) (14 tests, 5 December 2026). The MVP submission had 11 tests ([m2-backend-tests-verbose.txt](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/test-results/m2-backend-tests-verbose.txt)).

## 3. Requirements deferred or dropped

| Requirement | Decision | Justification |
| --- | --- | --- |
| Ratings and comments | **Deferred** to the final milestone | The core contribution loop (add → find on map) had priority; reviews depend on it |
| Multiple photos per craft | **Deferred** | One photo was enough to validate the flow; photo storage had to be solved first (§4) |
| Moderator view inside the app | **Deferred** | The Django admin covers category approval for now |
| Exact address of a maker | **Dropped** | Privacy (NFR-06): the form asks for a region, and the map pin is rounded to about 1 km |

## 4. Design changes and reasoning

| Change | Reasoning |
| --- | --- |
| **Photos stored in PostgreSQL** (`DatabaseStorage`, `crafts/storage.py`) instead of the local disk | Render's free tier has no persistent disk: uploaded photos disappeared after every deploy (404 on `/media/`). The database is the only persistent store on the free tier. |
| **Parts** as a separate entity (Craft 1 — * Part, each with materials) | A single "materials" field could not describe e.g. a walnut body with mother-of-pearl inlay (instructor feedback). |
| **Category catalog** as a relational table with suggestions that need approval | Free-text categories would lead to duplicates ("Ceramic", "ceramics") and spam; this answered the Milestone 1 open question. |
| **Tags** as reusable entities (many-to-many) | The same tag can be shared by many crafts and searched. |
| **Location chosen by clicking the map** and rounded to 2 decimals in the browser | Easier than typing coordinates and avoids precise locations from the form. Rounding in the API as well is still open (NFR-06). |
| UML diagrams of the **implemented** system (class, sequence for adding a craft, category state machine) | Keep the design documents consistent with the code: [docs/diagrams](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/tree/main/docs/diagrams), PR [#25](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/25). |

## 5. Test coverage

| Tested | How |
| --- | --- |
| Public listing, registration, login, logout / token revocation | Django API tests, `crafts/test_api.py` |
| Craft creation: authorised vs. anonymous, invalid coordinates, production / volume fields, tags, parts | API tests (`test_craft_parts` covers create, replace, keep on partial update, invalid input) |
| Ownership: only the owner edits / deletes; legacy crafts cannot be claimed | API tests |
| Category suggestions require approval | API test |
| Photo upload and retrieval through `/media/` | `crafts/test_storage.py` |
| Demo data seeding is idempotent | `crafts/test_seed.py` |
| Frontend type-check, build and lint | [m2-frontend-build-lint.txt](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/test-results/m2-frontend-build-lint.txt) |

| Not tested | Why |
| --- | --- |
| Frontend components and map interaction | No component test setup yet; checked manually (search, filter, mobile layout) |
| End-to-end flows in a browser | Planned for the final milestone |
| Performance / load | Free tier; not a requirement for the MVP |

## 6. Deployment status

- **URL:** https://local-craft-guide.onrender.com
- **Dockerized:** yes: `Dockerfile`, `docker-compose.yml` (local), `render.yaml` (Render blueprint: web service + PostgreSQL)
- **Production stack:** gunicorn + Django REST Framework, React/TypeScript build served with WhiteNoise, PostgreSQL
- **Known issues:**
  - The free tier **sleeps after inactivity**: the first request takes ~30–50 s.
  - Photos in the database increase its size; the free PostgreSQL has a size limit → move to object storage later.
  - Moderation only through the Django admin.
  - Search runs in the browser; it will slow down with many crafts.
  - The API stores coordinates as sent; rounding happens only in the form (NFR-06).
  - Photos uploaded before PR #23 were lost in earlier redeploys and had to be uploaded again.

## 7. Reflection: what the build taught me that the plan did not anticipate

- **Hosting constraints are requirements.** The plan assumed uploaded files stay on disk. The ephemeral filesystem was only discovered after deployment, when photos returned 404.
- **Real data breaks simple models.** A single "materials" field looked fine on paper but could not describe real crafts → parts.
- **Open questions must be closed early.** Category approval, location meaning and ratings were "decide later" questions in Milestone 1; each one changed the data model when it was answered.
- **Privacy must be enforced on the server, too.** Rounding the pin in the map picker was easy, but writing this review showed that the API itself accepts precise coordinates. A rule that only the UI enforces can be bypassed.
- **Deploy early.** Map tiles and marker icons broke only in production; deploying earlier would have found these issues sooner.

## 8. Plan to the final milestone

Code freeze: **6 December 2026**; final demo: 8 December; final report: 11 December.

| When | Work |
| --- | --- |
| Before code freeze (6 Dec) | Make the core flows reliable — **add, list and search crafts** — tested on the live system; fix what breaks |
| Before code freeze (6 Dec) | Presentation feedback: optional weight and volume **per part/material**, and a unit choice for weight and volume |
| Before code freeze (6 Dec) | Round coordinates in the API as well (NFR-06) |
| 6–11 Dec | Final report, user manual, updated requirement table and test results |
| After the course | Ratings and comments, multiple photos, server-side search, moderator view in the app, object storage for photos |

## 9. AI usage summary for this period

| Tool | Task | Reliance | Validation |
| --- | --- | --- | --- |
| Claude Code | Deployment setup (Docker, Render, PostgreSQL settings), OpenAPI docs, demo seed command | High (generated code) | Ran tests and the production config locally, checked endpoints, deployed |
| Claude Code | Photo storage fix, detail page, parts feature, UML diagrams | High | Tests added and run; checked in the live system |
| Claude Code | Drafting the MVP report and this review | Medium | Checked each claim against the code, tests and commits |

All AI output was reviewed, run and tested before merging. Details: [AI_USAGE.md](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/AI_USAGE.md).
