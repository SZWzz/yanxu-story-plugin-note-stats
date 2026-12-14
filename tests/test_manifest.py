import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_manifest_is_headless_official_and_read_only():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["id"] == "note_stats"
    assert manifest["publisher"] == "Yanxu Story"
    assert manifest["marketplace"]["official"] is True
    assert "ui:pages" not in manifest["permissions"]
    assert "notes:read" in manifest["permissions"]
    assert "pages" not in manifest.get("contributes", {})
    tools = manifest["contributes"]["tools"]
    assert {tool["name"] for tool in tools} == {"count_words", "story_overview", "manuscript_health"}
    assert all(tool["access"] == "read" for tool in tools)
