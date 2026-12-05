# Milestone Review — MVP

**Project:** Local Craft Discovery Guide · SWE573 Software Development Practice, 2026/2027-1 · Anıl Başaran
**Live system:** https://local-craft-guide.onrender.com · API docs: https://local-craft-guide.onrender.com/api/docs/ · demo login `demo` / `CraftDemo2026!`
**Repository:** https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment

This review was written **after the MVP presentation** and reflects the feedback received there.

---

## 1. Project status

### What works
| Feature | Evidence |
| --- | --- |
| Browse crafts on a world map without logging in; popups with hover previews | [#7](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/7), commit [54207bc](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/commit/54207bc) |
| Search by name, category, location, materials and tags; "my crafts" filter | [#6](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/6) |
| Register, log in, log out (token revoked on logout) | [#8](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/8), test `test_logout_revokes_token` |
| Create a craft in a sectioned form: name, description, category, tags, region, map-click location, materials, production process, parts + materials, weight, volume, photo | [#9](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/9), PRs [#21](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/21), [#22](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/22) |
| Edit / delete own crafts only | [#10](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/10), test `test_owner_permissions` |
| Moderated category catalog: users suggest a category, admin approves | [#11](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/11), test `test_category_suggestion_requires_approval` |
| Craft detail page | PR [#20](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/20) |
| Approximate location only (rounded to 2 decimals ≈ 1 km) | [requirements changelog v0.2](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/requirements.md) |
| Photos survive redeploys | PR [#23](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/23) |

### What does not work yet
- Ratings and comments (deferred, see §3).
- Reporting inappropriate content; moderation is only possible in the Django admin.
- Only one photo per craft.

### What changed since Milestone 1
- All Milestone 1 "Questions to decide later" were answered: new categories need admin approval; the location is approximate (rounded); ratings and comments are deferred ([changelog v0.2](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/requirements.md)).
- FR-02 extended: search also covers location, materials and tags; "my crafts" filter added.
- FR-12 (**parts with their own materials**) added after instructor feedback ([changelog v0.3](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/requirements.md)).
- Moved from a local SQLite prototype to a **dockerized deployment on Render with PostgreSQL**.

## 2. Requirements addressed (with evidence)

| Requirement | Status | Evidence |
| --- | --- | --- |
| FR-01 Browse without login | ✅ | `test_public_listing` |
| FR-02 Search by name, category, tag | ✅ | [#6](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/6) |
| FR-03 Register / log in | ✅ | `test_registration_and_login` |
| FR-04 Add a craft | ✅ | `test_authenticated_creation`, `test_anonymous_creation_denied` |
| FR-05 Upload a photo | ✅ (one photo) | `crafts/test_storage.py`, PR [#23](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/23) |
| FR-06 Materials and production process | ✅ | `test_production_and_volume` |
| FR-07 Weight and volume | ✅ | `test_production_and_volume` |
| FR-08 Existing category or suggestion | ✅ (admin approval) | `test_category_suggestion_requires_approval` |
| FR-09 Tags | ✅ | `test_reusable_tags` |
| FR-10 Approximate location on a map | ✅ | `test_invalid_coordinates` |
| FR-11 Edit / delete own crafts | ✅ | `test_owner_permissions`, `test_legacy_craft_cannot_be_claimed` |
| FR-12 Parts with materials (new) | ✅ | PR [#22](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/22) |
| NFR-01 Desktop and mobile | ✅ | [#7](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/7) responsive map controls |
| NFR-02 Hashed passwords | ✅ | Django PBKDF2 |
| NFR-03 Only owner edits | ✅ | `test_owner_permissions` |
| NFR-04 Validation | ✅ | `test_invalid_coordinates` |
| NFR-06 No exact address | ✅ | coordinates rounded before storage |

Test output: [docs/test-results/m2-backend-tests-verbose.txt](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/test-results/m2-backend-tests-verbose.txt)

## 3. Requirements deferred or dropped

| Requirement | Decision | Justification |
| --- | --- | --- |
| Ratings and comments | **Deferred** to the final milestone | The core contribution loop (add → find on map) had priority; reviews depend on it |
| Multiple photos per craft | **Deferred** | One photo was enough to validate the flow; photo storage had to be solved first (§4) |
| Report content + moderation UI | **Deferred** | The Django admin covers moderation for now |
| Exact address of a maker | **Dropped** | Privacy (NFR-06): only the approximate location is stored |

## 4. Design changes and reasoning

| Change | Reasoning |
| --- | --- |
| **Photos stored in PostgreSQL** (`DatabaseStorage`, `crafts/storage.py`) instead of the local disk | Render's free tier has no persistent disk: uploaded photos disappeared after every deploy (404 on `/media/`). The database is the only persistent store on the free tier. |
| **Parts** as a separate entity (Craft 1 — * Part, each with materials) | A single "materials" field could not describe e.g. a walnut body with mother-of-pearl inlay (instructor feedback). |
| **Category catalog** as a relational table with suggestions that need approval | Free-text categories led to duplicates and spam. |
| **Tags** as reusable entities (many-to-many) | The same tag can be shared by many crafts and searched. |
| **Location chosen by clicking the map** and rounded to 2 decimals | Easier than typing coordinates and enforces privacy at storage time. |
| UML diagrams of the **implemented** system (class, sequence for adding a craft, category state machine) | Keep the design documents consistent with the code: [docs/diagrams](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/tree/main/docs/diagrams), PR [#25](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/25). |

## 5. Test coverage

| Tested | How |
| --- | --- |
| Public listing, registration, login, logout / token revocation | Django API tests, `crafts/test_api.py` |
| Craft creation: authorised vs. anonymous, invalid coordinates, production / volume fields, tags | API tests |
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

## 7. Reflection: what the build taught me that the plan did not anticipate

- **Hosting constraints are requirements.** The plan assumed uploaded files stay on disk. The ephemeral filesystem was only discovered after deployment, when photos returned 404.
- **Real data breaks simple models.** A single "materials" field looked fine on paper but could not describe real crafts → parts.
- **Open questions must be closed early.** Category approval, location meaning and ratings were "decide later" questions in Milestone 1; each one changed the data model when it was answered.
- **Privacy is easiest at storage time.** Rounding the coordinates before saving was simpler and safer than hiding them at display time.
- **Deploy early.** Map tiles and marker icons broke only in production; deploying earlier would have found these issues sooner.

## 8. Plan to the final milestone

| Week | Work |
| --- | --- |
| 1 | Fix presentation feedback; multiple photos per craft |
| 2 | Ratings and comments |
| 3 | Report content + moderator view in the app |
| 4 | Frontend and end-to-end tests for add / list / search |
| 5 | Move photos to object storage, final deployment, final report |

## 9. AI usage summary for this period

| Tool | Task | Reliance | Validation |
| --- | --- | --- | --- |
| Claude Code | Deployment setup (Docker, Render, PostgreSQL settings), OpenAPI docs, demo seed command | High (generated code) | Ran tests and the production config locally, checked endpoints, deployed |
| Claude Code | Photo storage fix, detail page, parts feature, UML diagrams | High | Tests added and run; checked in the live system |
| Claude Code | Drafting the MVP report and this review | Medium | Checked each claim against the code, tests and commits |

All AI output was reviewed, run and tested before merging. Details: [AI_USAGE.md](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/AI_USAGE.md).
