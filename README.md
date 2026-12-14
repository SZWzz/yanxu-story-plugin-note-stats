# Note Statistics — a Yanxu Story plugin

Headless note metrics for [Yanxu Story](https://github.com/SZWzz/yanxu-story). This
plugin deliberately registers **no page**; it is an API, a save-hook summary, and two
read-only Agent tools.

- HTTP: `GET /api/plugins/note_stats/calculate?content=...`
- Save hook: logs a one-line summary on every save; never edits the note.
- Agent tools:
  - `count_words` — words, sentences, characters, reading time;
  - `story_overview` — current project's entity/chapter counts via `story.snapshot`.

Permissions: `log`, `agent:tools`, `story:read`. No network, no note writes.

## Install

Download a released `.yxplugin`, then **Settings → Plugins → Install plugin**. Review
the fingerprint and permissions before trusting the publisher.

## Develop

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
pytest
ruff check .
```

Layout: `manifest.json` at the repository root, plugin code in `plugin/`.

## Build and sign

```bash
python scripts/pack_plugin.py keygen --out keys/publisher.json
python scripts/pack_plugin.py pack . --key keys/publisher.json \
  --out dist/note_stats-1.0.0.yxplugin
python scripts/pack_plugin.py inspect dist/note_stats-1.0.0.yxplugin
```

The private key is never committed; release CI reads `PLUGIN_SIGNING_KEY`.

## Roadmap

Evolve from raw counts to **Manuscript Health**: project/chapter diagnostics, pacing,
long-paragraph and repetition detection, actionable issues with locations. Read-only
first; no page.

## License

MIT. The Yanxu Story application itself is separately licensed.
