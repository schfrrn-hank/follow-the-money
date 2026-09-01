#!/usr/bin/env python3
"""Verify the P-19–P-23 identity integration without semantic or canonical drift."""

import hashlib
from pathlib import Path
import re
import subprocess
import sys


REPO = Path(__file__).resolve().parents[2]
P19_BASELINE_REF = "73a13e18c46c75cdf74ca8c4fdace0087f33940d"
P20_LINEAGE_REF = "c6c95b21e389cecf146906b91978c3de8c64f8b9"
REGISTER_REL = Path("governance/PRODUCT_DECISIONS.md")
CANONICAL_SHA256 = {
    Path("database/source/batch_01_adjudicated.yaml"): "63ba7af2e1616daad1054cff89b2885fbd6443d0cb932638582295ce9c6c75ed",
    Path("database/source/batch_02_adjudicated.yaml"): "5b4f9284dc51f11bcb454faa2775528a5fbecc047b351a674fb5ef4c25799922",
}
P19_TECHNICAL_SHA256 = {
    Path("methodology/02_METHODOLOGICAL_CONSTITUTION_v1.6.md"): "6a110e91442df1b2d5470ec062e0ecfaf5fc99441eb9545d9b97d26698a51123",
    Path("database/schema/MINIMUM_V1_MODEL_v1.0.md"): "e95026baf3ed2848cdf667ab4316f9ff0681a42b71fc65ec36c0eefaf787a348",
    Path("database/schema/V1_CODING_MANUAL_v1.0.md"): "8c89343ccfbe6b769784888d35008f72669e39210fc7033dbbbe870a3adf73ff",
    Path("methodology/V1_CODING_MANUAL_ECONOMIC_RECONSTRUCTION_ADDENDUM_v1.6.md"): "c2e4b0f2fc7c510b06b975baa86bc4571ed7574a39f94916abf6c87259a53907",
    Path("database/schema/v1_migration_gate.py"): "e88f424c41eef37a8d9624b7f27bcdc699cd6ede5c433236d6adbe179b9bc4f8",
    Path("database/schema/tests/test_p16_p17_validator.py"): "ec1c88e0b67cb05a401ab732616907d08601a897103b071768f91cd2acd6dee8",
}


def sha256(path: Path) -> str:
    return hashlib.sha256((REPO / path).read_bytes()).hexdigest()


def git_text(ref: str, path: Path) -> str:
    return subprocess.check_output(
        ["git", "show", f"{ref}:{path.as_posix()}"], cwd=REPO, text=True
    )


def section(text: str, decision_id: str, title: str) -> str:
    marker = f"## {decision_id} — {title}\n"
    start = text.find(marker)
    if start < 0:
        raise ValueError(f"missing section {decision_id} — {title}")
    match = re.search(r"\n---\n\n## P-\d+ — ", text[start + len(marker):])
    end = len(text) if match is None else start + len(marker) + match.start() + 1
    return text[start:end].rstrip()


def main() -> int:
    failures = []

    unique = subprocess.run(
        [sys.executable, "governance/validate_product_decision_ids.py"],
        cwd=REPO,
        text=True,
        capture_output=True,
    )
    if unique.returncode:
        failures.append("global Product Decision uniqueness validation failed")

    for path, expected in {**CANONICAL_SHA256, **P19_TECHNICAL_SHA256}.items():
        actual = sha256(path)
        if actual != expected:
            failures.append(f"{path}: {actual} != {expected}")

    current = (REPO / REGISTER_REL).read_text(encoding="utf-8")
    p19_base = git_text(P19_BASELINE_REF, REGISTER_REL)
    p20_lineage = git_text(P20_LINEAGE_REF, REGISTER_REL)

    preserved = [
        ("P-19", "Positive B2.4 Mechanism inapplicability and class/path-specific R1"),
    ]
    corrected = [
        ("P-21", "P-12", "Batch-1 `F-03` blind re-encode stands; prospective Blind Reader isolation requirements"),
        ("P-22", "P-13", "K-3: the Batch-1 record of encoding is a new adjudicated encoding by a non-reader integration owner"),
        ("P-23", "P-14", "Post-`F-03` Batch-1 governance and provenance"),
    ]

    for decision_id, title in preserved:
        if section(current, decision_id, title) != section(p19_base, decision_id, title):
            failures.append(f"{decision_id} substantive bytes changed")

    p20_current = section(current, "P-20", "Mechanisms as first-class OSTROM records")
    p20_original = section(p20_lineage, "P-19", "Mechanisms as first-class OSTROM records")
    if p20_current.replace("## P-20 —", "## P-19 —", 1) != p20_original:
        failures.append("P-20 differs from mechanisms-first-class lineage beyond its ID")

    for new_id, old_id, title in corrected:
        current_section = section(current, new_id, title).replace(new_id, old_id)
        historical_section = section(p19_base, old_id, title)
        if current_section != historical_section:
            failures.append(f"{new_id} differs from its historical decision beyond ID correction")

    historical_diff = subprocess.run(
        [
            "git", "diff", "--quiet", P19_BASELINE_REF, "--",
            "database/source/batch_01_adjudicated.yaml",
            "database/source/batch_02_adjudicated.yaml",
        ],
        cwd=REPO,
        check=False,
    )
    if historical_diff.returncode:
        failures.append("canonical Batch 1/2 bytes differ from P-19 baseline")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print(unique.stdout.strip())
    print("Product Decision integration: PASS")
    print("P-19 semantics: byte-identical")
    print("P-20 semantics: byte-identical after ID normalisation")
    print("P-21/P-22/P-23 semantics: byte-identical after ID normalisation")
    print("P-19 technical components and validator/tests: byte-identical")
    print("Canonical Batch 1/2: byte-identical")
    return 0


if __name__ == "__main__":
    sys.exit(main())
