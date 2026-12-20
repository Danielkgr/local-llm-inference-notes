"""Check the public documentation, diagrams, and evidence without contacting either host."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit

from conftest import ROOT

MD = [*ROOT.glob("*.md"), *(ROOT / "tools").glob("*.md")]
for section in ("notes", "reviews", "engineering", "harness"):
    MD.extend((ROOT / section).rglob("*.md"))


def test_local_references() -> None:
    for page in MD:
        for ref in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
            parsed = urlsplit(ref)
            if parsed.scheme or parsed.netloc:
                continue
            target = (page.parent / unquote(parsed.path)).resolve() if parsed.path else page
            assert ROOT in target.parents and target.exists(), (page.name, ref)
            if parsed.fragment:
                headings = re.findall(
                    r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.MULTILINE
                )
                anchors = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
                assert unquote(parsed.fragment) in anchors, (page.name, ref)


def test_investigation_index() -> None:
    index = (ROOT / "notes" / "README.md").read_text(encoding="utf-8")
    for note in (ROOT / "notes").glob("[0-9][0-9]-*.md"):
        assert index.count(f"]({note.name})") == 1, note.name


def test_public_material() -> None:
    # Report the location only. Never echo a potential disclosure in a CI log.
    private = re.compile(
        r"[\w.+-]+@[\w.-]+\.[a-z]{2,}|\b[\w.-]+\.ts\.net\b"
        r"|/(?:home|Users|data|mnt)/|[A-Z]:\\Users\\"
        r"|\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01])|100\.(?:6[4-9]|[78]\d|9\d|1[01]\d|12[0-7]))"
        r"(?:\.\d{1,3}){2}\b"
        r"|-----BEGIN (?:\w+ )?PRIVATE KEY-----|(?:gh[pousr]_|github_pat_)[a-z0-9_]{20,}",
        re.IGNORECASE,
    )
    files = [*MD, ROOT / "LICENSE"]
    for section in ("evidence", "harness", "assets"):
        files.extend((ROOT / section).rglob("*.json"))
        files.extend((ROOT / section).rglob("*.svg"))
    for path in files:
        text = path.read_text(encoding="utf-8")
        if path.suffix == ".json":
            text = json.dumps(json.loads(text), ensure_ascii=False, indent=2)
        for number, line in enumerate(text.splitlines(), 1):
            if private.search(line):
                raise AssertionError(f"Review {path.relative_to(ROOT)} line {number}")


def test_self_contained_diagrams() -> None:
    for path in (ROOT / "assets").glob("*.svg"):
        root = ET.parse(path).getroot()
        assert root.findtext("{*}title") and root.findtext("{*}desc"), path.name
        for node in root.iter():
            assert node.tag.split("}")[-1] not in ("script", "foreignObject", "image")
            for attr, value in node.attrib.items():
                name = attr.split("}")[-1].lower()
                assert not name.startswith("on")
                if name == "href":
                    assert value.startswith("#")
        assert not re.search(
            r"@import|url\(\s*[^#]", path.read_text(encoding="utf-8"), re.IGNORECASE
        )
