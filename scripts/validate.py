#!/usr/bin/env python3
"""Validate entries and status files against their schemas; check duplicates."""
import json, pathlib, sys
import yaml
from jsonschema import Draft202012Validator

root = pathlib.Path(__file__).resolve().parent.parent
errors = []

def check(pattern, schema_name):
    schema = json.loads((root / "schema" / schema_name).read_text())
    validator = Draft202012Validator(schema)
    seen_ids, seen_urls, count = set(), set(), 0
    for path in sorted(root.glob(pattern)):
        doc = yaml.safe_load(path.read_text())
        count += 1
        for e in validator.iter_errors(doc):
            errors.append(f"{path.relative_to(root)}: {e.message}")
        if doc.get("id") in seen_ids:
            errors.append(f"{path.relative_to(root)}: duplicate id {doc.get('id')}")
        seen_ids.add(doc.get("id"))
        if "url" in doc:
            if doc.get("url") in seen_urls:
                errors.append(f"{path.relative_to(root)}: duplicate url {doc.get('url')}")
            seen_urls.add(doc.get("url"))
        if path.stem != doc.get("id"):
            errors.append(f"{path.relative_to(root)}: filename must match id")
    return count

n_entries = check("entries/**/*.yaml", "entry.schema.json")
n_status = check("status/*.yaml", "status.schema.json")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"OK: {n_entries} entries, {n_status} status")
