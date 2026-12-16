from __future__ import annotations

import hashlib
import re
import shutil
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "docs/submission_materials/anonymous_supplement"
ZIP_TARGETS = (
    ROOT / "docs/submission_package/RC001_Anonymous_Replication_Materials.zip",
    ROOT / "docs/submission_materials/Anonymous_Supplementary_Material.zip",
)

DOCS = (
    "ODD_RC001.md",
    "PROTOCOL_RC001.md",
    "REPRODUCIBILITY_CHECK.md",
    "REPRODUCIBILITY_CHECK_RC001_V10.md",
    "VALIDATION_PLAN_RC001_V09.md",
    "VALIDATION_PLAN_RC001_V10_EXPANDED.md",
    "REVIEW_RESPONSE_FOLLOWUP_PLAN_2026-11-18.md",
    "RESOURCE_SCARCITY_FOLLOWUP_PLAN_2026-11-18.md",
    "RESOURCE_MECHANISM_FOLLOWUP_PLAN_2026-11-18.md",
    "REVIEW_RESPONSE_ANALYSIS_2026-11-18.md",
    "SLOW_DRIFT_FOLLOWUP_PLAN_2026-11-18.md",
    "SLOW_DRIFT_FOLLOWUP_STATUS_2026-11-19.md",
    "STRONG_DRIFT_FOLLOWUP_PLAN_2026-11-19.md",
    "STRONG_DRIFT_FOLLOWUP_STATUS_2026-11-19.md",
    "FIVE_ORGAN_ADAPTATION_PLAN_2026-11-19.md",
    "FIVE_ORGAN_ADAPTATION_STATUS_2026-11-19.md",
)
RESULTS = (
    "pilot/v0.9",
    "validation/v0.9",
    "validation/v1.0_expanded",
    "validation/v1.1_review_response",
    "validation/v1.2_resource_stress",
    "validation/v1.3_resource_mechanism",
    "validation/v1.4_slow_drift",
    "validation/v1.5_strong_drift",
    "validation/v1.6_five_organ_adaptation",
    "validation/v1.7_threshold_range",
)
REPORTS = (
    "validation/v1.4_slow_drift/analysis_report.md",
    "validation/v1.5_strong_drift/analysis_report.md",
    "validation/v1.6_five_organ_adaptation/analysis_report.md",
    "validation/v1.7_threshold_range/analysis/threshold_curve.csv",
    "validation/v1.7_threshold_range/analysis/band_summary.csv",
    "validation/v1.7_threshold_range/analysis/calibration_agreement.csv",
)
SCRIPTS = (
    "analyze_resource_stress.py",
    "analyze_resource_mechanism_ablation.py",
    "analyze_review_followup.py",
    "generate_resource_stress_figure.R",
    "run_challenge_sensitivity.py",
    "run_environment_decoupling.py",
    "run_mode_comparison.py",
    "run_organ_factorial.py",
    "run_resource_stress.py",
    "run_resource_mechanism_ablation.py",
    "run_review_followup.py",
    "run_slow_drift_followup.py",
    "analyze_slow_drift_followup.py",
    "run_strong_drift_followup.py",
    "analyze_strong_drift_followup.py",
    "run_five_organ_adaptation.py",
    "analyze_five_organ_adaptation.py",
    "run_threshold_range.py",
    "analyze_threshold_range.py",
    "generate_threshold_range_figure.R",
    "run_watcher_sensitivity.py",
    "run_watcher_threshold_sensitivity.py",
    "summarize_paired_modes.py",
    "summarize_uncertainty.py",
    "summarize_validation.py",
)


def copy_file(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def write_manifest(paths: list[Path], output: Path, base: Path) -> None:
    lines = [f"{sha256(path)}  {path.relative_to(base).as_posix()}" for path in sorted(paths)]
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    # Preserve the anonymized license files staged for review.
    for name in ("LICENSE", "LICENSE-CC-BY-4.0.txt"):
        if not (ARCHIVE / name).exists():
            raise FileNotFoundError(f"Missing anonymized license: {ARCHIVE / name}")

    for name in ("pyproject.toml", "requirements-lock.txt"):
        copy_file(ROOT / name, ARCHIVE / name)
    for name in DOCS:
        copy_file(ROOT / "docs" / name, ARCHIVE / "docs" / name)

    for source in sorted((ROOT / "src/rc_study001").glob("*.py")):
        copy_file(source, ARCHIVE / "src/rc_study001" / source.name)
    for source in sorted((ROOT / "tests").glob("*.py")):
        copy_file(source, ARCHIVE / "tests" / source.name)
    for name in SCRIPTS:
        copy_file(ROOT / "scripts" / name, ARCHIVE / "scripts" / name)

    for relative_dir in RESULTS:
        source_dir = ROOT / "results" / relative_dir
        for source in sorted(source_dir.rglob("*.csv")):
            relative = source.relative_to(ROOT / "results")
            copy_file(source, ARCHIVE / "results" / relative)
        checksum = source_dir / "SHA256SUMS.txt"
        if checksum.exists():
            copy_file(checksum, ARCHIVE / "results" / relative_dir / checksum.name)
    for relative in REPORTS:
        copy_file(ROOT / "results" / relative, ARCHIVE / "results" / relative)

    readme = """Anonymous supplementary materials for RC-001\n\nThis archive contains the artificial-system model, analysis and run scripts, locked Python dependencies, ODD-style model description, study protocols, frozen model-validation records, follow-up plans, run-level CSV results, derived analysis tables, reports, and SHA-256 manifests. It contains no empirical or biological data.\n\nThe source code is licensed under MIT. Project-authored documentation and generated result tables are licensed under CC BY 4.0. The license files use an anonymized author designation for peer review. A public release should replace that designation with the author's attribution.\n\nRecreate the Python 3.12 environment from the archive root:\n\n    python3.12 -m venv .venv\n    .venv/bin/python -m pip install -r requirements-lock.txt\n    .venv/bin/python -m pip install --no-deps -e .\n\nReproduce the follow-up analyses from the archive root:\n\n    .venv/bin/python scripts/analyze_review_followup.py\n    .venv/bin/python scripts/analyze_resource_stress.py\n    .venv/bin/python scripts/analyze_resource_mechanism_ablation.py\n    .venv/bin/python scripts/analyze_slow_drift_followup.py\n    .venv/bin/python scripts/analyze_strong_drift_followup.py\n    .venv/bin/python scripts/analyze_five_organ_adaptation.py\n\nThe initial nominal, Watcher/Brake, and resource-supply studies contain 74,800 trajectories. The v1.4 slow-drift follow-up adds 6,700 trajectories; the v1.5 strong-drift follow-up adds 3,300 trajectories; the v1.6 projection-guard comparison adds 300 held-out trajectories; and the v1.7 held-out threshold sweep adds 8,400 trajectories. These follow-up plans were frozen before their runs but were not publicly preregistered. The results are exploratory model experiments, not empirical validation. The earlier v1.0 expanded grid contains 27,000 trajectories; its focal setting was selected after exploratory results were inspected.\n\nHeld-out results are in results/validation/v1.0_expanded/ and the v1.1 through v1.7 folders. The accompanying result manifest hashes all packaged CSV files. Verify it from the archive root with `sha256sum -c results/SHA256SUMS.txt` or an equivalent SHA-256 checker. The root `SHA256SUMS.txt` covers all other archive files.\n"""
    (ARCHIVE / "README.txt").write_text(readme, encoding="utf-8")

    csv_files = sorted((ARCHIVE / "results").rglob("*.csv"))
    write_manifest(csv_files, ARCHIVE / "results/SHA256SUMS.txt", ARCHIVE)
    files = [
        path for path in ARCHIVE.rglob("*")
        if path.is_file() and path != ARCHIVE / "SHA256SUMS.txt"
    ]
    write_manifest(files, ARCHIVE / "SHA256SUMS.txt", ARCHIVE)

    for target in ZIP_TARGETS:
        target.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            for path in sorted(ARCHIVE.rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(ARCHIVE).as_posix())

    # Verify the archive members, both manifests, and author anonymity.
    personal = re.compile(r"Shehzad|shehzad0002|Independent University|\bIUB\b|/Users/", re.I)
    for target in ZIP_TARGETS:
        with zipfile.ZipFile(target) as archive:
            bad_member = archive.testzip()
            if bad_member:
                raise RuntimeError(f"Corrupt ZIP member: {bad_member}")
            member_names = set(archive.namelist())
            manifest = archive.read("SHA256SUMS.txt").decode("utf-8").splitlines()
            for line in manifest:
                digest, relative = line.split("  ", 1)
                if relative not in member_names or hashlib.sha256(archive.read(relative)).hexdigest() != digest:
                    raise RuntimeError(f"Root checksum mismatch: {relative}")
            result_manifest = archive.read("results/SHA256SUMS.txt").decode("utf-8").splitlines()
            for line in result_manifest:
                digest, relative = line.split("  ", 1)
                if hashlib.sha256(archive.read(relative)).hexdigest() != digest:
                    raise RuntimeError(f"Result checksum mismatch: {relative}")
            leaks = []
            for name in member_names:
                if name.endswith((".pyc", ".DS_Store")):
                    leaks.append(name)
                try:
                    text = archive.read(name).decode("utf-8")
                except (UnicodeDecodeError, KeyError):
                    continue
                if personal.search(text):
                    leaks.append(name)
            if leaks:
                raise RuntimeError(f"Anonymity/cache scan flagged: {leaks}")
        print(f"{target}: {len(member_names)} files, {len(csv_files)} CSVs, {target.stat().st_size:,} bytes; integrity and anonymity checks passed")


if __name__ == "__main__":
    main()
