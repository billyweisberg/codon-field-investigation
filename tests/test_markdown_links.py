"""Check inline file links against the parent Git index, without walking local sources."""

import posixpath
import re
import subprocess
import unittest
from urllib.parse import unquote, urlsplit

from src.codon_field_investigation.verify_sources import ROOT

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
LINK = re.compile(r'\[[^\]]*\]\(\s*(<[^>]+>|[^\s()]+)(?:\s+"[^"]*")?\s*\)')


def broken_links(document, content, files):
    """Yield line numbers and destinations for missing relative files."""
    fence = None
    for number, line in enumerate(content.splitlines(), 1):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue
        line = re.sub(r"(`+).*?\1", "", line)
        for match in LINK.finditer(line):
            target = match[1].strip("<>")
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                continue
            path = posixpath.join(posixpath.dirname(document), unquote(url.path))
            if posixpath.normpath(path) not in files:
                yield number, target


class MarkdownLinkTests(unittest.TestCase):
    def check_links(self, text, expected):
        files = {"docs/note.md", "source table.tsv"}
        self.assertEqual(list(broken_links("docs/note.md", text, files)), expected)

    def test_relative_files(self):
        self.check_links('[here](./note.md#scope) [table](../source%20table.tsv "data")', [])
        self.check_links("[table](<../source table.tsv>)", [])

    def test_missing_files(self):
        self.check_links("Intro\n[broken](missing.md#part) [case](Note.md)",
                         [(2, "missing.md#part"), (2, "Note.md")])

    def test_external_and_fragment_only_links(self):
        self.check_links("[web](https://example.org) [mail](mailto:a@example.org) "
                         "[host](//example.org/doc) [section](#part)", [])

    def test_examples_and_link_after_fence(self):
        self.check_links("````md\n```\n[a](a.md)\n````\n~~~\n[b](b.md)\n~~~\n"
                         "`[c](c.md)` [d](d.md)", [(8, "d.md")])

    def test_repository_links(self):
        names = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
        files = {name for name in names.decode().split("\0") if name and (ROOT / name).is_file()}
        self.assertIn("README.md", files)
        errors = []
        for document in sorted(files):
            if document.lower().endswith(".md"):
                content = (ROOT / document).read_text(encoding="utf-8")
                for line, target in broken_links(document, content, files):
                    errors.append(f"{document}:{line}: {target}")
        self.assertFalse(errors, "\n".join(errors))
