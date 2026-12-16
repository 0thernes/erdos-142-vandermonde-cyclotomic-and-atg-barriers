# Task runner for erdos-142-vandermonde-cyclotomic-and-atg-barriers (Build Standard v1.2.0)
set shell := ["bash", "-euo", "pipefail", "-c"]

default:
    @just --list

verify:
    python3 verify.py --controls
    python3 verify_independent.py --controls

lean:
    cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean

test:
    python3 -m pytest -v tests/

checksums:
    sha256sum -c CHECKSUMS.sha256

lint:
    python3 -m ruff check verify.py verify_independent.py tests/ || true
    python3 -m mypy --ignore-missing-imports verify.py verify_independent.py tests/ || true

reproduce:
    python3 verify.py --controls
    python3 verify_independent.py --controls
    cd lean && lake build && lake env lean -DwarningAsError=true VerifyAxioms.lean
    sha256sum -c CHECKSUMS.sha256
