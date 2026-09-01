#!/usr/bin/env python3
"""Reproducible P-19 canonical and predecessor-validator compatibility check."""

import contextlib
import hashlib
import importlib.util
import io
import pathlib
import subprocess
import sys

import yaml


REPO = pathlib.Path(__file__).resolve().parents[2]
PRE_IMPLEMENTATION_REF = "b23b6f982c747f23eb44472fbcadc139ec7999c8"
GATE_REL = pathlib.Path("database/schema/v1_migration_gate.py")
CANONICAL = (
    pathlib.Path("database/source/batch_01_adjudicated.yaml"),
    pathlib.Path("database/source/batch_02_adjudicated.yaml"),
)
EXPECTED_SHA256 = {
    CANONICAL[0]: "63ba7af2e1616daad1054cff89b2885fbd6443d0cb932638582295ce9c6c75ed",
    CANONICAL[1]: "5b4f9284dc51f11bcb454faa2775528a5fbecc047b351a674fb5ef4c25799922",
}


def load_current_gate():
    path = REPO / GATE_REL
    spec = importlib.util.spec_from_file_location("p19_current_gate", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_predecessor_gate():
    source = subprocess.check_output(
        ["git", "show", f"{PRE_IMPLEMENTATION_REF}:{GATE_REL.as_posix()}"],
        cwd=REPO,
        text=True,
    )
    namespace = {
        "__file__": str(REPO / GATE_REL),
        "__name__": "p19_predecessor_gate",
    }
    exec(compile(source, f"{PRE_IMPLEMENTATION_REF}:{GATE_REL}", "exec"), namespace)
    return namespace


def run_gate(gate, path):
    output = io.StringIO()
    main = gate.main if hasattr(gate, "main") else gate["main"]
    with contextlib.redirect_stdout(output):
        code = main(REPO / path)
    return code, output.getvalue()


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    failures = []
    current = load_current_gate()
    predecessor = load_predecessor_gate()
    objects = []

    for rel in CANONICAL:
        path = REPO / rel
        digest = sha256(path)
        if digest != EXPECTED_SHA256[rel]:
            failures.append(f"{rel}: SHA-256 {digest} != {EXPECTED_SHA256[rel]}")
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        objects.extend(doc.get("objects") or [])

        old_code, old_output = run_gate(predecessor, rel)
        new_code, new_output = run_gate(current, rel)
        if old_code != 0 or new_code != 0:
            failures.append(f"{rel}: predecessor/current gate code {old_code}/{new_code}")
        if old_output != new_output:
            failures.append(f"{rel}: predecessor/current canonical gate output differs")

    classes = {}
    for obj in objects:
        object_class = obj.get("object_class")
        classes[object_class] = classes.get(object_class, 0) + 1
    expected_classes = {"vehicle": 19, "unresolved": 1}
    if len(objects) != 20 or classes != expected_classes:
        failures.append(f"canonical inventory objects={len(objects)} classes={classes}")

    diff = subprocess.run(
        ["git", "diff", "--quiet", PRE_IMPLEMENTATION_REF, "--",
         *(str(path) for path in CANONICAL)],
        cwd=REPO,
        check=False,
    )
    if diff.returncode != 0:
        failures.append("canonical source bytes differ from the pre-implementation ref")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print("P19 canonical compatibility: PASS")
    print("canonical files: 2")
    print("canonical Objects: 20 (vehicle=19, mechanism=0, unresolved=1)")
    print("canonical source bytes: unchanged from pre-implementation ref")
    print("predecessor/current validator output: byte-identical on Batch 1/2")
    print("existing canonical encoding changes: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
