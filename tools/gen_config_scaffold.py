#!/usr/bin/env python3
"""Scaffold generator for the web UI configuration reference.

Parses src/webservice.cpp for every <input>/<select> field emitted inside each
handle_*() function, and src/main.cpp's defaultConfig() for the factory default
assigned to each Configuration struct member. Emits one Markdown scaffold file
per handler under docs/reference/_scaffold/ with a table per field: name, HTML
type, min/max/maxlength attribute (if present), and the default value found in
defaultConfig(), if any.

This is a coverage tool, not a doc generator: descriptions and "when to change"
guidance are written by hand into docs/reference/*.md afterward. Re-run this
after any change to webservice.cpp's form fields and diff the field list
against the committed reference pages to catch fields that were added,
renamed, or removed without a matching documentation update.

Usage:
    python tools/gen_config_scaffold.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEBSERVICE_CPP = ROOT / "src" / "webservice.cpp"
MAIN_CPP = ROOT / "src" / "main.cpp"
OUT_DIR = ROOT / "docs" / "reference" / "_scaffold"

HANDLER_RE = re.compile(r"^void (handle_\w+)\(", re.MULTILINE)

# Matches name="..." plus, on the same literal, optional type/min/max/maxlength.
# webservice.cpp builds HTML as C string literals like:
#   "<input min=\"1024\" max=\"65535\" name=\"Port\" type=\"number\" value=\"...\" />"
ATTR_RE = re.compile(
    r'name=\\"(?P<name>[A-Za-z0-9_]+)\\"'
    r'(?P<rest>(?:\s+[a-zA-Z-]+=\\"[^"]*\\")*)'
)
SUBATTR_RE = re.compile(r'([a-zA-Z-]+)=\\"([^"]*)\\"')
# The same attributes can appear *before* name= in the source (attribute order
# varies), so also capture the whole tag and re-scan it.
TAG_RE = re.compile(r'<(input|select)\b[^>]*name=\\"[A-Za-z0-9_]+\\"[^>]*>')


def find_handlers(text: str) -> list[tuple[str, int, int]]:
    matches = list(HANDLER_RE.finditer(text))
    spans = []
    for i, m in enumerate(matches):
        start = m.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        spans.append((m.group(1), start, end))
    return spans


def extract_fields(chunk: str) -> list[dict]:
    fields: list[dict] = []
    seen_per_type: dict[str, set[str]] = {}
    for tag_match in TAG_RE.finditer(chunk):
        tag = tag_match.group(0)
        tag_type = tag_match.group(1)
        attrs = dict(SUBATTR_RE.findall(tag))
        name = attrs.get("name")
        if not name:
            continue
        seen = seen_per_type.setdefault(tag_type, set())
        # Same field name can legitimately repeat within one handler (e.g. a
        # field rendered once per loop iteration for a fixed-size array like
        # sensor[] or path[]) -- keep first occurrence's attributes only.
        key = (name, attrs.get("type", tag_type))
        if key in seen:
            continue
        seen.add(key)
        fields.append(
            {
                "name": name,
                "tag": tag_type,
                "type": attrs.get("type", "select" if tag_type == "select" else ""),
                "min": attrs.get("min", ""),
                "max": attrs.get("max", ""),
                "maxlength": attrs.get("maxlength", ""),
            }
        )
    return fields


DEFAULT_ASSIGN_RE = re.compile(
    r"config\.([A-Za-z0-9_\[\]]+)\s*=\s*([^;]+);"
)
DEFAULT_SPRINTF_RE = re.compile(
    r'sprintf\(config\.([A-Za-z0-9_\[\]]+),\s*"([^"]*)"'
)


def parse_defaults(main_cpp_text: str) -> dict[str, str]:
    m = re.search(r"void defaultConfig\(\)\s*\{", main_cpp_text)
    if not m:
        return {}
    start = m.end()
    depth = 1
    i = start
    while depth > 0 and i < len(main_cpp_text):
        if main_cpp_text[i] == "{":
            depth += 1
        elif main_cpp_text[i] == "}":
            depth -= 1
        i += 1
    body = main_cpp_text[start:i]

    defaults: dict[str, str] = {}
    for match in DEFAULT_ASSIGN_RE.finditer(body):
        defaults.setdefault(match.group(1), match.group(2).strip())
    for match in DEFAULT_SPRINTF_RE.finditer(body):
        defaults.setdefault(match.group(1), f'"{match.group(2)}"')
    return defaults


def to_markdown(handler: str, fields: list[dict], defaults: dict[str, str]) -> str:
    lines = [f"# Scaffold: `{handler}`", "", f"{len(fields)} distinct field(s) found.", ""]
    lines.append("| Field name | Tag | Type | Min | Max | Maxlength | Nearby default (best-effort) |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- |")
    for f in fields:
        guess = ""
        for key, val in defaults.items():
            if key.lower().endswith(f["name"].lower()) or f["name"].lower() in key.lower():
                guess = f"`{key}` = `{val}`"
                break
        lines.append(
            f"| `{f['name']}` | {f['tag']} | {f['type']} | {f['min']} | {f['max']} | "
            f"{f['maxlength']} | {guess} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    webservice_text = WEBSERVICE_CPP.read_text(encoding="utf-8")
    main_text = MAIN_CPP.read_text(encoding="utf-8")

    defaults = parse_defaults(main_text)
    handlers = find_handlers(webservice_text)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    total_fields = 0
    total_distinct_names = set()
    for handler, start, end in handlers:
        chunk = webservice_text[start:end]
        fields = extract_fields(chunk)
        if not fields:
            continue
        total_fields += len(fields)
        total_distinct_names.update(f["name"] for f in fields)
        out_path = OUT_DIR / f"{handler}.md"
        out_path.write_text(to_markdown(handler, fields, defaults), encoding="utf-8")
        print(f"{handler}: {len(fields)} field(s) -> {out_path.relative_to(ROOT)}")

    print()
    print(f"Total form fields across all handlers: {total_fields}")
    print(f"Distinct field names (names repeat across pages, e.g. 'Enable'): {len(total_distinct_names)}")


if __name__ == "__main__":
    main()
