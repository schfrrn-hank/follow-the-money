#!/usr/bin/env python3
"""
V1 Migration Gate — mandatory validation for the frozen Minimum V1 Model

STATUS: MANDATORY GATE (Product Decision P-06, 2026-08-26).
Enforces the machine-checkable rules of:
    database/schema/MINIMUM_V1_MODEL_v1.0.md   (FROZEN internal v1.2)
    database/schema/V1_CODING_MANUAL_v1.0.md   (FROZEN internal v1.2)

No record enters canonical data (database/source/) without a clean run.
Run it per batch as specified in database/migrations/V1_MIGRATION_QA_PROTOCOL.md.

Run:  python3 database/schema/v1_migration_gate.py [FILE ...]
      Defaults to the pilot staging file when no path is given.
Exit: 0 = no violations · 1 = violations found · 2 = the file could not be read

IMPORTANT ON REPORTING
    A clean run means exactly: "0 violations of implemented validation rules."
    It is NOT evidence that the Coding Manual was followed, and it is NOT a
    quality claim. Most Coding Manual rules are judgements about evidence and
    are not machine-checkable; a record can pass every rule here and still be
    wrong about its evidence. CM-93 fixes the permitted phrasing.
    Passing this gate is a precondition for publication, never a warrant for it.

Rules implemented
  R1   qualification: Vehicles require all four B2 conditions met; Mechanisms
       require B2.1-B2.3 met and governed B2.4 not_applicable; the recorded
       verdict must equal the class/path derivation
  R1A  not_applicable is permitted only on B2.4 for an established Mechanism
       and never on B2.1-B2.3 or a Vehicle/unresolved Object path
  R2   b2_1 must be consistent with object_class
  R2b  b2_3 met requires b2_2 met  (cannot assess the object of a relationship
       that is not established)
  R3   a `terms` relationship carries payer_state not_applicable and no payer
       identity; a `none` relationship carries NO payer block at all
  R4   no Object uid may appear as a Leg endpoint
  R5   controlled fields stay inside their vocabularies; none/unknown/
       not_applicable/unresolved remain distinct
  R6   a conventional (B4) revenue source may be `none` or `terms`, never
       `existence`
  R7   legacy anchor/quadrant/mismatch/nature_thesis/market_role/enabler_ref/
       scope may not appear outside legacy_snapshot
  R8   record_level_only evidence caps confidence at medium          (v3, §4)
  R9   attributable_to_specific_engine requires a distinct identified return
       form, identified canonical engine, allowed link_basis and structurally
       present support for human adjudication                         (P-17)
  R10  b2_2 met requires at least one qualification_support that resolves to a
       Leg of the right function or to a designated allocation        (v3, §9)
  R11  b2_3 met requires at least one qualification_support whose Nature
       Relationship is `existence`, or a designated allocation        (v3, §9)
  R12  strict Vehicle test: b2_4 met requires an eligible B2.3 path, an
       established own entity, party match and separately structured
       directional evidence; endpoint match is never directional proof (P-16)
  R12M positive Mechanism applicability: b2_4 not_applicable requires B2.1-
       B2.3 met, same-path support, a basis and structurally valid evidence;
       the machine checks structure, while human adjudication establishes the
       common rule system and organising function
  R13  no circular qualification: every `existence` relationship carries an
       independent_evidence_basis                                     (v3, §9)
  R14  capital_return legs must be reflected in the Object's investor_return
       representation                                                 (v3, §10)
  R15  capital_deployment legs carry a deployment_class, and a payer block only
       where the deployment_class permits one                         (v3, §11)
  R16  contractual_term legs carry `binds` and never an amount        (v3, §10)
  R17  material derived states expose a derivation basis              (v3, §10)
  R18  a payer block with a time-sensitive claim carries a time_basis where the
       relationship state is not prospective                          (v3, §12)
  R19  every designated allocation records the P-07 boundary test: a valid
       narrower_financing_boundary, a boundary_test_basis, a resolvable
       narrower_boundary_object_uid where one is identified, a consistent
       qualifying_level, and no qualification resting on an unresolved
       boundary                                                    (freeze, P-07)
  R20  the P-07 attribution prohibition is declared and observed: the
       prohibition asserted, a bounded_scope_note present, the allocation
       amount typed designated_allocation, and no vehicle-level aggregate
       carried as the Object's own amount                          (freeze, P-07)

Structural checks
  S1   Leg completeness and Object association; known function
  S2   entity_refs resolve in the registry
  S3   ids unique; engine/attribution/market cross-references resolve
  S4   monetary Amounts and non-monetary Quantities are not interchanged
  S5   rejected candidates carry a rule, a basis and no Legs
  S6   economic_support entries are typed and only earned revenue carries a
       revenue_source                                                 (v3, §7)
  S7   designated_allocation structural completeness and Object association
                                                                  (freeze, P-07)
"""

import sys
import pathlib
import yaml

VALIDATOR_SEMANTICS_VERSION = "v1.1-p19-b2.4-mechanism-na"

DEFAULT_DOC = pathlib.Path(__file__).resolve().parents[1] / "staging" / "v1_pilot_reencoded.yaml"

B2_KEYS = ["b2_1_identifiable_object", "b2_2_relationship_evidenced",
           "b2_3_nature_object_as_such", "b2_4_receiving_side"]
B2_APPLICABLE_STATES = {"met", "not_met", "unresolved"}
B2_4_STATES = B2_APPLICABLE_STATES | {"not_applicable"}

FUNCTIONS = {"capital_in", "capital_return", "revenue_in",
             "capital_deployment", "risk_cover", "contractual_term"}
NATURE_REL = {"existence", "terms", "none", "unclear"}
PAYER_STATES = {"identified", "class_identified", "unknown", "none",
                "not_applicable", "self"}
REALISATION = {"prospective", "contracted", "realised", "continuing",
               "not_realised", "unresolved"}
CONDITIONALITY = {"none", "performance", "risk_event", "unresolved"}
RETURN_EXPECTATION = {"market", "concessional", "none", "unresolved"}
IDENTITY = {"identified", "class_identified", "unknown"}

SUPPORT_TYPES = {"earned_revenue_or_payment", "non_return_public_funding",
                 "philanthropic_grant", "other_evidenced_support"}
REVENUE_SOURCES = {"credit_service", "land_resource_production", "carbon_payment",
                   "biodiversity_payment", "ecosystem_service_payment",
                   "commercial_operating_revenue", "asset_appreciation",
                   "fee_revenue", "other_evidenced", "unclear"}
CONVENTIONAL_SOURCES = {"land_resource_production", "commercial_operating_revenue",
                        "credit_service"}
INVESTOR_RETURN_FORMS = {"fund_distribution", "coupon", "outcome_linked_payment",
                         "no_financial_return", "unresolved"}
ATTRIBUTION_STATES = {"attributable_to_specific_engine",
                      "attributable_to_multiple_engines_allocation_undisclosed",
                      "supported_by_general_vehicle_economics",
                      "not_applicable", "unresolved"}
ATTRIBUTION_LINK_BASES = {"explicit_evidence", "instrument_mechanics",
                          "not_established", "not_applicable"}
DEPLOYMENT_CLASSES = {"ordinary_return_seeking_deployment",
                      "non_return_capital_funding_qualifying_activity",
                      "procurement_payment_in_substance",
                      "downstream_movement_of_identified_nature_payment"}
# Only these deployment classes may carry a payer identity (CM-22 cases B and C).
DEPLOYMENT_PAYER_ALLOWED = {"non_return_capital_funding_qualifying_activity",
                            "procurement_payment_in_substance"}

MONETARY_TYPES = {
    "vehicle_size", "capital_target", "capital_committed", "capital_raised",
    "capital_deployed", "realised_payment", "realised_revenue",
    "contracted_future_payment", "designated_allocation",
    "guarantee_or_risk_exposure", "asset_value", "mechanism_market_volume",
    "mobilised_capital", "projected_revenue", "expected_financing",
    "expected_deployment", "unresolved",
}
QUANTITY_TYPES = {
    "contracted_delivery_volume", "issuable_unit_inventory",
    "physical_asset_stock", "area_under_management", "area_under_covenant",
    "target_area", "target_outcome_volume", "platform_coverage",
}
AGGREGATION_BOUNDARIES = {"at_entry", "at_delivery"}

# P-07 (R19/R20): allocation scope.
ALLOCATION_BOUNDARY_STATES = {"identified", "not_identifiable", "unresolved"}
# Amounts that describe the whole vehicle or its manager. An Object qualifying
# through a designated allocation may not carry one as its own amount.
VEHICLE_LEVEL_AGGREGATES = {"vehicle_size", "capital_target", "capital_committed",
                            "capital_raised", "mechanism_market_volume"}

# R7: legacy classification names. `confidence` and `status` are deliberately
# excluded — they are legitimate canonical names that merely collide.
LEGACY_ONLY_KEYS = {"anchor", "quadrant", "mismatch_prefix", "mismatch",
                    "nature_thesis", "market_role", "enabler_ref", "scope"}

# R17: derived states that materially affect a Product claim.
MATERIAL_DERIVED = {"qualifying_payment_state", "mixed_economics"}

violations = []


def v(rule, where, msg):
    violations.append(f"[{rule}] {where}: {msg}")


def walk_keys(node, path=""):
    if isinstance(node, dict):
        for k, val in node.items():
            yield path, k, val
            yield from walk_keys(val, f"{path}/{k}")
    elif isinstance(node, list):
        for i, val in enumerate(node):
            yield from walk_keys(val, f"{path}[{i}]")


def evidence_pointers(node):
    if isinstance(node, dict):
        if "linkage" in node and "source_ref" in node:
            yield node
        for val in node.values():
            yield from evidence_pointers(val)
    elif isinstance(node, list):
        for val in node:
            yield from evidence_pointers(val)


def structurally_valid_evidence(items):
    """Evidence presence only; never a semantic judgement about its contents."""
    return isinstance(items, list) and bool(items) and all(
        isinstance(item, dict)
        and bool(str(item.get("source_ref") or "").strip())
        and bool(str(item.get("linkage") or "").strip())
        for item in items
    )


def allocation_r12_eligible(alloc, uid, object_uids):
    """P-14/P-07 structural antecedents for an allocation used as a P-16 path."""
    if not isinstance(alloc, dict):
        return False
    if any(not alloc.get(key) for key in (
            "allocation_id", "basis", "what_is_allocated", "nature_object")):
        return False
    if alloc.get("object_uid") != uid or not structurally_valid_evidence(alloc.get("evidence")):
        return False
    boundary = alloc.get("allocation_boundary")
    if not isinstance(boundary, dict):
        return False
    narrower = boundary.get("narrower_financing_boundary")
    if narrower not in {"identified", "not_identifiable"}:
        return False
    if not str(boundary.get("boundary_test_basis") or "").strip():
        return False
    if boundary.get("vehicle_level_attribution_prohibited") is not True:
        return False
    if not str(boundary.get("bounded_scope_note") or "").strip():
        return False
    if narrower == "not_identifiable":
        return boundary.get("qualifying_level") == "parent_vehicle"
    ref = boundary.get("narrower_boundary_object_uid")
    return bool(ref and ref in object_uids
                and boundary.get("qualifying_level") == "narrower_structure")


def main(path=None):
    global violations
    violations = []
    path = pathlib.Path(path) if path else DEFAULT_DOC
    try:
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        print(f"CANNOT READ {path}: {exc}", file=sys.stderr)
        return 2
    if not isinstance(doc, dict):
        print(f"CANNOT READ {path}: top level is not a mapping", file=sys.stderr)
        return 2
    print(f"gate: {path}")
    entities = doc.get("entities") or {}
    objects = doc.get("objects") or []
    rejected = doc.get("rejected_candidates") or []
    object_uids = {o["object_uid"] for o in objects}
    seen_leg_ids = set()

    # ---- R8 : evidence confidence cap (whole document) ------------------
    for ptr in evidence_pointers(doc):
        if ptr.get("linkage") == "record_level_only" and ptr.get("confidence") == "high":
            v("R8", ptr.get("source_ref", "?"),
              "record_level_only evidence cannot support confidence: high")

    for o in objects:
        uid = o["object_uid"]
        q = o.get("qualification") or {}
        states = {k: (q.get(k) or {}).get("state") for k in B2_KEYS}
        verdict = q.get("qualification")
        legs = o.get("legs") or []
        leg_by_id = {l.get("leg_id"): l for l in legs}
        alloc = o.get("designated_allocation")
        alloc_id = alloc.get("allocation_id") if isinstance(alloc, dict) else None

        oc = o.get("object_class")
        b21, b22, b23, b24 = (states[k] for k in B2_KEYS)

        # ---- R1 / R1A --------------------------------------------------
        for key in B2_KEYS[:3]:
            if states[key] not in B2_APPLICABLE_STATES:
                v("R1A", uid, f"{key} state {states[key]!r} outside applicable B2 vocabulary; "
                               "not_applicable is authorised only for Mechanism B2.4")
        if b24 not in B2_4_STATES:
            v("R1A", uid, f"b2_4 state {b24!r} outside B2.4 vocabulary")
        if b24 == "not_applicable" and oc != "mechanism":
            v("R1A", uid, f"b2_4 not_applicable prohibited for object_class={oc!r}; "
                           "only an established Mechanism path may use it")
        if b24 == "met" and oc == "mechanism":
            v("R1A", uid, "Mechanism b2_4 may not use met as a machine convention; "
                           "use not_applicable only after the positive applicability rule passes")

        # The positive Mechanism rule is completed after support resolution
        # below. Initialise false so no vocabulary value is treated as truthy.
        mechanism_na_candidate = oc == "mechanism" and b24 == "not_applicable"
        mechanism_na_valid = False

        # ---- R2 / R2b --------------------------------------------------
        if b21 == "met" and oc not in {"vehicle", "mechanism"}:
            v("R2", uid, f"b2_1 met but object_class={oc!r}")
        if b21 == "not_met" and oc != "neither":
            v("R2", uid, f"b2_1 not_met but object_class={oc!r}")
        if b21 == "unresolved" and oc != "unresolved":
            v("R2", uid, f"b2_1 unresolved but object_class={oc!r}")
        if b23 == "met" and b22 != "met":
            v("R2b", uid, "b2_3 met while b2_2 is not met — cannot assess the object "
                          "of a relationship that is not established")

        # ---- R10 / R11 / R12 : qualification support --------------------
        def support_items(key):
            refs = (q.get(key) or {}).get("qualification_support") or []
            out = []
            for r in refs:
                if r in leg_by_id:
                    out.append(("leg", leg_by_id[r]))
                elif alloc_id and r == alloc_id:
                    out.append(("allocation", alloc))
                else:
                    v("S3", uid, f"{key} qualification_support {r!r} does not resolve")
            return out

        if mechanism_na_candidate:
            b24_block = q.get("b2_4_receiving_side") or {}
            b23_refs = set((q.get("b2_3_nature_object_as_such") or {}).get(
                "qualification_support") or [])
            b24_refs = set(b24_block.get("qualification_support") or [])
            b24_items = support_items("b2_4_receiving_side")
            basis_present = bool(str(b24_block.get("basis") or "").strip())
            evidence_present = structurally_valid_evidence(b24_block.get("evidence"))
            same_path = bool(b24_refs) and b24_refs.issubset(b23_refs) and bool(b24_items)
            prerequisite_states_met = b21 == b22 == b23 == "met"
            mechanism_na_valid = all((prerequisite_states_met, basis_present,
                                      evidence_present, same_path))
            if not prerequisite_states_met:
                v("R12M", uid, "Mechanism b2_4 not_applicable requires B2.1-B2.3 all met; "
                                "missing, insufficient or conflicting evidence remains unresolved")
            if not basis_present:
                v("R12M", uid, "Mechanism b2_4 not_applicable requires a positive "
                                "inapplicability basis")
            if not evidence_present:
                v("R12M", uid, "Mechanism b2_4 not_applicable requires structurally valid "
                                "evidence for Mechanism classification and organising function")
            if not same_path:
                v("R12M", uid, "Mechanism b2_4 not_applicable must cite resolvable support "
                                "from the same qualifying B2.3 path")

        vehicle_qualifies = oc == "vehicle" and all(
            states[key] == "met" for key in B2_KEYS)
        mechanism_qualifies = (
            oc == "mechanism" and b21 == b22 == b23 == "met"
            and b24 == "not_applicable" and mechanism_na_valid)
        required_states = [b21, b22, b23, b24]
        derived = ("qualifies" if vehicle_qualifies or mechanism_qualifies
                   else "does_not_qualify" if "not_met" in required_states
                   else "unresolved")
        if verdict != derived:
            v("R1", uid, f"qualification {verdict!r} != derived {derived!r} "
                         f"for object_class={oc!r} and B2 states {states}")

        if b22 == "met":
            items = support_items("b2_2_relationship_evidenced")
            if not items:
                v("R10", uid, "b2_2 met with no resolvable qualification_support")
            for kind, item in items:
                if kind == "leg" and item.get("function") not in {
                        "revenue_in", "capital_in", "contractual_term",
                        "capital_deployment", "risk_cover"}:
                    v("R10", uid, f"b2_2 support {item.get('leg_id')} has function "
                                  f"{item.get('function')!r}, which cannot evidence a "
                                  "payment, allocation or contractual term")
        if b23 == "met":
            items = support_items("b2_3_nature_object_as_such")
            if not items:
                v("R11", uid, "b2_3 met with no resolvable qualification_support")
            ok = any(kind == "allocation" or item.get("nature_relationship") == "existence"
                     for kind, item in items)
            if items and not ok:
                v("R11", uid, "b2_3 met but no supporting relationship carries "
                              "nature_relationship: existence and no designated allocation")
        if b24 == "met" and oc == "vehicle":
            ve = o.get("vehicle_entity")
            b23_items = support_items("b2_3_nature_object_as_such")
            eligible_legs = [item for kind, item in b23_items
                             if kind == "leg"
                             and item.get("nature_relationship") == "existence"]
            eligible_allocation = any(
                kind == "allocation" and allocation_r12_eligible(item, uid, object_uids)
                for kind, item in b23_items)
            eligible_refs = [leg.get("leg_id") for leg in eligible_legs]
            if eligible_allocation:
                eligible_refs.append(alloc_id)

            if not eligible_refs:
                v("R12_MISSING_QUALIFYING_PATH", uid,
                  "b2_4 met but no B2.3-establishing existence Leg or valid designated "
                  "allocation resolves; B2.2 support is not a fallback")
            if not ve or str(ve).strip().lower() in {"unresolved", "unknown", "null"}:
                v("R12_MISSING_VEHICLE_ENTITY", uid,
                  "b2_4 met but the Vehicle's own entity is missing or unresolved; the "
                  "strict Vehicle test cannot be skipped")
            ve_resolves = bool(ve and ve in entities)

            # Endpoint matching proves party identity only. For a structurally valid
            # allocation, the existing allocation/object evidence is the only available
            # entity-linkage representation; no synthetic endpoint is created.
            leg_entity_match = ve_resolves and any(
                (leg.get("to_entity") or {}).get("entity_ref") == ve
                or (leg.get("from_entity") or {}).get("entity_ref") == ve
                for leg in eligible_legs)
            allocation_entity_match = bool(
                ve_resolves and eligible_allocation
                and structurally_valid_evidence(alloc.get("evidence")))
            entity_match = leg_entity_match or allocation_entity_match
            if ve and eligible_refs and not entity_match:
                v("R12_ENTITY_MATCH_FAILED", uid,
                  f"vehicle_entity {ve!r} does not match any eligible B2.3 path; "
                  f"checked {eligible_refs!r}")

            b24_block = q.get("b2_4_receiving_side") or {}
            directional_evidence_present = (
                bool(str(b24_block.get("basis") or "").strip())
                and structurally_valid_evidence(b24_block.get("evidence")))
            if eligible_refs and ve and entity_match and not directional_evidence_present:
                v("R12_DIRECTIONAL_EVIDENCE_MISSING", uid,
                  "entity/path match is present but endpoint or party status is insufficient; "
                  "separate structurally valid receiving, organising or intermediation "
                  "evidence must be present for human adjudication")

        # ---- S7 / R19 / R20 : designated allocation scope (P-07) --------
        if isinstance(alloc, dict):
            for req in ("allocation_id", "object_uid", "basis", "what_is_allocated",
                        "nature_object", "allocation_boundary", "evidence"):
                if req not in alloc:
                    v("S7", uid, f"designated_allocation missing {req}")
            if alloc.get("object_uid") not in (None, uid):
                v("S7", uid, f"designated_allocation.object_uid "
                             f"{alloc.get('object_uid')!r} != {uid!r}")

            ab = alloc.get("allocation_boundary")
            if not isinstance(ab, dict):
                v("R19", uid, "designated_allocation without an allocation_boundary "
                              "(P-07 boundary test not run or not recorded)")
            else:
                nfb = ab.get("narrower_financing_boundary")
                if nfb not in ALLOCATION_BOUNDARY_STATES:
                    v("R19", uid, f"narrower_financing_boundary {nfb!r} invalid")
                if not str(ab.get("boundary_test_basis") or "").strip():
                    v("R19", uid, "allocation_boundary without a boundary_test_basis — "
                                  "the test is recorded even when it finds nothing")
                if nfb == "identified":
                    ref = ab.get("narrower_boundary_object_uid")
                    if not ref:
                        v("R19", uid, "narrower_financing_boundary identified without "
                                      "narrower_boundary_object_uid")
                    elif ref not in object_uids:
                        v("R19", uid, f"narrower_boundary_object_uid {ref!r} does not resolve")
                    elif ab.get("qualifying_level") != "narrower_structure":
                        v("R19", uid, "a narrower boundary is identified but qualifying_level "
                                      "is not narrower_structure")
                if nfb == "not_identifiable" and ab.get("qualifying_level") != "parent_vehicle":
                    v("R19", uid, "no narrower boundary identifiable but qualifying_level "
                                  f"is {ab.get('qualifying_level')!r}")
                # R20: the attribution prohibition is declared, not assumed.
                if ab.get("vehicle_level_attribution_prohibited") is not True:
                    v("R20", uid, "allocation_boundary must assert "
                                  "vehicle_level_attribution_prohibited: true")
                if not str(ab.get("bounded_scope_note") or "").strip():
                    v("R20", uid, "allocation_boundary without a bounded_scope_note stating "
                                  "what the allocation may never be read as")
                # R19: an unsettled boundary may not carry qualification.
                if nfb == "unresolved" and alloc_id:
                    for key in ("b2_2_relationship_evidenced", "b2_3_nature_object_as_such"):
                        if alloc_id in ((q.get(key) or {}).get("qualification_support") or []):
                            v("R19", uid, f"{key} rests on an allocation whose financing "
                                          "boundary is unresolved — do not default upward")

            # R20: the allocation's own amount, and no vehicle-level aggregate.
            ma = alloc.get("monetary_amount") or {}
            if ma and ma.get("economic_type") != "designated_allocation":
                v("R20", uid, f"allocation monetary_amount.economic_type "
                              f"{ma.get('economic_type')!r} — an allocation amount is "
                              "designated_allocation and nothing else")
            for amt in (o.get("amounts") or []):
                if amt.get("economic_type") in VEHICLE_LEVEL_AGGREGATES:
                    v("R20", uid, f"Object carries a vehicle-level aggregate "
                                  f"({amt.get('economic_type')}) while qualifying through an "
                                  "allocation — no Vehicle-level capital, AUM, revenue or "
                                  "return may be attributed to Nature without separate evidence")

        # ---- Legs -------------------------------------------------------
        for leg in legs:
            lid = leg.get("leg_id", "<no id>")
            where = f"{uid}/{lid}"
            fn = leg.get("function")

            if lid in seen_leg_ids:
                v("S3", where, "duplicate leg_id")
            seen_leg_ids.add(lid)
            for req in ("from_entity", "to_entity", "object_uid", "function"):
                if req not in leg:
                    v("S1", where, f"missing {req}")
            if leg.get("object_uid") != uid:
                v("S1", where, f"object_uid {leg.get('object_uid')!r} != {uid!r}")
            if fn not in FUNCTIONS:
                v("S1", where, f"unknown function {fn!r}")

            # ---- R4 / S2 ------------------------------------------------
            for side in ("from_entity", "to_entity"):
                ep = leg.get(side) or {}
                ref = ep.get("entity_ref")
                if ref in object_uids:
                    v("R4", where, f"{side} uses Object uid {ref!r} as an endpoint")
                if ref is not None and ref not in entities:
                    v("S2", where, f"{side} entity_ref {ref!r} not in registry")
                if ep.get("identity") not in IDENTITY:
                    v("S1", where, f"{side} identity {ep.get('identity')!r} invalid")
                if ep.get("identity") == "identified" and not ref:
                    v("S1", where, f"{side} identified but no entity_ref")
                if ep.get("identity") == "class_identified":
                    if not ep.get("entity_class"):
                        v("S1", where, f"{side} class_identified but no entity_class")
                    if not ep.get("class_basis"):
                        v("R5", where, f"{side} class_identified without class_basis "
                                       "(CM-14: an evidenced class must say what constitutes it)")
                    if "class_confidence" in ep:
                        v("R5", where, f"{side} uses a class_confidence stopgap; use "
                                       "unknown + asserted_classes instead (CM-14)")

            # ---- R5 -----------------------------------------------------
            nr = leg.get("nature_relationship")
            if nr not in NATURE_REL:
                v("R5", where, f"nature_relationship {nr!r} outside vocabulary")
            if leg.get("realisation") not in REALISATION:
                v("R5", where, f"realisation {leg.get('realisation')!r} outside vocabulary")
            if leg.get("conditionality") not in CONDITIONALITY:
                v("R5", where, f"conditionality {leg.get('conditionality')!r} outside vocabulary")
            if fn == "capital_in" and leg.get("return_expectation") not in RETURN_EXPECTATION:
                v("R5", where, f"return_expectation {leg.get('return_expectation')!r} outside vocabulary")
            if fn == "capital_return" and leg.get("investor_return_form") not in INVESTOR_RETURN_FORMS:
                v("R5", where, f"investor_return_form {leg.get('investor_return_form')!r} outside vocabulary")
            if "support_type" in leg and leg["support_type"] not in SUPPORT_TYPES:
                v("S6", where, f"support_type {leg['support_type']!r} outside vocabulary")
            if "revenue_source" in leg:
                if leg["revenue_source"] not in REVENUE_SOURCES:
                    v("S6", where, f"revenue_source {leg['revenue_source']!r} outside vocabulary")
                if leg.get("support_type") != "earned_revenue_or_payment":
                    v("S6", where, "revenue_source is only valid on "
                                   "support_type: earned_revenue_or_payment")
            if "aggregation_boundary" in leg and leg["aggregation_boundary"] not in AGGREGATION_BOUNDARIES:
                v("R5", where, f"aggregation_boundary {leg['aggregation_boundary']!r} outside vocabulary")

            # ---- R3 -----------------------------------------------------
            payer = leg.get("payer")
            if nr == "terms":
                if not payer or payer.get("payer_state") != "not_applicable":
                    v("R3", where, "terms relationship without payer_state=not_applicable")
                elif any(k in payer for k in ("payer_entity", "payer_class")):
                    v("R3", where, "terms relationship carries a payer identity")
            if nr == "none" and payer:
                v("R3", where, "`none` relationship carries a payer block; do not create one "
                               "for schema completeness")
            if payer and payer.get("payer_state") not in PAYER_STATES:
                v("R5", where, f"payer_state {payer.get('payer_state')!r} outside vocabulary")

            # ---- R6 -----------------------------------------------------
            src = leg.get("revenue_source")
            if src in CONVENTIONAL_SOURCES and nr not in {"none", "terms"}:
                v("R6", where, f"conventional revenue_source {src!r} with nature_relationship={nr!r}")

            # ---- R13 : no circular qualification ------------------------
            if nr == "existence" and not leg.get("independent_evidence_basis"):
                v("R13", where, "`existence` relationship without independent_evidence_basis")

            # ---- R15 : deployment ---------------------------------------
            if fn == "capital_deployment":
                dc = leg.get("deployment_class")
                if dc not in DEPLOYMENT_CLASSES:
                    v("R15", where, f"deployment_class {dc!r} missing or outside vocabulary")
                if payer and payer.get("payer_state") not in {"not_applicable"} \
                        and dc not in DEPLOYMENT_PAYER_ALLOWED:
                    v("R15", where, f"deployment_class {dc!r} may not carry a substantive Payer")
                if dc == "downstream_movement_of_identified_nature_payment":
                    if not (payer or {}).get("upstream_payer_leg"):
                        v("R15", where, "downstream deployment without upstream_payer_leg "
                                        "(F11 — chain position must be preserved)")

            # ---- R16 : contractual_term ---------------------------------
            if fn == "contractual_term":
                if not leg.get("binds"):
                    v("R16", where, "contractual_term without `binds`")
                if "amount" in leg:
                    v("R16", where, "contractual_term carries an amount; it is not a payment")

            # ---- R18 : time-sensitive payer -----------------------------
            if payer and payer.get("payer_state") in {"identified", "class_identified", "self"}:
                if leg.get("realisation") in {"realised", "continuing", "contracted"} \
                        and "time_basis" not in payer:
                    v("R18", where, "a current Payer claim on a contracted or realised "
                                    "relationship requires a time_basis (E12)")

            # ---- S4 -----------------------------------------------------
            amt = leg.get("amount")
            if isinstance(amt, dict):
                et = amt.get("economic_type")
                if et is not None and et not in MONETARY_TYPES:
                    v("S4", where, f"amount.economic_type {et!r} not a monetary type")
                if "unit" in amt and amt.get("currency") is None and amt.get("value") is not None:
                    v("S4", where, "amount carries a non-monetary unit; use `quantity`")
            qty = leg.get("quantity")
            if isinstance(qty, dict):
                if qty.get("quantity_type") not in QUANTITY_TYPES:
                    v("S4", where, f"quantity.quantity_type {qty.get('quantity_type')!r} unknown")
                if "currency" in qty:
                    v("S4", where, "quantity carries a currency; use `amount`")

        # ---- R14 : capital_return reflected in investor_return ----------
        cr_legs = {l["leg_id"] for l in legs if l.get("function") == "capital_return"}
        ir_legs = set()
        support_by_engine = {}
        for es in (o.get("economic_support") or []):
            engine = es.get("revenue_source")
            if engine:
                support_by_engine.setdefault(engine, set()).update(es.get("legs") or [])
        for ir in (o.get("investor_return") or []):
            return_form = ir.get("form")
            if isinstance(return_form, (list, tuple, set)):
                v("R9_RETURN_FORMS_MERGED", uid,
                  "one investor_return item contains multiple explicitly represented forms; "
                  "keep each Investor Return form separate")
            if not isinstance(return_form, str) or return_form not in INVESTOR_RETURN_FORMS:
                v("R5", uid, f"investor_return.form {ir.get('form')!r} outside vocabulary")
            att = ir.get("attribution") or {}
            if att.get("state") not in ATTRIBUTION_STATES:
                v("R5", uid, f"attribution.state {att.get('state')!r} outside vocabulary")
            if att.get("link_basis") not in ATTRIBUTION_LINK_BASES:
                v("R9", uid, f"attribution.link_basis {att.get('link_basis')!r} missing or invalid")
            # ---- R9 -----------------------------------------------------
            if att.get("state") == "attributable_to_specific_engine":
                if not isinstance(return_form, str) or return_form in {"", "unresolved"}:
                    v("R9_RETURN_FORM_MISSING", uid,
                      "specific-engine attribution requires an identified canonical Investor "
                      "Return form")
                engines = att.get("engines") or []
                if not isinstance(engines, list):
                    engines = []
                canonical_engines = [engine for engine in engines if engine in REVENUE_SOURCES]
                if not engines or len(canonical_engines) != len(engines):
                    v("R9_ENGINE_MISSING", uid,
                      "specific-engine attribution requires at least one identified canonical "
                      f"economic engine; authored engines={engines!r}")
                if att.get("link_basis") not in {"explicit_evidence", "instrument_mechanics"}:
                    v("R9_LINK_BASIS_INVALID", uid,
                      "specific-engine attribution requires link_basis explicit_evidence or "
                      "instrument_mechanics")

                return_refs = ir.get("legs") or []
                resolved_return_legs = [leg_by_id[ref] for ref in return_refs if ref in leg_by_id]
                return_support_present = bool(resolved_return_legs) and all(
                    structurally_valid_evidence(leg.get("evidence"))
                    for leg in resolved_return_legs)
                engine_support_present = bool(canonical_engines) and all(
                    support_by_engine.get(engine) and all(
                        ref in leg_by_id
                        and structurally_valid_evidence(leg_by_id[ref].get("evidence"))
                        for ref in support_by_engine[engine])
                    for engine in canonical_engines)
                basis_present = bool(str(att.get("basis") or "").strip())
                if not (basis_present and return_support_present and engine_support_present):
                    v("R9_ATTRIBUTION_SUPPORT_MISSING", uid,
                      "specific-engine attribution lacks structurally present attribution basis, "
                      "resolvable return evidence, or matching authored engine support; presence "
                      "is only support for human adjudication, not machine proof of linkage")
            for ref in (ir.get("legs") or []):
                if ref not in leg_by_id:
                    v("S3", uid, f"investor_return references unknown leg {ref!r}")
                ir_legs.add(ref)
        missing = cr_legs - ir_legs
        if missing:
            v("R14", uid, f"capital_return legs not reflected in investor_return: {sorted(missing)}")

        # ---- S6 / S3 : economic support ---------------------------------
        for es in (o.get("economic_support") or []):
            if es.get("support_type") not in SUPPORT_TYPES:
                v("S6", uid, f"economic_support.support_type {es.get('support_type')!r} invalid")
            if es.get("support_type") == "earned_revenue_or_payment":
                if es.get("revenue_source") not in REVENUE_SOURCES:
                    v("S6", uid, f"earned revenue support without a valid revenue_source")
            elif "revenue_source" in es:
                v("S6", uid, "non-earned support carries a revenue_source")
            if not (es.get("legs") or []):
                v("S6", uid, "economic_support entry with no supporting relationship "
                             "(no authored Object-level support)")
            for ref in (es.get("legs") or []):
                if ref not in leg_by_id:
                    v("S3", uid, f"economic_support references unknown leg {ref!r}")
        for nm in (o.get("nature_market_relationships") or []):
            for ref in (nm.get("affected_legs") or []):
                if ref not in leg_by_id:
                    v("S3", uid, f"nature_market relationship references unknown leg {ref!r}")

        # ---- R17 : derivation basis on material derived states ----------
        dv = o.get("derived") or {}
        # A derived state that asserts nothing (`unresolved`, `not_applicable`)
        # carries no claim and therefore needs no derivation basis.
        NO_CLAIM = {None, False, "unresolved", "not_applicable", "unknown"}
        for key in MATERIAL_DERIVED:
            if key in dv and dv[key] not in NO_CLAIM and f"{key}_basis" not in dv:
                v("R17", uid, f"derived.{key} without {key}_basis")

        for qty in (o.get("quantities") or []):
            if qty.get("quantity_type") not in QUANTITY_TYPES:
                v("S4", uid, f"quantity_type {qty.get('quantity_type')!r} unknown")
            if "currency" in qty:
                v("S4", uid, "object quantity carries a currency")

        # ---- R7 ---------------------------------------------------------
        for path, key, _ in walk_keys({k: val for k, val in o.items()
                                       if k != "legacy_snapshot"}):
            if key in LEGACY_ONLY_KEYS:
                v("R7", uid, f"legacy field {key!r} outside legacy_snapshot at {path}")

    # ---- S5 : rejected candidates / entity-only outcomes ---------------
    for rc in rejected:
        cid = rc.get("candidate_uid", "<no id>")
        for req in ("rejection_rule", "rejection_basis", "legacy_lineage", "disposition"):
            if req not in rc:
                v("S5", cid, f"missing {req}")
        if rc.get("legs"):
            v("S5", cid, "rejected candidate carries Legs")
        if cid in object_uids:
            v("S5", cid, "rejected candidate also present as an Object")
        if rc.get("disposition") == "entity_retained_leaves_object_population":
            ent = rc.get("entity_retained")
            if not ent or ent not in entities:
                v("S5", cid, "entity_retained missing or not in the registry")
        for nf in (rc.get("negative_findings") or []):
            if "verification" not in nf:
                v("S5", cid, f"negative finding {nf.get('finding_type')!r} without verification")

    # ---- report ---------------------------------------------------------
    n_ptr = sum(1 for _ in evidence_pointers(doc))
    print(f"objects: {len(objects)}   rejected/entity-only: {len(rejected)}   "
          f"entities: {len(entities)}   legs: {sum(len(o.get('legs') or []) for o in objects)}   "
          f"evidence pointers: {n_ptr}")
    if violations:
        print(f"\nVIOLATIONS: {len(violations)}")
        for line in violations:
            print("  -", line)
        return 1
    print("\n0 violations of implemented validation rules.")
    return 0


if __name__ == "__main__":
    paths = sys.argv[1:] or [None]
    sys.exit(max(main(p) for p in paths))
