#!/usr/bin/env python3
"""Build index.json (entries newest first, plus status) for the future MCP server."""
import json, pathlib
import yaml

root = pathlib.Path(__file__).resolve().parent.parent
entries = [yaml.safe_load(p.read_text()) for p in sorted(root.glob("entries/**/*.yaml"))]
entries.sort(key=lambda e: (e["published_at"] or e["collected_at"], e["id"]), reverse=True)
status = [yaml.safe_load(p.read_text()) for p in sorted(root.glob("status/*.yaml"))]
(root / "index.json").write_text(
    json.dumps({"entries": entries, "status": status}, ensure_ascii=False, indent=2) + "\n")
print(f"index.json: {len(entries)} entries, {len(status)} status")
