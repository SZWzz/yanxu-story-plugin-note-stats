import io
import json
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import pack_plugin  # noqa: E402


def test_keygen_pack_and_verify_round_trip(tmp_path):
    key = tmp_path / "key.json"
    pack_plugin.keygen(key)
    assert key.stat().st_mode & 0o777 == 0o600
    fingerprint = json.loads(key.read_text(encoding="utf-8"))["fingerprint"]

    out = pack_plugin.pack(ROOT, key, tmp_path / "note_stats.yxplugin")
    verified = pack_plugin.verify_package(out.read_bytes())

    assert verified["manifest"]["id"] == "note_stats"
    assert verified["fingerprint"] == fingerprint
    assert "plugin/main.py" in verified["files"]
    assert "manifest.json" not in verified["files"]
    assert "tests/test_pack.py" not in verified["files"]
    assert "README.md" in verified["files"]


def test_tampered_package_is_rejected(tmp_path):
    key = tmp_path / "key.json"
    pack_plugin.keygen(key)
    out = pack_plugin.pack(ROOT, key, tmp_path / "pkg.yxplugin")

    with zipfile.ZipFile(io.BytesIO(out.read_bytes())) as source:
        entries = {info.filename: source.read(info) for info in source.infolist()}
    entries["plugin/main.py"] += b"\n# tampered\n"
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name, content in entries.items():
            archive.writestr(name, content)

    with pytest.raises(pack_plugin.PackageError):
        pack_plugin.verify_package(buffer.getvalue())
