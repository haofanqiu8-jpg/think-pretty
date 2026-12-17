"""Compile one static baseline and a small JSON list of differences into one HTML."""
import argparse
import json
import re
from collections import Counter
from html import escape
from html.parser import HTMLParser
from pathlib import Path


class Regions(HTMLParser):
    def __init__(self):
        super().__init__()
        self.names = Counter()
        self.lang = ""
        self.direction = ""

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "html":
            self.lang = attributes.get("lang") or ""
            self.direction = attributes.get("dir") or ""
        part = attributes.get("data-part")
        if part:
            self.names[part] += 1


def read_text(path):
    return path.read_text(encoding="utf-8")


def viewer_settings(manifest, regions):
    lang = manifest.get("lang", regions.lang or "en")
    if not isinstance(lang, str) or not re.fullmatch(r"[A-Za-z]{1,8}(?:-[A-Za-z0-9]{1,8})*", lang):
        raise ValueError("Use a language tag such as en, zh-CN or ar for lang")
    inherited = regions.direction.lower() if lang.lower() == regions.lang.lower() else ""
    direction = manifest.get("dir", inherited if inherited in ("ltr", "rtl") else "auto")
    if direction not in ("auto", "ltr", "rtl"):
        raise ValueError("dir must be auto, ltr or rtl")
    labels = manifest.get("labels", {})
    if not isinstance(labels, dict) or any(
        key not in ("group", "compare", "actualSize") or not isinstance(value, str) or not value.strip()
        for key, value in labels.items()
    ):
        raise ValueError("labels accepts non-empty strings for group, compare and actualSize")
    return lang, direction, labels


def compile_page(baseline_path, manifest_path):
    baseline = read_text(baseline_path)
    manifest = json.loads(read_text(manifest_path))
    if not isinstance(manifest, dict) or not isinstance(manifest.get("title"), str):
        raise ValueError("The manifest requires a title")
    options = manifest.get("options")
    if not isinstance(options, list) or len(options) < 2:
        raise ValueError("Provide at least two options. The current design can be one of them.")
    regions = Regions()
    regions.feed(baseline)
    lang, direction, labels = viewer_settings(manifest, regions)
    prepared = []
    for option in options:
        if not isinstance(option, dict) or not isinstance(option.get("name"), str) or not option["name"].strip():
            raise ValueError("Each option requires a name")
        parts = option.get("parts", {})
        if not isinstance(parts, dict):
            raise ValueError("parts must map region names to HTML fragment paths")
        replacements = {}
        for name, filename in parts.items():
            if regions.names[name] != 1:
                raise ValueError(f"Region {name!r} for {option['name']} must appear exactly once in the baseline")
            replacements[name] = read_text(manifest_path.parent / filename)
        prepared.append({"name": option["name"], "note": option.get("note", ""),
                         "css": option.get("css", ""), "parts": replacements})
    payload = {"base": baseline, "options": prepared, "question": manifest.get("question", ""), "labels": labels}
    for field, default in (("width", 1024), ("height", 650)):
        value = manifest.get(field, default)
        if type(value) is not int or value <= 0:
            raise ValueError(f"{field} must be a positive integer")
        payload[field] = value
    viewer = read_text(Path(__file__).resolve().parents[1] / "assets" / "viewer.html")
    # Prevent HTML inside the payload from terminating the outer JSON element.
    data = json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c")
    before, after = viewer.split("{{PAYLOAD}}")
    before = before.replace("{{LANG}}", lang).replace("{{DIR}}", direction)
    title = escape(manifest["title"])
    return before.replace("{{TITLE}}", title) + data + after.replace("{{TITLE}}", title)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.output.resolve() in {args.baseline.resolve(), args.manifest.resolve()}:
            raise ValueError("Choose an output path different from both input paths")
        page = compile_page(args.baseline, args.manifest)
        args.output.write_text(page, encoding="utf-8")
    except (OSError, ValueError, TypeError) as error:
        parser.exit(2, f"Could not build the comparison. {error}\n")


if __name__ == "__main__":
    main()
