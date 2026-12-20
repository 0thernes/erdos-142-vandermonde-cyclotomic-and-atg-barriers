"""Independent checks for the revised finite examples and replay procedure."""
import tarfile
from math import comb
from pathlib import Path

import pytest

from audit_lean import check_reports, targets
from verify import minimum_m

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("degree,offset,expected,threshold", [
    (16, 0, 7006, 54), (16, 1, 6946, 55),
    (32, 0, 46439762, 107), (32, 1, 43823002, 108),
])
def test_repeated_root_coefficients(degree, offset, expected, threshold):
    b = degree // 3 + offset
    # Coefficients of (1-z)^(D+1)(1+z)^b, differing by a global sign at even D.
    coefficients = [sum((-1)**i * comb(degree+1, i) * comb(b, j-i)
                        for i in range(j+1)) for j in range(degree+b+2)]
    assert sum(coefficients) == 0
    assert sum(map(abs, coefficients)) == 2 * expected
    assert 3 * degree + b + 1 == threshold <= 4 * degree
    source = (ROOT / "paper/main.tex").read_text("utf8")
    assert f"{degree} & {b} & {expected} & {threshold} &" in source


def test_tier6_integer_ceiling() -> None:
    for k in range(37, 64):
        for t in range(1, k - 32):
            m = minimum_m(k, 32, t)
            assert (m - 1) * (t + 1) < k - 32 <= m * (t + 1)
    # A float would round the odd numerator before the ceiling.
    assert minimum_m(32 + 2**54 + 1, 32, 1) == 2**53 + 1


def test_complete_reports():
    names = targets()
    lines = [f"'{name}' does not depend on any axioms" for name in names]
    lines[0] = f"'{names[0]}' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]"
    good = "\n".join(lines)
    check_reports(good, names)
    for bad in ("", "\n".join(lines[1:]), good + "\n" + lines[0],
                "\n".join(reversed(lines)), good.replace("Quot.sound", "NewAxiom"),
                good.replace("Classical.choice", "sorryAx"), good + "\nerror"):
        with pytest.raises(ValueError):
            check_reports(bad, names)


def test_distributed_sources():
    paper = ROOT / "paper"
    expected = {"main.tex", *(p.relative_to(paper).as_posix() for p in (paper / "figures").glob("*.png"))}
    with tarfile.open(ROOT / "dist/arxiv_submission.tar.gz", "r:gz") as archive:
        assert sorted(archive.getnames()) == sorted(expected)
        for member in archive:
            assert member.isfile()
            data = archive.extractfile(member)
            assert data is not None
            assert data.read() == (paper / member.name).read_bytes()
