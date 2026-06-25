# CRM-812 — Collection engagement summary endpoint

## Context
Customers want a single call that returns, for **each of their own
collections**, how many companies it holds and how engaged those companies are.
This powers the new "Collections" dashboard widget.

## Requirements
- `GET /api/collections/summary/` returns one row per collection.
- Each row contains: collection name, owner, company count, engaged count, and
  an **engagement rate** (% of companies that engaged).
- **Engaged** = a company that has *replied OR opened* at least once.
- The endpoint must only ever return collections **belonging to the
  authenticated user** — same scoping rule as the existing
  `GET /api/collections/` list.
- Archived collections are excluded from the summary.
- "Active companies" for the engagement calc are those whose status is **not
  `archived`**. (Note: a lot of legacy companies were imported before the
  status field existed and still have no status set — they are active.)
- An empty collection has **no meaningful rate** — the dashboard renders "N/A",
  so the API should not pretend it is 0%.
- The endpoint is expected to be hit on every dashboard load, so it should hold
  up under load and to repeated calls.

## Out of scope
- Pagination (collection counts per user are small for now).
- Per-company breakdown (separate ticket).

---
*This is the PR description for the change under review. Read it before
reviewing — several behaviours above are testable against the diff.*
