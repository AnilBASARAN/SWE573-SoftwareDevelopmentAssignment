# UML Diagrams (as implemented, 1 December 2026)

These diagrams describe the code on `main`, not a plan. Sources are Mermaid files (`.mmd`); `.svg` and `.png` are exports.

| Diagram | Shows | Code |
| --- | --- | --- |
| [Class diagram](class-diagram.png) | Entities, attributes, multiplicities and delete rules | `crafts/models.py`, `crafts/storage.py` |
| [Sequence: add a craft](sequence-add-craft.png) | The demo workflow: suggest a category, moderator approval, publish a craft with tags, parts and a photo, with the 401 / 400 / 201 outcomes | `crafts/views.py`, `crafts/serializers.py`, `frontend/src/App.tsx` |
| [State: category](state-category.png) | Life cycle of a category under moderation | `Category.approved`, `CategorySuggestionView`, `CategoryAdmin` |

## Notation notes
- **Class diagram:** `*--` composition (parts are deleted with their craft, `CASCADE`); plain associations with multiplicities; the dashed arrow is a dependency (the photo is stored through `DatabaseStorage` as a `StoredFile`). Delete rules from the code are shown on the associations (`PROTECT`, `SET_NULL`, `CASCADE`).
- **Sequence diagram:** open arrowheads are asynchronous `fetch()` calls from React; dashed arrows are responses. `alt` fragments show the alternatives (existing/new category; 401; 400; 201), `critical` marks the database transaction (`transaction.atomic`), `loop` the tags.
- **State diagram:** transitions are written as `event [guard] / action`. `Approved` cannot be left by deletion while crafts use it (`on_delete=PROTECT`).
