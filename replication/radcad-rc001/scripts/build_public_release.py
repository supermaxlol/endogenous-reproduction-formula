"""Build an attributed v1.4.0 archive from the anonymous review package."""

from __future__ import annotations

import hashlib
import shutil
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/submission_materials/anonymous_supplement"
STAGING = ROOT / "docs/public_release/staging_v1.4.0"
OUTPUT = ROOT / "docs/public_release/RC001_v1.4.0_public.zip"


def digest(path: Path, name: str) -> str:
    hasher = hashlib.new(name)
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def copy_tree(source: Path, destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(source, destination)


def write_manifest(paths: list[Path], output: Path, base: Path) -> None:
    lines = [
        f"{digest(path, 'sha256')}  {path.relative_to(base).as_posix()}"
        for path in sorted(paths)
    ]
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    if not (SOURCE / "SHA256SUMS.txt").exists():
        raise FileNotFoundError("Build the anonymous review archive first")
    copy_tree(SOURCE, STAGING)
    shutil.copy2(ROOT / "LICENSE", STAGING / "LICENSE")
    shutil.copy2(ROOT / "LICENSE-CC-BY-4.0.txt", STAGING / "LICENSE-CC-BY-4.0.txt")
    shutil.copy2(ROOT / "docs/CITATION.cff.template", STAGING / "CITATION.cff")
    readme = """RC-001: Code and data for a resource-limited adaptive-controller simulation
Version 1.4.0 (19 November 2026)

This archive contains the RC-001 radCAD model, run and analysis scripts, locked dependencies, protocols, follow-up plans, run-level simulation data, derived tables, reports, and SHA-256 manifests. It contains no empirical or biological data. Results are conditional on the hand-specified model and do not establish biological validity or a universal Five-Organ Principle.

The initial study and nominal/resource analyses are accompanied by v1.4 slow-drift, v1.5 strong-drift, and v1.6 Five-Organ guard follow-ups. The v1.6 guard constrained self-modification but did not preserve modeled identity or viability under the tested compound drift. Follow-up plans were frozen before their runs but were not publicly preregistered. The earlier 27,000-trajectory focal setting was selected after exploratory results were inspected.

Licensing: source code and scripts use MIT. Project-authored documentation and generated result tables use CC BY 4.0. See LICENSE and LICENSE-CC-BY-4.0.txt.

Recreate the Python 3.12 environment:

    python3.12 -m venv .venv
    .venv/bin/python -m pip install -r requirements-lock.txt
    .venv/bin/python -m pip install --no-deps -e .

Reproduce the follow-up analyses:

    .venv/bin/python scripts/analyze_review_followup.py
    .venv/bin/python scripts/analyze_resource_stress.py
    .venv/bin/python scripts/analyze_resource_mechanism_ablation.py
    .venv/bin/python scripts/analyze_slow_drift_followup.py
    .venv/bin/python scripts/analyze_strong_drift_followup.py
    .venv/bin/python scripts/analyze_five_organ_adaptation.py

Verify packaged results with `sha256sum -c results/SHA256SUMS.txt` and all archive files with `sha256sum -c SHA256SUMS.txt` from the archive root. Equivalent SHA-256 checkers may be used on systems without `sha256sum`.

Cite the archived software and data using CITATION.cff. The concept DOI for the Zenodo record is 10.5281/zenodo.24334135.
"""
    (STAGING / "README.txt").write_text(readme, encoding="utf-8")
    result_csvs = sorted((STAGING / "results").rglob("*.csv"))
    write_manifest(result_csvs, STAGING / "results/SHA256SUMS.txt", STAGING)
    other_files = [
        path
        for path in STAGING.rglob("*")
        if path.is_file() and path != STAGING / "SHA256SUMS.txt"
    ]
    write_manifest(other_files, STAGING / "SHA256SUMS.txt", STAGING)

    with zipfile.ZipFile(
        OUTPUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6
    ) as archive:
        for path in sorted(STAGING.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(STAGING).as_posix())

    with zipfile.ZipFile(OUTPUT) as archive:
        if archive.testzip():
            raise RuntimeError("ZIP integrity check failed")
        members = set(archive.namelist())
        for name in ("SHA256SUMS.txt", "results/SHA256SUMS.txt"):
            for line in archive.read(name).decode("utf-8").splitlines():
                expected, relative = line.split("  ", 1)
                if relative not in members:
                    raise RuntimeError(f"Missing archive file: {relative}")
                actual = hashlib.sha256(archive.read(relative)).hexdigest()
                if actual != expected:
                    raise RuntimeError(f"Checksum mismatch: {relative}")
        forbidden = (".pyc", ".DS_Store")
        for member in members:
            if member.endswith(forbidden) or member.startswith("/"):
                raise RuntimeError(f"Unexpected archive path or cache file: {member}")

    OUTPUT.with_suffix(OUTPUT.suffix + ".sha256").write_text(
        f"{digest(OUTPUT, 'sha256')}  {OUTPUT.name}\n", encoding="utf-8"
    )
    OUTPUT.with_suffix(OUTPUT.suffix + ".md5").write_text(
        f"{digest(OUTPUT, 'md5')}  {OUTPUT.name}\n", encoding="utf-8"
    )
    print(
        f"{OUTPUT}: {len(members)} files, {len(result_csvs)} CSVs, "
        f"{OUTPUT.stat().st_size:,} bytes; integrity and checksums passed"
    )


if __name__ == "__main__":
    main()
