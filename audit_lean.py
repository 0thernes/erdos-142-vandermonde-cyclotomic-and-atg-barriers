"""Check the selected declarations against Lean 4.35's dependency reports."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "lean"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
REQUIRED = {"floor_third_remainder", "cubic_block_identity", "floor_and_adjacent_norms"}


def targets():
    source = (ROOT / "VerifyAxioms.lean").read_text("utf8")
    names = re.findall(r"^#print axioms ([\w.]+)$", source, re.MULTILINE)
    if (len(names) != 42 or len(set(names)) != 42 or not REQUIRED.issubset(
            name.rsplit(".", 1)[-1] for name in names)):
        raise ValueError("Expected 42 distinct declarations including the three revision checks")
    return names


def check_reports(text, expected):
    reports = []
    text = re.sub(r",\r?\n\s+", ", ", text)
    for line in text.splitlines():
        if not line.strip():
            continue
        result = re.fullmatch(
            r"'([\w.]+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]+)\])",
            line.strip(),
        )
        if not result:
            raise ValueError(f"Unexpected Lean output: {line}")
        name, deps = result.groups()
        if deps and not set(deps.split(", ")).issubset(ALLOWED):
            raise ValueError(f"Unexpected dependencies for {name}: {deps}")
        reports.append(name)
    if not expected or expected != reports:
        raise ValueError("Missing, reordered or duplicate dependency reports")


def main():
    names = targets()
    p = subprocess.run(["lake", "env", "lean", "-DwarningAsError=true", "VerifyAxioms.lean"],
                       cwd=ROOT, check=False, capture_output=True, encoding="utf8")
    print(p.stdout, end="")
    if p.stderr.strip():
        raise RuntimeError(p.stderr)
    p.check_returncode()
    check_reports(p.stdout, names)
    print(f"Checked {len(names)} named reports.")


if __name__ == "__main__":
    main()
