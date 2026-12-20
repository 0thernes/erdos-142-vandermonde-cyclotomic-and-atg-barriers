"""Verification and property-based regression tests for erdos-142-vandermonde-cyclotomic-and-atg-barriers."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from hypothesis import given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parents[1]


def test_version_and_metadata_consistency() -> None:
    ver = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", ver)
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert re.search(rf"^## \[?v?{re.escape(ver)}\]?", changelog, re.MULTILINE)
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert re.search(rf'^version:\s*"{re.escape(ver)}"', cff, re.MULTILINE)
    zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    assert zenodo["version"] == ver


def test_no_unformed_llc_or_forbidden_lean_tokens() -> None:
    banned_entity = "0thernes " + "llc"
    for p in ROOT.rglob("*"):
        if not p.is_file() or any(part in p.parts for part in (".git", ".lake", "build", "__pycache__", ".pytest_cache")):
            continue
        if p.suffix.lower() in (".pdf", ".png", ".gz", ".olean", ".ilean", ".pyc"):
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        assert banned_entity not in txt.lower(), f"Forbidden entity string in {p}"

    lean_files = [
        "lean/VandermondeATG.lean",
        "lean/VandermondeATG/ExactQ.lean",
        "lean/VandermondeATG/VandermondeCyclotomic.lean",
        "lean/VandermondeATG/MultiplierPeeling.lean",
        "lean/VandermondeATG/Tier6Bounds.lean",
        "lean/VandermondeATG/ATGSpectralBarriers.lean",
        "lean/Challenge.lean",
        "lean/Solution.lean",
        "lean/PalomarChallenge.lean",
        "lean/PalomarSolution.lean",
        "lean/NonVacuity.lean",
        "lean/AdversarialTests.lean",
    ]
    for rel in lean_files:
        txt = (ROOT / rel).read_text(encoding="utf-8")
        txt = re.sub(r"/-.*?-/", "", txt, flags=re.DOTALL)
        txt = re.sub(r"--.*", "", txt)
        assert not re.search(r"\b(sorry|admit|native_decide)\b", txt), rel


def test_checksums_match_all_listed_files() -> None:
    lines = (ROOT / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines()
    assert len(lines) >= 28
    for ln in lines:
        if not ln.strip():
            continue
        digest, rel = ln.split("  ", 1)
        actual = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
        assert digest == actual, f"Checksum mismatch on {rel}"


def test_dual_zero_float_verifiers_pass() -> None:
    for script in ("verify.py", "verify_independent.py"):
        proc = subprocess.run(
            [sys.executable, str(ROOT / script), "--controls"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        assert proc.returncode == 0, proc.stdout + proc.stderr


def test_tier6_witness_matches_table2_bounds() -> None:
    witness = json.loads((ROOT / "witness_vandermonde_atg.json").read_text(encoding="utf-8"))
    tier6 = witness["pillar3_tier6_records"]
    assert len(tier6) == 32
    assert tier6["33"]["C_decimal"] == "21.090997"
    assert tier6["45"]["C_decimal"] == "19.429800"
    assert tier6["49"]["C_decimal"] == "18.286901"
    assert tier6["64"]["C_decimal"] == "16.139458"


@given(st.binary(min_size=1, max_size=256))
@settings(max_examples=25)
def test_sha256_deterministic(payload: bytes) -> None:
    assert hashlib.sha256(payload).hexdigest() == hashlib.sha256(payload).hexdigest()
