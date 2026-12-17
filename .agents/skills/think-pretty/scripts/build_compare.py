"""Compile one static baseline and a small JSON list of differences into one HTML."""
import argparse
import json
from collections import Counter
from html import escape
from html.parser import HTMLParser
from pathlib import Path


class Regions(HTMLParser):
    def __init__(self):
        super().__init__()
        self.names = Counter()

    def handle_starttag(self, tag, attrs):
        part = dict(attrs).get("data-part")
        if part:
            self.names[part] += 1


def read_text(path):
    return path.read_text(encoding="utf-8")


def compile_page(baseline_path, manifest_path):
    baseline = read_text(baseline_path)
    manifest = json.loads(read_text(manifest_path))
    if not isinstance(manifest, dict) or not isinstance(manifest.get("title"), str):
        raise ValueError("方案清单需要 title")
    options = manifest.get("options")
    if not isinstance(options, list) or len(options) < 2:
        raise ValueError("options 需要包含至少两项，现状也算一项")
    regions = Regions()
    regions.feed(baseline)
    prepared = []
    for option in options:
        if not isinstance(option, dict) or not isinstance(option.get("name"), str) or not option["name"].strip():
            raise ValueError("每个方案需要 name")
        parts = option.get("parts", {})
        if not isinstance(parts, dict):
            raise ValueError("parts 应是从区域名到 HTML 片段文件的映射")
        replacements = {}
        for name, filename in parts.items():
            if regions.names[name] != 1:
                raise ValueError(f"{option['name']} 的区域 {name!r} 必须在骨架中出现一次")
            replacements[name] = read_text(manifest_path.parent / filename)
        prepared.append({"name": option["name"], "note": option.get("note", ""),
                         "css": option.get("css", ""), "parts": replacements})
    payload = {"base": baseline, "options": prepared, "question": manifest.get("question", "")}
    for field, default in (("width", 1024), ("height", 650)):
        value = manifest.get(field, default)
        if type(value) is not int or value <= 0:
            raise ValueError(f"{field} 需要是正整数")
        payload[field] = value
    viewer = read_text(Path(__file__).resolve().parents[1] / "assets" / "viewer.html")
    # Prevent HTML inside the payload from terminating the outer JSON element.
    data = json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c")
    before, after = viewer.split("{{PAYLOAD}}")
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
            raise ValueError("输出文件与输入文件应使用不同路径")
        page = compile_page(args.baseline, args.manifest)
        args.output.write_text(page, encoding="utf-8")
    except (OSError, ValueError, TypeError) as error:
        parser.exit(2, f"生成失败：{error}\n")


if __name__ == "__main__":
    main()
