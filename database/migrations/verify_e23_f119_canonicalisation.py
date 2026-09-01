#!/usr/bin/env python3
"""Verify the bounded E-23/F-119 canonical source and its immutable lineage."""

from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys

import yaml


REPO = Path(__file__).resolve().parents[2]
CANONICAL = REPO / "database/source/e23_f119_canonical.yaml"
OPERATIVE_K3_REF = "59ab3429c3188c84786c9b2d7f85310563fcb524"
AUTHORITY_REF = "fdecf98c42aa20bd7dcb7fcaad429addc0f795b8"
G3_REF = "a253cd53d9f8da2e948454637a28c1c1ae55b8c9"
P236_REF = "95ef415252fc4b6565731cd0fca2c011061a45ff"
IMMUTABLE_BR_REF = "f63057f10d8428c45c15e71d5d4a997b47627b6e"
EXISTING_CANONICAL = (
    REPO / "database/source/batch_01_adjudicated.yaml",
    REPO / "database/source/batch_02_adjudicated.yaml",
)
EXPECTED_EXISTING_SHA256 = {
    "batch_01_adjudicated.yaml": "63ba7af2e1616daad1054cff89b2885fbd6443d0cb932638582295ce9c6c75ed",
    "batch_02_adjudicated.yaml": "5b4f9284dc51f11bcb454faa2775528a5fbecc047b351a674fb5ef4c25799922",
}


def fail(message: str, failures: list[str]) -> None:
    failures.append(message)


def load(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def ids(doc: dict, key: str) -> set[str]:
    if key == "objects":
        return {obj["object_uid"] for obj in doc.get("objects") or []}
    if key == "legs":
        return {
            leg["leg_id"]
            for obj in doc.get("objects") or []
            for leg in obj.get("legs") or []
        }
    raise ValueError(key)


def state_vector(obj: dict) -> tuple[str, str, str, str, str]:
    q = obj["qualification"]
    return (
        q["b2_1_identifiable_object"]["state"],
        q["b2_2_relationship_evidenced"]["state"],
        q["b2_3_nature_object_as_such"]["state"],
        q["b2_4_receiving_side"]["state"],
        q["qualification"],
    )


def main() -> int:
    failures: list[str] = []
    canonical = load(CANONICAL)
    existing = [load(path) for path in EXISTING_CANONICAL]

    meta = canonical.get("canonical_set") or {}
    if canonical.get("record_set") != "canonical-set-e23-f119-2026-09-01-v1":
        fail("neutral canonical set ID is missing or changed", failures)
    if meta.get("records_encoded") != ["E-23", "F-119"]:
        fail("canonical set membership/order differs from authorised E-23/F-119", failures)
    if meta.get("not_batch_4") is not True or meta.get("batch_designation") != "none":
        fail("canonical set was given a Batch-4 or other batch designation", failures)
    provenance = meta.get("provenance") or {}
    required_lineage = {
        "operative_staging_commit": OPERATIVE_K3_REF,
        "immutable_blind_reader_commit": IMMUTABLE_BR_REF,
        "p23_6_process_adjudication_commit": P236_REF,
        "g3_commit": G3_REF,
    }
    for field, expected in required_lineage.items():
        if provenance.get(field) != expected:
            fail(f"provenance {field} does not equal {expected}", failures)
    if (meta.get("authority") or {}).get("governance_ref") != AUTHORITY_REF:
        fail("governance authority ref differs", failures)
    if provenance.get("raw_cross_reader_comparison") != "FAIL":
        fail("raw BR comparison is not permanently recorded as FAIL", failures)
    if provenance.get("governed_divergence_resolution") != "PASS":
        fail("governed BR divergence resolution is not recorded as PASS", failures)

    current_text = CANONICAL.read_text(encoding="utf-8")
    staged_text = subprocess.check_output(
        ["git", "show", f"{OPERATIVE_K3_REF}:database/staging/e23_f119_k3.yaml"],
        cwd=REPO,
        text=True,
    )
    current_payload = current_text.split("\nsources:\n", 1)[1]
    staged_payload = staged_text.split("\nsources:\n", 1)[1]
    if current_payload != staged_payload:
        fail("canonical sources/entities/objects payload differs from operative K-3", failures)

    for path in EXISTING_CANONICAL:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != EXPECTED_EXISTING_SHA256[path.name]:
            fail(f"{path.name} bytes changed: {digest}", failures)
    if subprocess.run(
        [
            "git", "diff", "--quiet", OPERATIVE_K3_REF, "--",
            "database/source/batch_01_adjudicated.yaml",
            "database/source/batch_02_adjudicated.yaml",
        ],
        cwd=REPO,
        check=False,
    ).returncode:
        fail("canonical Batch 1/2 differ from the operative K-3 ref", failures)

    objects = canonical.get("objects") or []
    object_by_id = {obj["object_uid"]: obj for obj in objects}
    if set(object_by_id) != {"E-23", "F-119"} or len(objects) != 2:
        fail("canonical Object IDs are not exactly E-23 and F-119", failures)
    all_docs = [*existing, canonical]
    all_object_ids = [uid for doc in all_docs for uid in ids(doc, "objects")]
    all_leg_ids = [lid for doc in all_docs for lid in ids(doc, "legs")]
    if len(all_object_ids) != len(set(all_object_ids)):
        fail("cross-file Object ID collision detected", failures)
    if len(all_leg_ids) != len(set(all_leg_ids)):
        fail("cross-file Leg ID collision detected", failures)
    existing_entities = set().union(*(set(doc.get("entities") or {}) for doc in existing))
    new_entities = set(canonical.get("entities") or {})
    if existing_entities & new_entities:
        fail(f"new canonical Entity ID collision: {sorted(existing_entities & new_entities)}", failures)

    entity_ids = set(canonical.get("entities") or {})
    leg_ids = ids(canonical, "legs")
    source_ids = set(canonical.get("sources") or {})
    for obj in objects:
        for leg in obj.get("legs") or []:
            if leg.get("object_uid") != obj["object_uid"]:
                fail(f"{leg['leg_id']} has the wrong Object owner", failures)
            for endpoint_name in ("from_entity", "to_entity"):
                endpoint = leg.get(endpoint_name) or {}
                ref = endpoint.get("entity_ref")
                if ref and ref not in entity_ids:
                    fail(f"{leg['leg_id']} has unresolved endpoint {ref}", failures)
            for pointer in leg.get("evidence") or []:
                if pointer.get("source_ref") not in source_ids:
                    fail(f"{leg['leg_id']} has unresolved source {pointer.get('source_ref')}", failures)
        q = obj.get("qualification") or {}
        for block in q.values():
            if not isinstance(block, dict):
                continue
            for support in block.get("qualification_support") or []:
                if support not in leg_ids and support != "F119-A1":
                    fail(f"qualification support {support} does not resolve", failures)

    e23 = object_by_id.get("E-23") or {}
    if e23.get("object_class") != "mechanism":
        fail("E-23 is not the bounded Mechanism", failures)
    if state_vector(e23) != ("met", "met", "met", "not_applicable", "qualifies"):
        fail("E-23 P-19 Mechanism qualification vector changed", failures)
    if len(e23.get("legs") or []) != 3:
        fail("E-23 does not have exactly three governed relationships", failures)
    if any(leg.get("nature_relationship") != "existence" for leg in e23.get("legs") or []):
        fail("E-23 relationship classification changed", failures)
    e23_text = yaml.safe_dump(e23, sort_keys=False)
    if "Biodiversity Stewardship Payments Fund" not in e23_text or "Total Fund Deposit" not in e23_text:
        fail("E-23 fund-separation boundary is not preserved", failures)

    f119 = object_by_id.get("F-119") or {}
    if f119.get("object_class") != "vehicle":
        fail("F-119 is not the bounded Vehicle", failures)
    if state_vector(f119) != ("met", "met", "met", "met", "qualifies"):
        fail("F-119 Vehicle qualification vector changed", failures)
    f119_legs = {leg["leg_id"]: leg for leg in f119.get("legs") or []}
    if len(f119_legs) != 9:
        fail("F-119 does not have exactly nine governed relationships", failures)
    allocation = f119.get("designated_allocation") or {}
    if allocation.get("allocation_id") != "F119-A1":
        fail("F119-A1 is not the designated allocation", failures)
    if (allocation.get("monetary_amount") or {}).get("value") != 25_000_000:
        fail("F119-A1 does not preserve the USD25m amount", failures)
    if set((f119["qualification"]["b2_3_nature_object_as_such"].get("qualification_support") or [])) != {"F119-A1"}:
        fail("F119-A1 is not the sole B2.3 support path", failures)
    for lid in ("F119-L1", "F119-L2"):
        leg = f119_legs.get(lid) or {}
        if (leg.get("nature_relationship"), leg.get("conditionality"), leg.get("return_expectation")) != ("terms", "none", "market"):
            fail(f"{lid} terms/conditionality/return-expectation boundary changed", failures)
    if any(leg.get("nature_relationship") == "existence" for leg in f119_legs.values()):
        fail("unsupported F-119 existence relationship entered canonical data", failures)
    support_leg = f119_legs.get("F119-L10") or {}
    if (support_leg.get("from_entity") or {}).get("identity") != "unknown":
        fail("F-119 support upstream identity is not unknown", failures)
    support_endpoint_dump = yaml.safe_dump(support_leg.get("from_entity") or {}, sort_keys=False).lower()
    if "system customers" in support_endpoint_dump or "ratepayer" in support_endpoint_dump:
        fail("prohibited BR customer/ratepayer endpoint entered F119-L10", failures)
    if f119.get("derived", {}).get("qualifying_payment_state") != "not_applicable":
        fail("F-119 qualifying_payment_state changed", failures)
    if f119.get("derived", {}).get("mixed_economics") is not False:
        fail("F-119 mixed_economics changed", failures)
    amounts = f119.get("amounts") or []
    if len(amounts) != 1 or amounts[0].get("value") != 3_300_000 or amounts[0].get("economic_type") != "guarantee_or_risk_exposure":
        fail("F-119 USD3.3m non-additive exposure changed", failures)
    negative = " ".join(str(item.get("result", "")) for item in f119.get("negative_findings") or [])
    for fact in ("19.56%", "Tier 2", "Outcome payment was USD0", "risk-share payment was USD0"):
        if fact not in negative:
            fail(f"F-119 accepted result missing: {fact}", failures)
    for return_block in f119.get("investor_return") or []:
        attribution = return_block.get("attribution") or {}
        if attribution.get("state") == "attributable_to_specific_engine":
            fail("specific Nature engine was attributed to F-119 investor return", failures)
        if set(attribution.get("engines") or []) != {"commercial_operating_revenue"}:
            fail("F-119 investor return engine differs from bounded conventional support", failures)

    if failures:
        for message in failures:
            print(f"FAIL: {message}")
        return 1

    print("E-23/F-119 canonicalisation verification: PASS")
    print("canonical set: canonical-set-e23-f119-2026-09-01-v1 (not Batch 4)")
    print("Objects: E-23, F-119; cross-file Object/Leg/Entity IDs: no new collision")
    print("operative K-3 payload: byte-identical after canonical metadata")
    print("P-19 Mechanism path and all hard boundaries: PASS")
    print("immutable BR lineage: raw FAIL / governed resolution PASS; prohibited imports absent")
    print("canonical Batch 1/2: byte-identical and unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
