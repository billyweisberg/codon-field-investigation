"""Verify frozen source files without importing or executing upstream code."""

import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UPSTREAM = ROOT / "upstream/codon-torus-syntax"
PIN = "293afddb5a804978b8047803f861474545aae83d"


def check_file(path: Path, size: int, digest: str) -> str | None:
    if path.is_symlink() or not path.is_file():
        return "missing or not a regular file"
    if path.stat().st_size != size:
        return "size mismatch"
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
            return "SHA-256 mismatch"
    return None


def main() -> int:
    problems = []
    if (UPSTREAM / ".git").is_dir():
        def git(*args: str) -> str:
            return subprocess.check_output(
                ["git", "--no-optional-locks", "-C", str(UPSTREAM), *args], text=True
            ).strip()

        if git("rev-parse", "HEAD") != PIN:
            problems.append("Upstream HEAD differs from the recorded commit")
        if git("status", "--porcelain", "--untracked-files=all"):
            problems.append("Upstream working tree differs from HEAD")
    else:
        problems.append("Independent checkout missing. See upstream/README.md")

    count = 0
    with (ROOT / "references/files.tsv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            path = ROOT / row["path"]
            if not path.resolve().is_relative_to(ROOT):
                raise ValueError(f"Path outside project: {path}")
            issue = check_file(path, int(row["bytes"]), row["sha256"])
            if issue:
                problems.append(f"{row['path']}: {issue}")
            count += 1
    if count != 219:
        problems.append(f"Expected 219 inventory entries, found {count}")
    for problem in problems:
        print(problem)
    print(f"{count} file entries checked, {len(problems)} discrepancies")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
