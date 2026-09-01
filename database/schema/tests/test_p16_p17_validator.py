#!/usr/bin/env python3
"""Governed P-16, P-17 and B2.4 Mechanism-applicability regression suite."""

import contextlib
import copy
import importlib.util
import io
import pathlib
import tempfile
import unittest

import yaml

GOVERNED_TEST_SUITE_VERSION = "v2.0-p19-b2.4-mechanism-na"


GATE_PATH = pathlib.Path(__file__).resolve().parents[1] / "v1_migration_gate.py"
SPEC = importlib.util.spec_from_file_location("v1_migration_gate", GATE_PATH)
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)


def pointer(label="governed fixture"):
    return {"source_ref": label, "linkage": "explicit",
            "statement": "explicit_fact", "confidence": "medium"}


def existence_leg(lid="L-NATURE", to_ref="EN-VEHICLE"):
    return {
        "leg_id": lid,
        "object_uid": "OBJ",
        "function": "revenue_in",
        "from_entity": {"entity_ref": "EN-PAYER", "identity": "identified"},
        "to_entity": {"entity_ref": to_ref, "identity": "identified"},
        "nature_relationship": "existence",
        "independent_evidence_basis": "Independent governed fixture evidence.",
        "realisation": "prospective",
        "conditionality": "none",
        "support_type": "earned_revenue_or_payment",
        "revenue_source": "carbon_payment",
        "evidence": [pointer()],
    }


def base_object():
    return {
        "object_uid": "OBJ",
        "name": "Governed validator fixture",
        "object_class": "vehicle",
        "vehicle_entity": "EN-VEHICLE",
        "qualification": {
            "b2_1_identifiable_object": {"state": "met", "qualification_support": []},
            "b2_2_relationship_evidenced": {
                "state": "met", "qualification_support": ["L-NATURE"]},
            "b2_3_nature_object_as_such": {
                "state": "met", "qualification_support": ["L-NATURE"]},
            "b2_4_receiving_side": {
                "state": "met",
                "basis": "Separate receiving or organising evidence is authored.",
                "qualification_support": ["L-NATURE"],
                "evidence": [pointer("directional fixture")],
            },
            "qualification": "qualifies",
        },
        "legs": [existence_leg()],
        "economic_support": [{
            "support_type": "earned_revenue_or_payment",
            "revenue_source": "carbon_payment",
            "legs": ["L-NATURE"],
        }],
        "investor_return": [],
    }


def base_doc(obj=None):
    return {
        "entities": {
            "EN-VEHICLE": {"name": "Vehicle"},
            "EN-OTHER": {"name": "Other vehicle"},
            "EN-PAYER": {"name": "Payer"},
            "EN-INVESTOR": {"name": "Investor"},
        },
        "objects": [obj or base_object()],
        "rejected_candidates": [],
    }


def valid_allocation():
    return {
        "allocation_id": "ALLOC-1",
        "object_uid": "OBJ",
        "basis": "Identifiable capital base with evidenced assignment to defined uses.",
        "what_is_allocated": "A bounded portion of the Vehicle capital base",
        "nature_object": "Defined Nature outcomes",
        "monetary_amount": {"value": None, "currency": "USD",
                            "economic_type": "designated_allocation"},
        "allocation_boundary": {
            "narrower_financing_boundary": "not_identifiable",
            "boundary_test_basis": "Traceable capital-to-use boundary tested.",
            "qualifying_level": "parent_vehicle",
            "vehicle_level_attribution_prohibited": True,
            "bounded_scope_note": "The allocation is not the whole Vehicle.",
        },
        "evidence": [pointer("allocation fixture")],
    }


def run_gate(doc):
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as handle:
        yaml.safe_dump(doc, handle, sort_keys=False)
        path = pathlib.Path(handle.name)
    output = io.StringIO()
    try:
        with contextlib.redirect_stdout(output):
            code = gate.main(path)
    finally:
        path.unlink(missing_ok=True)
    return code, output.getvalue()


def assert_rule(testcase, output, rule):
    testcase.assertIn(f"[{rule}]", output, output)


class P16GovernedTests(unittest.TestCase):
    def test_p16_01_null_vehicle_entity_fails(self):
        """P16-01: b2_4 met never silently skips a null Vehicle entity."""
        obj = base_object()
        obj["vehicle_entity"] = None
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12_MISSING_VEHICLE_ENTITY")

    def test_p16_02_b22_precedence_removed(self):
        """P16-02: valid B2.2 support cannot replace an absent B2.3 path."""
        obj = base_object()
        obj["qualification"]["b2_3_nature_object_as_such"]["qualification_support"] = []
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12_MISSING_QUALIFYING_PATH")

    def test_p16_03_entity_matches_only_b22_leg(self):
        """P16-03: endpoint match on a B2.2-only Leg is ineligible."""
        obj = base_object()
        obj["qualification"]["b2_3_nature_object_as_such"]["qualification_support"] = []
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12_MISSING_QUALIFYING_PATH")

    def test_p16_04_entity_match_failed(self):
        """P16-04: established Vehicle entity must match an eligible B2.3 path."""
        obj = base_object()
        obj["vehicle_entity"] = "EN-OTHER"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12_ENTITY_MATCH_FAILED")

    def test_p16_05_directional_evidence_missing(self):
        """P16-05: endpoint match plus empty B2.4 evidence is insufficient."""
        obj = base_object()
        obj["qualification"]["b2_4_receiving_side"]["evidence"] = []
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12_DIRECTIONAL_EVIDENCE_MISSING")

    def test_p16_06_party_status_is_human_review(self):
        """P16-06: structural evidence presence is not described as directional proof."""
        obj = base_object()
        obj["qualification"]["b2_4_receiving_side"]["basis"] = "Party status only."
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)
        self.assertNotIn("machine proof", out.lower())

    def test_p16_07_later_matching_support_passes(self):
        """P16-07: every B2.3 support is checked; list order has no precedence."""
        obj = base_object()
        obj["legs"].insert(0, existence_leg("L-OTHER", "EN-OTHER"))
        obj["qualification"]["b2_3_nature_object_as_such"]["qualification_support"] = [
            "L-OTHER", "L-NATURE"]
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)

    def test_p16_08_f121_style_path_passes(self):
        """P16-08: existence Leg, entity match and separate evidence pass."""
        code, out = run_gate(base_doc())
        self.assertEqual(0, code, out)

    def test_p16_09_nonexistence_path_fails_r11_and_r12(self):
        """P16-09: terms/none/unclear support remains ineligible under P-13."""
        obj = base_object()
        obj["legs"][0]["nature_relationship"] = "unclear"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R11")
        assert_rule(self, out, "R12_MISSING_QUALIFYING_PATH")

    def test_p16_10_valid_designated_allocation_passes(self):
        """P16-10: valid P-14/P-07 allocation is a non-Leg B2.3 path."""
        obj = base_object()
        obj["designated_allocation"] = valid_allocation()
        obj["qualification"]["b2_2_relationship_evidenced"]["qualification_support"] = ["ALLOC-1"]
        obj["qualification"]["b2_3_nature_object_as_such"]["qualification_support"] = ["ALLOC-1"]
        obj["legs"] = []
        obj["economic_support"] = []
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)

    def test_p16_11_invalid_allocation_is_ineligible(self):
        """P16-11: unresolved P-07 boundary fails R19 and cannot supply R12."""
        obj = base_object()
        obj["designated_allocation"] = valid_allocation()
        obj["designated_allocation"]["allocation_boundary"]["narrower_financing_boundary"] = "unresolved"
        obj["qualification"]["b2_3_nature_object_as_such"]["qualification_support"] = ["ALLOC-1"]
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R19")
        assert_rule(self, out, "R12_MISSING_QUALIFYING_PATH")

    def test_p16_12_allocation_without_vehicle_entity_fails(self):
        """P16-12: allocation paths never manufacture a Vehicle endpoint."""
        obj = base_object()
        obj["designated_allocation"] = valid_allocation()
        obj["qualification"]["b2_3_nature_object_as_such"]["qualification_support"] = ["ALLOC-1"]
        obj["vehicle_entity"] = None
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12_MISSING_VEHICLE_ENTITY")

    def test_p16_13_mechanism_exempt_from_vehicle_r12(self):
        """P16-13: valid Mechanism N/A remains outside Vehicle-specific R12."""
        obj = base_object()
        obj["object_class"] = "mechanism"
        obj["vehicle_entity"] = None
        obj["qualification"]["b2_4_receiving_side"]["state"] = "not_applicable"
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)
        self.assertNotIn("R12_", out)

    def test_p16_14_unresolved_b24_preserved(self):
        """P16-14: unresolved B2.4 with no entity/path does not trigger R12."""
        obj = base_object()
        obj["vehicle_entity"] = None
        obj["qualification"]["b2_4_receiving_side"]["state"] = "unresolved"
        obj["qualification"]["b2_4_receiving_side"]["qualification_support"] = []
        obj["qualification"]["qualification"] = "unresolved"
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)
        self.assertNotIn("R12_", out)

    def test_p16_15_f73_vector_derives_unresolved(self):
        """P16-15: met/met/met/unresolved derives unresolved, never qualifies."""
        obj = base_object()
        obj["vehicle_entity"] = None
        obj["qualification"]["b2_4_receiving_side"]["state"] = "unresolved"
        obj["qualification"]["qualification"] = "unresolved"
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)

    def test_p16_16_non_r12_rule_regression(self):
        """P16-16: unchanged non-R12 validation remains active."""
        obj = base_object()
        obj["legs"][0]["revenue_source"] = "commercial_operating_revenue"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R6")


def mechanism_object():
    obj = base_object()
    obj["object_class"] = "mechanism"
    obj["vehicle_entity"] = None
    obj["qualification"]["b2_4_receiving_side"].update({
        "state": "not_applicable",
        "basis": ("The evidenced common rule system organises the same qualifying "
                  "B2.3 path; the Vehicle-specific P-16 test has no Mechanism subject."),
        "qualification_support": ["L-NATURE"],
        "evidence": [pointer("positive Mechanism applicability fixture")],
    })
    return obj


class B24MechanismApplicabilityTests(unittest.TestCase):
    def test_b24m_01_valid_positive_path_qualifies(self):
        """B24M-01: met/met/met/N/A plus positive same-path evidence qualifies."""
        code, out = run_gate(base_doc(mechanism_object()))
        self.assertEqual(0, code, out)

    def test_b24m_02_missing_basis_fails(self):
        """B24M-02: N/A is never inferred from an empty basis."""
        obj = mechanism_object()
        obj["qualification"]["b2_4_receiving_side"]["basis"] = ""
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12M")
        assert_rule(self, out, "R1")

    def test_b24m_03_missing_evidence_fails(self):
        """B24M-03: N/A requires structurally valid positive evidence."""
        obj = mechanism_object()
        obj["qualification"]["b2_4_receiving_side"]["evidence"] = []
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12M")

    def test_b24m_04_different_or_missing_path_fails(self):
        """B24M-04: N/A must cite the same qualifying B2.3 support."""
        obj = mechanism_object()
        obj["qualification"]["b2_4_receiving_side"]["qualification_support"] = []
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12M")

    def test_b24m_05_unresolved_required_test_fails(self):
        """B24M-05: unresolved B2.3 cannot be bypassed with N/A."""
        obj = mechanism_object()
        obj["qualification"]["b2_3_nature_object_as_such"]["state"] = "unresolved"
        obj["qualification"]["qualification"] = "unresolved"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12M")

    def test_b24m_06_not_met_required_test_fails(self):
        """B24M-06: not_met B2.3 cannot be bypassed with N/A."""
        obj = mechanism_object()
        obj["qualification"]["b2_3_nature_object_as_such"]["state"] = "not_met"
        obj["qualification"]["qualification"] = "does_not_qualify"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R12M")

    def test_b24m_07_vehicle_na_is_invalid(self):
        """B24M-07: Vehicle B2.4 N/A is prohibited."""
        obj = base_object()
        obj["qualification"]["b2_4_receiving_side"]["state"] = "not_applicable"
        obj["qualification"]["qualification"] = "unresolved"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R1A")

    def test_b24m_08_na_on_b21_to_b23_is_invalid(self):
        """B24M-08: N/A is not a general B2 authoring state."""
        for key in (
                "b2_1_identifiable_object", "b2_2_relationship_evidenced",
                "b2_3_nature_object_as_such"):
            obj = base_object()
            obj["qualification"][key]["state"] = "not_applicable"
            obj["qualification"]["qualification"] = "unresolved"
            _, out = run_gate(base_doc(obj))
            assert_rule(self, out, "R1A")

    def test_b24m_09_unresolved_class_na_is_invalid(self):
        """B24M-09: unresolved Object class cannot use B2.4 N/A."""
        obj = mechanism_object()
        obj["object_class"] = "unresolved"
        obj["qualification"]["b2_1_identifiable_object"]["state"] = "unresolved"
        obj["qualification"]["qualification"] = "unresolved"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R1A")

    def test_b24m_10_mechanism_met_convention_is_invalid(self):
        """B24M-10: Mechanism B2.4 met is rejected as an obsolete convention."""
        obj = mechanism_object()
        obj["qualification"]["b2_4_receiving_side"]["state"] = "met"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R1A")


def p17_object():
    obj = base_object()
    return_leg = {
        "leg_id": "L-RETURN",
        "object_uid": "OBJ",
        "function": "capital_return",
        "from_entity": {"entity_ref": "EN-VEHICLE", "identity": "identified"},
        "to_entity": {"entity_ref": "EN-INVESTOR", "identity": "identified"},
        "nature_relationship": "none",
        "realisation": "prospective",
        "conditionality": "performance",
        "investor_return_form": "outcome_linked_payment",
        "evidence": [pointer("return mechanics fixture")],
    }
    obj["legs"].append(return_leg)
    obj["investor_return"] = [{
        "form": "outcome_linked_payment",
        "legs": ["L-RETURN"],
        "attribution": {
            "state": "attributable_to_specific_engine",
            "link_basis": "instrument_mechanics",
            "engines": ["carbon_payment"],
            "basis": "Governed two-limb support is present for human adjudication.",
        },
    }]
    return obj


class P17GovernedTests(unittest.TestCase):
    def test_p17_01_f10_variable_coupon_passes(self):
        """P17-01: governed F-10 variable-coupon structure passes."""
        code, out = run_gate(base_doc(p17_object()))
        self.assertEqual(0, code, out)

    def test_p17_02_fixed_coupon_remains_separate(self):
        """P17-02: fixed coupon is a separate general-economics return item."""
        obj = p17_object()
        obj["investor_return"].append({
            "form": "coupon", "legs": [],
            "attribution": {"state": "supported_by_general_vehicle_economics",
                            "link_basis": "instrument_mechanics", "basis": "Separate fixed coupon."},
        })
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)

    def test_p17_03_missing_return_form_fails(self):
        """P17-03: unresolved return form fails the specific-engine structure."""
        obj = p17_object()
        obj["investor_return"][0]["form"] = "unresolved"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R9_RETURN_FORM_MISSING")

    def test_p17_04_missing_engine_fails(self):
        """P17-04: specific-engine state requires a canonical engine."""
        obj = p17_object()
        obj["investor_return"][0]["attribution"]["engines"] = []
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R9_ENGINE_MISSING")

    def test_p17_05_disallowed_link_basis_fails(self):
        """P17-05: not_established is invalid for specific-engine attribution."""
        obj = p17_object()
        obj["investor_return"][0]["attribution"]["link_basis"] = "not_established"
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R9_LINK_BASIS_INVALID")

    def test_p17_06_indexation_is_not_semantically_adjudicated(self):
        """P17-06: validator does not parse metric-indexation prose as semantic proof."""
        obj = p17_object()
        obj["investor_return"][0]["attribution"]["basis"] = "Metric indexation only."
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)
        self.assertNotIn("semantic proof", out.lower())

    def test_p17_07_revenue_without_affirmative_support_fails(self):
        """P17-07: Nature revenue alone cannot replace an attribution basis."""
        obj = p17_object()
        obj["investor_return"][0]["attribution"]["basis"] = ""
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R9_ATTRIBUTION_SUPPORT_MISSING")

    def test_p17_08_no_exclusivity_is_inferred(self):
        """P17-08: one observed engine does not manufacture attribution/exclusivity."""
        obj = base_object()
        obj["investor_return"] = [{
            "form": "unresolved", "legs": [],
            "attribution": {"state": "unresolved", "link_basis": "not_established",
                            "engines": ["carbon_payment"], "basis": "No attribution established."},
        }]
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)
        self.assertNotIn("R9_ENGINE_MISSING", out)

    def test_p17_09_merged_forms_fail_when_explicit(self):
        """P17-09: explicitly combined fixed/variable forms are structurally rejected."""
        obj = p17_object()
        obj["investor_return"][0]["form"] = ["coupon", "outcome_linked_payment"]
        _, out = run_gate(base_doc(obj))
        assert_rule(self, out, "R9_RETURN_FORMS_MERGED")

    def test_p17_10_payment_and_return_relationships_distinct(self):
        """P17-10: engine receipt and investor-facing return remain separate Legs."""
        obj = p17_object()
        self.assertNotEqual(obj["economic_support"][0]["legs"],
                            obj["investor_return"][0]["legs"])
        code, out = run_gate(base_doc(obj))
        self.assertEqual(0, code, out)

    def test_p17_11_non_specific_states_unchanged(self):
        """P17-11: unresolved/no-return records do not acquire P-17 attribution."""
        for form, state, basis in (
                ("unresolved", "unresolved", "not_established"),
                ("no_financial_return", "not_applicable", "not_applicable")):
            obj = base_object()
            obj["investor_return"] = [{
                "form": form, "legs": [],
                "attribution": {"state": state, "link_basis": basis,
                                "basis": "Governed unchanged state."},
            }]
            code, out = run_gate(base_doc(obj))
            self.assertEqual(0, code, out)
            self.assertNotIn("R9_RETURN_FORM_MISSING", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
