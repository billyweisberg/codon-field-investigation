"""Only local integrity checks, including when external snapshots are absent."""

import csv
import hashlib
import tempfile
import unittest
from pathlib import Path

from src.codon_field_investigation.verify_sources import ROOT, check_file


def read_table(name):
    with (ROOT / "references" / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


class InventoryTests(unittest.TestCase):
    def test_inventory_shape(self):
        entries = read_table("files.tsv")
        paths = {row["path"] for row in entries}
        self.assertEqual(len(entries), len(paths))
        self.assertEqual(sum(p.startswith("upstream/codon-torus-syntax/") for p in paths), 215)
        self.assertEqual(sum(p.startswith("references/local/winter/") for p in paths), 4)
        self.assertEqual(len(paths), 219)
        for row in entries:
            self.assertNotIn("..", Path(row["path"]).parts)
            self.assertRegex(row["sha256"], r"^[a-f0-9]{64}$")
            self.assertGreater(int(row["bytes"]), 0)

    def test_paper_iii_cache_comparison(self):
        prefix = "upstream/codon-torus-syntax/cds_cache/"
        cache = {
            row["path"].removeprefix(prefix) for row in read_table("files.tsv")
            if row["path"].startswith(prefix) and row["path"].endswith(".fna.gz")
            and "/" not in row["path"].removeprefix(prefix)
        }
        rows = read_table("paper_iii_inputs.tsv")
        expected = {row["filename_in_both_results"] for row in rows}
        self.assertEqual(len(rows), 100)
        self.assertEqual(len(expected), 100)
        self.assertEqual(sum(row["catalog_accession_base"] == "None" for row in rows), 46)
        self.assertEqual(expected - cache, {"GCF_965601325.2_fSalSal1_cds_from_genomic.fna.gz"})
        self.assertEqual(cache - expected, {"GCF_009858895.2_ASM985889v3_cds_from_genomic.fna.gz"})
        for row in rows:
            present = row["filename_in_both_results"] in cache
            self.assertEqual(row["cache_filename_match"], "yes" if present else "no")

    def test_zenodo_matches_reference_existing_files(self):
        sizes = {r["path"]: r["bytes"] for r in read_table("files.tsv")}
        records = read_table("zenodo_files.tsv")
        self.assertEqual(len(records), 88)
        matches = [r for r in records if r["comparison"] == "match"]
        self.assertEqual(len(matches), 75)
        for row in matches:
            path, _, member = row["upstream_path_or_zip_member"].partition("!")
            local = "upstream/codon-torus-syntax/" + path
            self.assertIn(local, sizes)
            if member:
                self.assertEqual(member, row["file"])
            else:
                self.assertEqual(sizes[local], row["bytes"])

    def test_detect_missing_truncated_or_changed_source(self):
        digest = hashlib.sha256(b"abc").hexdigest()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample"
            self.assertIsNotNone(check_file(path, 3, digest))
            path.write_bytes(b"abc")
            self.assertIsNone(check_file(path, 3, digest))
            path.write_bytes(b"ab")
            self.assertEqual(check_file(path, 3, digest), "size mismatch")
            path.write_bytes(b"abd")
            self.assertEqual(check_file(path, 3, digest), "SHA-256 mismatch")
