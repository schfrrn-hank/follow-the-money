#!/usr/bin/env python3
"""Deterministically assemble the authorised full Batch-1 staging encoding.

This construction consumes only repository-resident adjudication artefacts. It does
not research, promote, reinterpret methodology, or modify reader outputs.
"""

from copy import deepcopy
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
STAGING = ROOT / "database" / "staging"
OUTPUT = STAGING / "batch_01_adjudicated.yaml"


def load(name):
    return yaml.safe_load((STAGING / name).read_text(encoding="utf-8"))


def by_record(doc):
    return {(item.get("legacy_lineage") or [None])[0]: item for item in doc.get("objects", [])}


partial = load("batch_01_adjudicated.yaml")
fr1 = load("batch_01_fr1.yaml")
f03d = load("batch_01_f03_post_review_canonical_d.yaml")

partial_objects = by_record(partial)
fr1_objects = by_record(fr1)
f03_object = deepcopy(by_record(f03d)["F-03"])

# P-16 state D is the governed F-03 payload. A and B stay immutable and C is not
# reconstructed; the provenance declaration is carried into this combined file.
f03_object["construction_provenance"] = {
    "governed_state": "D — post-review canonical adjudication state in staging",
    "source_artifact": "database/staging/batch_01_f03_post_review_canonical_d.yaml",
    "state_a": "immutable; not modified by this construction",
    "state_b": "immutable; identified as provenance only and not merged",
    "state_c": "not reconstructed",
}

# P-17: keep the fixed and variable return forms separate and limit the positive
# variable-coupon finding to economic support by the identified CRU engine.
f10 = deepcopy(fr1_objects["F-10"])
returns = {item["form"]: item for item in f10["investor_return"]}
fixed = returns["coupon"]
fixed["legs"] = ["F-10-L2"]
fixed["attribution"] = {
    "state": "supported_by_general_vehicle_economics",
    "link_basis": "instrument_mechanics",
    "basis": (
        "The fixed coupon is an ordinary IBRD general-obligation payment. Existing "
        "evidence does not tie it to a specific revenue engine."
    ),
    "confidence": "high",
}
variable = returns["outcome_linked_payment"]
variable["legs"] = ["F-10-L3"]
variable["attribution"] = {
    "state": "attributable_to_specific_engine",
    "link_basis": "instrument_mechanics",
    "engines": ["carbon_payment"],
    "engine_support_legs": ["F-10-L5"],
    "basis": (
        "P-17: the World Bank case study states that Mombak CRU revenues flow to IBRD "
        "through HSBC and will be used to fund the bond's variable coupon; the same "
        "evidence states that underperformance in CRU production lowers or eliminates "
        "that coupon. This establishes economic support by the identified carbon-payment "
        "engine only. It does not establish exclusivity, magnitude, legal funding source, "
        "one-to-one pass-through, proceeds segregation, realised payment, or complete "
        "contractual and settlement mechanics."
    ),
    "confidence": "high",
}
f10["investor_return"] = [fixed, variable]

# P-16 correction: retain the B2.3 existence path but remove the historical B2.4
# positive result, because the Vehicle entity and separate directionality are absent.
f73 = deepcopy(fr1_objects["F-73"])
f73["vehicle_entity"] = None
b24 = f73["qualification"]["b2_4_receiving_side"]
b24.update({
    "state": "unresolved",
    "basis": (
        "P-16: F-73-L3 remains the B2.3-establishing existence path, but the "
        "Vehicle's own entity is not established and separate evidence does not show "
        "that the Object receives, organises or intermediates that path. Gabon's source "
        "endpoint and party status do not supply directional proof; F-73-L5 supports "
        "B2.2 only and is outside the strict R12 test."
    ),
    "qualification_support": [],
})
f73["qualification"]["qualification"] = "unresolved"
f73["derived"]["qualifying_payment_state"] = "unresolved"
f73["derived"]["qualifying_payment_state_basis"] = (
    "B2.4 is unresolved under P-16, so qualification and the Object-level "
    "qualifying-payment state remain unresolved."
)

# PH-F114-1/2: three separate prospective existence relationships. Petrobras is
# identified only at the evidenced organisational level; exact legal entity and
# contracted lifecycle are not inferred.
f114 = deepcopy(fr1_objects["F-114"])
f114.pop("parked", None)
f114.pop("parked_reason", None)
q114 = f114["qualification"]
q114["b2_2_relationship_evidenced"].update({
    "state": "met",
    "basis": (
        "PH-F114-1: the named purchaser and suppliers, specified quantities, clearing "
        "prices and explicitly described planned purchases establish three prospective "
        "relationships. This does not establish execution or a contracted lifecycle."
    ),
    "qualification_support": ["F-114-L1", "F-114-L2", "F-114-L3"],
})
q114["b2_3_nature_object_as_such"].update({
    "state": "met",
    "basis": (
        "PH-F114-2 and P-13: each prospective relationship concerns restoration carbon "
        "credits, a carbon outcome as such. This Leg-level finding is independent of "
        "unresolved Object qualification."
    ),
    "qualification_support": ["F-114-L1", "F-114-L2", "F-114-L3"],
})
q114["b2_4_receiving_side"].update({
    "state": "unresolved",
    "basis": (
        "No eligible Vehicle or complete P-15 Mechanism rule system, own Object entity, "
        "or qualifying receiving, organising or intermediation side is established."
    ),
    "qualification_support": [],
})
q114["qualification"] = "unresolved"
for leg in f114["legs"][:3]:
    leg["nature_relationship"] = "existence"
    leg["independent_evidence_basis"] = (
        "PH-F114-1/2: the existing Carbon Herald evidence separately names Petrobras as "
        "the prospective purchaser, the supplier, the quantity and clearing price for "
        "this planned restoration-credit purchase. The observation does not depend on "
        "Object qualification and does not establish an executed contract."
    )
    leg["payer"] = {
        "payer_state": "identified",
        "payer_entity": "EN-PETROBRAS",
        "identity_scope": "evidenced organisational level only; exact legal contracting entity unresolved",
        "payment_object": "carbon_outcome",
        "payment_object_detail": "restoration carbon credits",
        "payment_driver": "unknown",
        "payer_benefit": "unknown",
        "binding_instrument": "unknown",
        "prospective": True,
        "basis": (
            "Petrobras is the evidenced prospective purchasing organisation. The exact "
            "legal contracting entity, driver, benefit and binding instrument are not established."
        ),
    }
f114["derived"] = {
    "qualifying_payment_state": "unresolved",
    "qualifying_payment_state_basis": (
        "B2.2 and B2.3 are met for the prospective observations, but B1/B2.1 and B2.4 "
        "remain unresolved; no qualifying Object-level payment is derived."
    ),
    "mixed_economics": False,
    "mixed_economics_basis": (
        "No qualified Object-level economic-support mix is established. The three "
        "prospective observations remain separate third-party relationships."
    ),
}
f114["lifecycle"].update({
    "existence": "unresolved",
    "capital_formation": "unresolved",
    "operation": "prospective",
    "operation_basis": (
        "All three reported purchase relationships are prospective; an executed contract "
        "or realised payment is not established."
    ),
    "closure": "unresolved",
})
f114["unresolved"] = [
    {
        "element": "B1 / b2_1_identifiable_object",
        "what_is_missing": "an eligible Vehicle or a complete P-15 Mechanism rule system",
    },
    {
        "element": "b2_4_receiving_side",
        "what_is_missing": "a qualifying receiving, organising or intermediation side for the Object",
    },
    {
        "element": "prospective purchase legal mechanics",
        "what_is_missing": (
            "executed agreements, exact Petrobras contracting entity, enforceability, "
            "Payment Driver, Payer Benefit and Binding Instrument"
        ),
    },
]
f114["escalations"] = []

f134 = deepcopy(fr1_objects["F-134"])
f134.pop("parked", None)
f134.pop("parked_reason", None)
# The authoritative construction instruction preserves this as empirical unresolved,
# representation-valid state; no thematic mandate is manufactured into an allocation.
f134["escalations"] = []

records = {
    "F-03": f03_object,
    "F-10": f10,
    "F-37": deepcopy(partial_objects["F-37"]),
    "F-73": f73,
    "F-108": deepcopy(partial_objects["F-108"]),
    "F-114": f114,
    "F-121": deepcopy(partial_objects["F-121"]),
    "F-128": deepcopy(partial_objects["F-128"]),
    "F-134": f134,
}

entity_sources = [partial, fr1, f03d]
entities = {}
for source in entity_sources:
    for key, value in (source.get("entities") or {}).items():
        entities.setdefault(key, deepcopy(value))

doc = {
    "batch": {
        "batch_id": "batch-01",
        "role": "integration owner — full Batch-1 adjudicated construction",
        "encoding_name": "Full Batch-1 adjudicated encoding",
        "information_state": "post_authoritative_adjudication + pre_G3",
        "authority": (
            "Methodological Constitution v1.5; Economic Reconstruction Coding Manual "
            "Addendum v1.5; P-13, P-14, P-15, P-16 and P-17; PH-F114-1/2"
        ),
        "constructed_from": [
            "database/staging/batch_01_adjudicated.yaml — accepted five-record K-3 construction",
            "database/staging/batch_01_f03_post_review_canonical_d.yaml — governed F-03 state D",
            "database/staging/batch_01_fr1.yaml — adjudicated source payloads for formerly held-out records",
            "database/migrations/BATCH_01_P16_OPERATIONAL_ADJUDICATION.md — F-03/F-73 strict Vehicle results",
            "database/migrations/BATCH_01_P17_OPERATIONAL_ADJUDICATION.md — F-10 return attribution",
            "database/migrations/BATCH_01_F114_HUMAN_ADJUDICATION_OUTCOME.md — PH-F114-1/2",
        ],
        "blind_reader_input_used": False,
        "new_research_performed": False,
        "records_authorised": list(records),
        "records_encoded": list(records) + ["F-118"],
        "records_held_out": [],
        "promotion_status": "none; staging only; G3 not run",
        "corpus_level_claims": "none",
    },
    "entities": entities,
    "objects": list(records.values()),
    "rejected_candidates": deepcopy(partial.get("rejected_candidates") or []),
}

OUTPUT.write_text(
    "# Batch 1 — FULL ADJUDICATED ENCODING\n"
    "# STATUS: STAGING — complete ten-record construction; not promoted; G3 not run.\n"
    "# Generated deterministically by database/migrations/build_full_batch_01.py.\n\n"
    + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=100),
    encoding="utf-8",
)
