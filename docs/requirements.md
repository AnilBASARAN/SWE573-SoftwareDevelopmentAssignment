# Requirements (v0.1)

These are my initial requirements for the Local Craft Discovery Guide. I may update them after getting feedback from potential users.

## Functional Requirements

| ID | Requirement |
| --- | --- |
| FR-01 | Visitors can browse craft entries without logging in. |
| FR-02 | Visitors can search crafts by name, category, or tag. |
| FR-03 | Users can register and log in. |
| FR-04 | Logged-in users can add a craft with a name, description, and location. |
| FR-05 | Users can upload at least one photo of a craft. |
| FR-06 | Users can enter materials and how the craft is made. |
| FR-07 | Users can optionally add measurements such as weight (grams) and volume (liters). |
| FR-08 | Users can select an existing category or suggest a new one. |
| FR-09 | Users can add tags to their craft entries. |
| FR-10 | Visitors can see the approximate location of a craft on a map. |
| FR-11 | Users can edit or delete their own craft entries. |

## Non-Functional Requirements

| ID | Requirement |
| --- | --- |
| NFR-01 | The website should work on desktop and mobile browsers. |
| NFR-02 | Passwords must not be stored as plain text. |
| NFR-03 | Only the owner of a craft entry should be able to edit or delete it. |
| NFR-04 | The application should validate required fields and measurements. |
| NFR-05 | The interface should be simple enough for first-time visitors to use. |
| NFR-06 | Exact private addresses should not be displayed automatically. |

## Questions to Decide Later

- Do we need to approve new categories before they appear?
- Should a craft location represent the maker's workshop or the region where the craft is traditionally made?
- Should ratings and comments be part of the first release or added later?

These requirements are a starting point, not the final list.

## Changelog

### v0.2 — Milestone 2 (MVP), 30.11.2026

| Change | Reason |
| --- | --- |
| FR-02: search covers name, category, location, materials **and tags**; added a "my crafts" filter | Tags were added in the MVP (FR-09), so they became searchable; users asked to find their own entries quickly |
| FR-05: clarified to **one** photo per craft (max 5 MB) | Single photo was enough for the MVP; multiple photos moved to the final milestone |
| FR-08: answered the open question — **new categories need admin approval** before they can be selected | Prevents duplicates and spam in the category list |
| FR-10: location is chosen by clicking the map and **rounded to 2 decimals (~1 km)** | Supports NFR-06 (privacy) and is easier than typing coordinates |
| NFR-02: passwords are hashed by Django (PBKDF2); tokens are revoked on logout | Implemented security decision |
| Ratings and comments remain **deferred** to after the MVP | Answers the open question; core contribution workflow had priority |
| Database: SQLite locally, **PostgreSQL in deployment** | Matches the project scope's success criterion while keeping local setup simple |

### v0.3 — after the MVP submission (30.11.2026)

| ID | Requirement | Reason |
| --- | --- | --- |
| FR-12 | Users can optionally list the **parts** of a craft, each with its own materials (e.g. a walnut body with mother-of-pearl inlay). | Instructor feedback: many crafts combine parts made of different materials, which a single "materials" field cannot describe. |

### v0.4 — after the MVP presentation (05.12.2026)

| ID | Change | Reason |
| --- | --- | --- |
| FR-12 | Each part can also have an optional **weight (grams)** and **volume (litres)** for its materials. | Feedback at the MVP presentation: the materials of each part should carry their own measurements, optionally. |
| FR-02 | Search also covers the description and the parts of a craft; it ignores Turkish letter case and accents ("iznik" finds "İznik"), and all words of the query must match. A separate **material filter** checks the craft's materials and its parts' materials. | Live testing showed that "iznik" did not find "İznik"; searching by material was requested after the presentation. |
