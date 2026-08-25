#!/usr/bin/env python3
"""
V1 Minimum Model — candidate validation rules (Pilot v2)

STATUS: PILOT CANDIDATE — NON-CANONICAL.
These are candidate rules proposed alongside database/schema/minimum_v1_model_candidate.md.
They are not a production validator and they do not define the canonical model.

Run:  python3 database/schema/v1_pilot_validation.py
      (exit code 0 = no violations)

Rules implemented (Pilot v2 brief §12):
  R1  qualification: qualifies cannot coexist with a B2 condition that is not_met or unresolved
  R2  B2.1 must be consistent with Object-class evidence
  R3  a `terms` Nature Relationship cannot carry a Nature Payer
  R4  Objects cannot appear as Leg endpoints
  R5  none / unknown / not_applicable / unresolved remain semantically distinct
  R6  conventional (B4) revenue cannot become Nature revenue because the Object qualifies
  R7  legacy anchor / quadrant / mismatch cannot drive canonical classification
Structural checks:
  S1  every Leg carries from_entity, to_entity and object_uid, and object_uid matches its Object
  S2  every entity_ref resolves in the entity registry
  S3  every leg_id is unique; every engine/attribution leg reference resolves
  S4  monetary Amounts and non-monetary Quantities are not interchanged
  S5  rejected candidates carry a rejection rule, a basis and no Legs
"""

import sys
import pathlib
import yaml

DOC = pathlib.Path(__file__).resolve().parents[1] / "staging" / "v1_pilot_reencoded.yaml"

B2_KEYS = [
    "b2_1_identifiable_object",
    "b2_2_relationship_evidenced",
    "b2_3_nature_object_as_such",
    "b2_4_receiving_side",
]

FUNCTIONS = {"capital_in", "capital_return", "revenue_in",
             "capital_deployment", "risk_cover", "contractual_term"}

NATURE_REL = {"existence", "terms", "none", "unclear"}
PAYER_STATES = {"identified", "class_identified", "unknown", "none",
                "not_applicable", "self"}
REALISATION = {"prospective", "contracted", "realised", "continuing",
               "not_realised", "unresolved"}
CONDITIONALITY = {"none", "performance", "risk_event", "unresolved"}
RETURN_EXPECTATION = {"market", "concessional", "none", "unresolved"}

# Engines whose object is a conventional (B4) product or service. Rule R6.
CONVENTIONAL_ENGINES = {"land_resource_production", "conventional_operating_revenue"}

MONETARY_TYPES = {
    "vehicle_size", "capital_target", "capital_committed", "capital_raised",
    "capital_deployed", "realised_payment", "realised_revenue",
    "contracted_future_payment", "designated_allocation",
    "guarantee_or_risk_exposure", "asset_value", "mechanism_market_volume",
    "mobilised_capital",
    # Data Model additions (Pilot v2) — F8 semantic principle preserved
    "projected_revenue", "expected_financing", "expected_deployment",
    "unresolved",
}
QUANTITY_TYPES = {
    "contracted_delivery_volume", "issuable_unit_inventory",
    "physical_asset_stock", "area_under_management", "area_under_covenant",
    "target_area", "target_outcome_volume", "platform_coverage",
}

# Legacy field names that must never appear as canonical fields. `confidence` and
# `status` are deliberately EXCLUDED: they are legitimate canonical names (evidence
# confidence; sibling-object status) that merely collide with legacy field names.
# R7 is about legacy CLASSIFICATION driving canonical classification, not about
# name collisions.
LEGACY_ONLY_KEYS = {"anchor", "quadrant", "mismatch_prefix", "mismatch",
                    "nature_thesis", "market_role", "enabler_ref", "scope"}

violations = []


def v(rule, where, msg):
    violations.append(f"[{rule}] {where}: {msg}")


def walk_keys(node, path=""):
    """Yield (path, key, value) for every mapping key in the tree."""
    if isinstance(node, dict):
        for k, val in node.items():
            yield path, k, val
            yield from walk_keys(val, f"{path}/{k}")
    elif isinstance(node, list):
        for i, val in enumerate(node):
            yield from walk_keys(val, f"{path}[{i}]")


def main():
    doc = yaml.safe_load(DOC.read_text(encoding="utf-8"))
    entities = doc.get("entities") or {}
    objects = doc.get("objects") or []
    rejected = doc.get("rejected_candidates") or []

    object_uids = {o["object_uid"] for o in objects}
    seen_leg_ids = set()

    for o in objects:
        uid = o["object_uid"]
        q = o.get("qualification") or {}
        states = {k: (q.get(k) or {}).get("state") for k in B2_KEYS}
        verdict = q.get("qualification")

        # ---- R1 -------------------------------------------------------
        if verdict == "qualifies" and any(s != "met" for s in states.values()):
            v("R1", uid, f"qualifies with B2 states {states}")
        derived = ("qualifies" if all(s == "met" for s in states.values())
                   else "does_not_qualify" if "not_met" in states.values()
                   else "unresolved")
        if verdict != derived:
            v("R1", uid, f"qualification {verdict!r} != derived {derived!r}")

        # ---- R2 -------------------------------------------------------
        oc = o.get("object_class")
        b21 = states["b2_1_identifiable_object"]
        if b21 == "met" and oc not in {"vehicle", "mechanism"}:
            v("R2", uid, f"b2_1 met but object_class={oc!r}")
        if b21 == "not_met" and oc != "neither":
            v("R2", uid, f"b2_1 not_met but object_class={oc!r}")
        if b21 == "unresolved" and oc != "unresolved":
            v("R2", uid, f"b2_1 unresolved but object_class={oc!r}")

        # ---- Legs -----------------------------------------------------
        for leg in (o.get("legs") or []):
            lid = leg.get("leg_id", "<no id>")
            where = f"{uid}/{lid}"

            # ---- S3 ---------------------------------------------------
            if lid in seen_leg_ids:
                v("S3", where, "duplicate leg_id")
            seen_leg_ids.add(lid)

            # ---- S1 ---------------------------------------------------
            for req in ("from_entity", "to_entity", "object_uid", "function"):
                if req not in leg:
                    v("S1", where, f"missing {req}")
            if leg.get("object_uid") != uid:
                v("S1", where, f"object_uid {leg.get('object_uid')!r} != {uid!r}")
            if leg.get("function") not in FUNCTIONS:
                v("S1", where, f"unknown function {leg.get('function')!r}")

            # ---- R4 : Objects are never endpoints ---------------------
            for side in ("from_entity", "to_entity"):
                ep = leg.get(side) or {}
                ref = ep.get("entity_ref")
                if ref in object_uids:
                    v("R4", where, f"{side} uses Object uid {ref!r} as an endpoint")
                if ref is not None and ref not in entities:
                    v("S2", where, f"{side} entity_ref {ref!r} not in registry")
                ident = ep.get("identity")
                if ident not in {"identified", "class_identified", "unknown"}:
                    v("S1", where, f"{side} identity {ident!r} invalid")
                if ident == "identified" and not ref:
                    v("S1", where, f"{side} identified but no entity_ref")
                if ident == "class_identified" and not ep.get("entity_class"):
                    v("S1", where, f"{side} class_identified but no entity_class")

            # ---- R5 : vocabularies stay distinct ----------------------
            nr = leg.get("nature_relationship")
            if nr not in NATURE_REL:
                v("R5", where, f"nature_relationship {nr!r} outside vocabulary")
            if leg.get("realisation") not in REALISATION:
                v("R5", where, f"realisation {leg.get('realisation')!r} outside vocabulary")
            if leg.get("conditionality") not in CONDITIONALITY:
                v("R5", where, f"conditionality {leg.get('conditionality')!r} outside vocabulary")
            if leg["function"] == "capital_in":
                re_ = leg.get("return_expectation")
                if re_ not in RETURN_EXPECTATION:
                    v("R5", where, f"return_expectation {re_!r} outside vocabulary")

            # ---- R3 : terms carries no Nature Payer -------------------
            payer = leg.get("payer")
            if nr == "terms":
                if not payer or payer.get("payer_state") != "not_applicable":
                    v("R3", where, "terms relationship without payer_state=not_applicable")
                elif any(k in payer for k in ("payer_entity", "payer_class")):
                    v("R3", where, "terms relationship carries a payer identity")
            if nr == "none" and payer and payer.get("payer_state") not in {None, "not_applicable"}:
                v("R3", where, f"`none` relationship carries payer_state={payer.get('payer_state')!r}")
            if payer and payer.get("payer_state") not in PAYER_STATES:
                v("R5", where, f"payer_state {payer.get('payer_state')!r} outside vocabulary")

            # ---- R6 : B4 conventional revenue stays non-Nature --------
            # A conventional (B4) engine may sit at `none` (ordinary commercial
            # revenue inside a qualifying Object) or at `terms` (Nature affects the
            # financial terms of that relationship, C3/C4). It may NEVER be
            # `existence`: that would make conventional revenue a Nature payment
            # because the Object qualifies, which B4/B5/B8 forbid.
            eng = leg.get("economic_engine")
            if eng in CONVENTIONAL_ENGINES and nr not in {"none", "terms"}:
                v("R6", where, f"conventional engine {eng!r} with nature_relationship={nr!r}")

            # ---- S4 : Amounts vs Quantities ---------------------------
            amt = leg.get("amount")
            if isinstance(amt, dict):
                et = amt.get("economic_type")
                if et is not None and et not in MONETARY_TYPES:
                    v("S4", where, f"amount.economic_type {et!r} not a monetary type")
                if "unit" in amt and amt.get("currency") is None and amt.get("value") is not None:
                    v("S4", where, "amount carries a non-monetary unit; use `quantity`")
            qty = leg.get("quantity")
            if isinstance(qty, dict):
                qt = qty.get("quantity_type")
                if qt is not None and qt not in QUANTITY_TYPES:
                    v("S4", where, f"quantity.quantity_type {qt!r} unknown")
                if "currency" in qty:
                    v("S4", where, "quantity carries a currency; use `amount`")

        # ---- S3 : engine / attribution leg refs resolve ---------------
        leg_ids = {l.get("leg_id") for l in (o.get("legs") or [])}
        for eng in (o.get("economic_engines") or []):
            for ref in (eng.get("legs") or []):
                if ref not in leg_ids:
                    v("S3", uid, f"economic_engine references unknown leg {ref!r}")
        for ir in (o.get("investor_return") or []):
            for ref in (ir.get("legs") or []):
                if ref not in leg_ids:
                    v("S3", uid, f"investor_return references unknown leg {ref!r}")
        for nm in (o.get("nature_market_relationships") or []):
            for ref in (nm.get("affected_legs") or []):
                if ref not in leg_ids:
                    v("S3", uid, f"nature_market relationship references unknown leg {ref!r}")

        # ---- Object-level Quantities ---------------------------------
        for qty in (o.get("quantities") or []):
            if qty.get("quantity_type") not in QUANTITY_TYPES:
                v("S4", uid, f"quantity_type {qty.get('quantity_type')!r} unknown")
            if "currency" in qty:
                v("S4", uid, "object quantity carries a currency")

        # ---- R7 : legacy fields never govern --------------------------
        snap = o.get("legacy_snapshot") or {}
        for path, key, _ in walk_keys({k: val for k, val in o.items()
                                       if k != "legacy_snapshot"}):
            if key in LEGACY_ONLY_KEYS:
                v("R7", uid, f"legacy field {key!r} appears outside legacy_snapshot at {path}")
        if snap and not isinstance(snap, dict):
            v("R7", uid, "legacy_snapshot is not a mapping")

    # ---- S5 : rejected candidates -------------------------------------
    for rc in rejected:
        cid = rc.get("candidate_uid", "<no id>")
        for req in ("rejection_rule", "rejection_basis", "legacy_lineage"):
            if req not in rc:
                v("S5", cid, f"missing {req}")
        if rc.get("legs"):
            v("S5", cid, "rejected candidate carries Legs")
        if cid in object_uids:
            v("S5", cid, "rejected candidate also present as an Object")
        for nf in (rc.get("negative_findings") or []):
            if "verification" not in nf:
                v("S5", cid, f"negative finding {nf.get('finding_type')!r} without a verification block")

    # ---- report --------------------------------------------------------
    print(f"objects: {len(objects)}   rejected candidates: {len(rejected)}   "
          f"entities: {len(entities)}   legs: {sum(len(o.get('legs') or []) for o in objects)}")
    if violations:
        print(f"\nVIOLATIONS: {len(violations)}")
        for line in violations:
            print("  -", line)
        return 1
    print("\nVIOLATIONS: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
