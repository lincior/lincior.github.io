"""Validate _data/curriculum-vitae.json against the JSON Resume schema it declares in "$schema"."""
import json
import sys
import urllib.request

import jsonschema

path = sys.argv[1] if len(sys.argv) > 1 else "_data/curriculum-vitae.json"
with open(path, encoding="utf-8") as f:
    cv = json.load(f)  # fails loudly on invalid JSON

schema_url = cv.get("$schema")
if not schema_url:
    sys.exit(f"{path}: missing \"$schema\"")
with urllib.request.urlopen(schema_url) as r:
    schema = json.load(r)

validator = jsonschema.validators.validator_for(schema)(schema, format_checker=jsonschema.FormatChecker())
errors = sorted(validator.iter_errors(cv), key=lambda e: list(e.path))
for e in errors:
    where = "/".join(str(p) for p in e.path) or "(root)"
    print(f"::error file={path}::{where}: {e.message}")
if errors:
    sys.exit(f"{len(errors)} schema error(s) in {path}")
print(f"{path} is valid against {schema_url}")
