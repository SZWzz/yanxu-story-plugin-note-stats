# Changelog

## 1.1.1 — 2026-12-14

- Fix: take the read-only project notes path from `setup(ctx)` for `manuscript_health`.

## 1.1.0 — 2026-12-14

- `manuscript_health` Agent tool: scans the current project's notes for long
  paragraphs, dialogue ratio and task completion.
- Requests `notes:read` (read-only project mount); still no page, no writes.
- Keeps `count_words`, `story_overview` and `/calculate`.

## 1.0.0 — 2026-12-14

- Initial standalone release.
