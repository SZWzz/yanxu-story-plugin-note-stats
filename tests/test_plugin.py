from types import SimpleNamespace

from conftest import load_plugin
from fastapi import FastAPI
from fastapi.testclient import TestClient


def _plugin():
    plugin = load_plugin().Plugin()
    plugin.host = SimpleNamespace(call=lambda name, args: {
        "project_id": "novel",
        "entities": [{"id": "e1"}],
        "chapters": [{"id": "c1"}, {"id": "c2"}],
    })
    return plugin


def test_calculate_stats_counts_text_tasks_and_reading_time():
    stats = _plugin().calculate_stats("# 第一章\n\nHello world.\n\n- [ ] write\n- [x] done\n")

    assert stats["words"] > 0
    assert stats["lines"] == 7
    assert stats["tasks"]["completed"] == 1
    assert stats["tasks"]["total"] == 2
    assert stats["tasks"]["pending"] == 1
    assert stats["reading_time_minutes"] >= 1


def test_count_words_tool_returns_a_compact_metric_set():
    result = _plugin().count_words({"text": "hello world. 这是第二句。"})

    assert result["words"] == 3
    assert result["sentences"] == 1
    assert result["characters"] == 17
    assert result["reading_minutes"] == 1


def test_story_overview_comes_from_the_host():
    assert _plugin().story_overview({}) == {"project_id": "novel", "entities": 1, "chapters": 2}


def test_calculate_route_is_the_only_http_surface():
    app = FastAPI()
    app.include_router(_plugin().get_routes())
    response = TestClient(app).get("/calculate", params={"content": "hello world"})

    assert response.status_code == 200
    assert response.json()["stats"]["words"] == 2


def test_manuscript_health_finds_long_paragraphs_and_dialogue(tmp_path):
    notes = tmp_path / "notes"
    notes.mkdir()
    (notes / "chapter.md").write_text(
        "# Chapter\n\n" + "字" * 260 + "\n\n“对白。”\n",
        encoding="utf-8",
    )
    plugin = _plugin()
    plugin.notes_dir = notes

    result = plugin.manuscript_health({"limit": 5})

    assert result["summary"]["notes"] == 1
    assert result["issues"][0]["code"] == "long_paragraph"
    assert result["issues"][0]["path"] == "chapter.md"
    assert result["chapters"][0]["dialogue_ratio"] > 0
