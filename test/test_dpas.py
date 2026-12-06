from systemrdl.node import RegNode, FieldNode
from unittest_utils import RDLSourceTestCase

class TestDPAs(RDLSourceTestCase):
    def test_dpa_name_generation(self):
        top = self.compile(
            ["rdl_src/dpa_names.rdl"],
            "dpa_overrides"
        )

        self.assertEqual(top.find_by_path("dpa_overrides.r0.f1").type_name, "my_field")
        self.assertEqual(top.find_by_path("dpa_overrides.r0.f2").type_name, "my_field_rclr_t")
        self.assertEqual(top.find_by_path("dpa_overrides.r0.f3").type_name, "my_field_encode_onoff_e_next_50a21c60")
        self.assertEqual(top.find_by_path("dpa_overrides.r0").type_name,    "my_reg")

        self.assertEqual(top.find_by_path("dpa_overrides.r1.f1").type_name, "my_field_rclr_t")
        self.assertEqual(top.find_by_path("dpa_overrides.r1.f2").type_name, "my_field_rclr_t")
        self.assertEqual(top.find_by_path("dpa_overrides.r1.f3").type_name, "my_field_encode_onoff_e_next_50a21c60")
        self.assertEqual(top.find_by_path("dpa_overrides.r1").type_name,    "my_reg_f1_4e12afb6")

        self.assertEqual(top.find_by_path("dpa_overrides.r2.f1").type_name, "my_field_next_c9e1f96f")
        self.assertEqual(top.find_by_path("dpa_overrides.r2.f2").type_name, "my_field_rclr_t")
        self.assertEqual(top.find_by_path("dpa_overrides.r2.f3").type_name, "my_field_encode_onoff_e_next_50a21c60")
        self.assertEqual(top.find_by_path("dpa_overrides.r2").type_name,    "my_reg_f1_e0f883f9")

    def test_nested_dpa(self):
        top = self.compile(
            ["rdl_src/nested_dpa.rdl"],
            "e"
        )

        expected_desc = {
            "e.d1.c1.b1.a1": "a",
            "e.d1.c1.b1.a2": "b",
            "e.d1.c1.b1.a3": "a",
            "e.d1.c1.b2.a1": "a",
            "e.d1.c1.b2.a2": "c",
            "e.d1.c1.b2.a3": "a",
            "e.d1.c1.b3.a1": "a",
            "e.d1.c1.b3.a2": "b",
            "e.d1.c1.b3.a3": "a",
            "e.d1.c2.b1.a1": "a",
            "e.d1.c2.b1.a2": "b",
            "e.d1.c2.b1.a3": "a",
            "e.d1.c2.b2.a1": "a",
            "e.d1.c2.b2.a2": "d",
            "e.d1.c2.b2.a3": "a",
            "e.d1.c2.b3.a1": "a",
            "e.d1.c2.b3.a2": "b",
            "e.d1.c2.b3.a3": "a",
            "e.d1.c3.b1.a1": "a",
            "e.d1.c3.b1.a2": "b",
            "e.d1.c3.b1.a3": "a",
            "e.d1.c3.b2.a1": "a",
            "e.d1.c3.b2.a2": "c",
            "e.d1.c3.b2.a3": "a",
            "e.d1.c3.b3.a1": "a",
            "e.d1.c3.b3.a2": "b",
            "e.d1.c3.b3.a3": "a",
            "e.d2.c1.b1.a1": "a",
            "e.d2.c1.b1.a2": "b",
            "e.d2.c1.b1.a3": "a",
            "e.d2.c1.b2.a1": "a",
            "e.d2.c1.b2.a2": "c",
            "e.d2.c1.b2.a3": "a",
            "e.d2.c1.b3.a1": "a",
            "e.d2.c1.b3.a2": "b",
            "e.d2.c1.b3.a3": "a",
            "e.d2.c2.b1.a1": "a",
            "e.d2.c2.b1.a2": "b",
            "e.d2.c2.b1.a3": "a",
            "e.d2.c2.b2.a1": "a",
            "e.d2.c2.b2.a2": "e",
            "e.d2.c2.b2.a3": "a",
            "e.d2.c2.b3.a1": "a",
            "e.d2.c2.b3.a2": "b",
            "e.d2.c2.b3.a3": "a",
            "e.d2.c3.b1.a1": "a",
            "e.d2.c3.b1.a2": "b",
            "e.d2.c3.b1.a3": "a",
            "e.d2.c3.b2.a1": "a",
            "e.d2.c3.b2.a2": "c",
            "e.d2.c3.b2.a3": "a",
            "e.d2.c3.b3.a1": "a",
            "e.d2.c3.b3.a2": "b",
            "e.d2.c3.b3.a3": "a",
            "e.d3.c1.b1.a1": "a",
            "e.d3.c1.b1.a2": "b",
            "e.d3.c1.b1.a3": "a",
            "e.d3.c1.b2.a1": "a",
            "e.d3.c1.b2.a2": "c",
            "e.d3.c1.b2.a3": "a",
            "e.d3.c1.b3.a1": "a",
            "e.d3.c1.b3.a2": "b",
            "e.d3.c1.b3.a3": "a",
            "e.d3.c2.b1.a1": "a",
            "e.d3.c2.b1.a2": "b",
            "e.d3.c2.b1.a3": "a",
            "e.d3.c2.b2.a1": "a",
            "e.d3.c2.b2.a2": "d",
            "e.d3.c2.b2.a3": "a",
            "e.d3.c2.b3.a1": "a",
            "e.d3.c2.b3.a2": "b",
            "e.d3.c2.b3.a3": "a",
            "e.d3.c3.b1.a1": "a",
            "e.d3.c3.b1.a2": "b",
            "e.d3.c3.b1.a3": "a",
            "e.d3.c3.b2.a1": "a",
            "e.d3.c3.b2.a2": "c",
            "e.d3.c3.b2.a3": "a",
            "e.d3.c3.b3.a1": "a",
            "e.d3.c3.b3.a2": "b",
            "e.d3.c3.b3.a3": "a",
        }

        for node in top.descendants():
            path = node.get_path()
            with self.subTest(path):
                if isinstance(node, RegNode):
                    self.assertEqual(node.get_property("desc"), expected_desc[path])
                else:
                    self.assertIsNone(node.get_property("desc"))

    def test_nested_dpa_name_generation(self):
        top = self.compile(
            ["rdl_src/nested_dpa.rdl"],
            "e"
        )

        expected_type_name = {
            "e": "e",
            "e.d1": "d",
            "e.d1.c1": "c",
            "e.d1.c1.b1": "b",
            "e.d1.c1.b1.a1": "a",
            "e.d1.c1.b1.a2": "a_desc_92eb5ffe",
            "e.d1.c1.b1.a3": "a",
            "e.d1.c1.b2": "b_a2_bf2a9099",
            "e.d1.c1.b2.a1": "a",
            "e.d1.c1.b2.a2": "a_desc_4a8a08f0",
            "e.d1.c1.b2.a3": "a",
            "e.d1.c1.b3": "b",
            "e.d1.c1.b3.a1": "a",
            "e.d1.c1.b3.a2": "a_desc_92eb5ffe",
            "e.d1.c1.b3.a3": "a",
            "e.d1.c2": "c_b2_e212e497",
            "e.d1.c2.b1": "b",
            "e.d1.c2.b1.a1": "a",
            "e.d1.c2.b1.a2": "a_desc_92eb5ffe",
            "e.d1.c2.b1.a3": "a",
            "e.d1.c2.b2": "b_a2_19613f6e",
            "e.d1.c2.b2.a1": "a",
            "e.d1.c2.b2.a2": "a_desc_8277e091",
            "e.d1.c2.b2.a3": "a",
            "e.d1.c2.b3": "b",
            "e.d1.c2.b3.a1": "a",
            "e.d1.c2.b3.a2": "a_desc_92eb5ffe",
            "e.d1.c2.b3.a3": "a",
            "e.d1.c3": "c",
            "e.d1.c3.b1": "b",
            "e.d1.c3.b1.a1": "a",
            "e.d1.c3.b1.a2": "a_desc_92eb5ffe",
            "e.d1.c3.b1.a3": "a",
            "e.d1.c3.b2": "b_a2_bf2a9099",
            "e.d1.c3.b2.a1": "a",
            "e.d1.c3.b2.a2": "a_desc_4a8a08f0",
            "e.d1.c3.b2.a3": "a",
            "e.d1.c3.b3": "b",
            "e.d1.c3.b3.a1": "a",
            "e.d1.c3.b3.a2": "a_desc_92eb5ffe",
            "e.d1.c3.b3.a3": "a",
            "e.d2": "d_c2_d5559644",
            "e.d2.c1": "c",
            "e.d2.c1.b1": "b",
            "e.d2.c1.b1.a1": "a",
            "e.d2.c1.b1.a2": "a_desc_92eb5ffe",
            "e.d2.c1.b1.a3": "a",
            "e.d2.c1.b2": "b_a2_bf2a9099",
            "e.d2.c1.b2.a1": "a",
            "e.d2.c1.b2.a2": "a_desc_4a8a08f0",
            "e.d2.c1.b2.a3": "a",
            "e.d2.c1.b3": "b",
            "e.d2.c1.b3.a1": "a",
            "e.d2.c1.b3.a2": "a_desc_92eb5ffe",
            "e.d2.c1.b3.a3": "a",
            "e.d2.c2": "c_b2_429ab215",
            "e.d2.c2.b1": "b",
            "e.d2.c2.b1.a1": "a",
            "e.d2.c2.b1.a2": "a_desc_92eb5ffe",
            "e.d2.c2.b1.a3": "a",
            "e.d2.c2.b2": "b_a2_81d01098",
            "e.d2.c2.b2.a1": "a",
            "e.d2.c2.b2.a2": "a_desc_e1671797",
            "e.d2.c2.b2.a3": "a",
            "e.d2.c2.b3": "b",
            "e.d2.c2.b3.a1": "a",
            "e.d2.c2.b3.a2": "a_desc_92eb5ffe",
            "e.d2.c2.b3.a3": "a",
            "e.d2.c3": "c",
            "e.d2.c3.b1": "b",
            "e.d2.c3.b1.a1": "a",
            "e.d2.c3.b1.a2": "a_desc_92eb5ffe",
            "e.d2.c3.b1.a3": "a",
            "e.d2.c3.b2": "b_a2_bf2a9099",
            "e.d2.c3.b2.a1": "a",
            "e.d2.c3.b2.a2": "a_desc_4a8a08f0",
            "e.d2.c3.b2.a3": "a",
            "e.d2.c3.b3": "b",
            "e.d2.c3.b3.a1": "a",
            "e.d2.c3.b3.a2": "a_desc_92eb5ffe",
            "e.d2.c3.b3.a3": "a",
            "e.d3": "d",
            "e.d3.c1": "c",
            "e.d3.c1.b1": "b",
            "e.d3.c1.b1.a1": "a",
            "e.d3.c1.b1.a2": "a_desc_92eb5ffe",
            "e.d3.c1.b1.a3": "a",
            "e.d3.c1.b2": "b_a2_bf2a9099",
            "e.d3.c1.b2.a1": "a",
            "e.d3.c1.b2.a2": "a_desc_4a8a08f0",
            "e.d3.c1.b2.a3": "a",
            "e.d3.c1.b3": "b",
            "e.d3.c1.b3.a1": "a",
            "e.d3.c1.b3.a2": "a_desc_92eb5ffe",
            "e.d3.c1.b3.a3": "a",
            "e.d3.c2": "c_b2_e212e497",
            "e.d3.c2.b1": "b",
            "e.d3.c2.b1.a1": "a",
            "e.d3.c2.b1.a2": "a_desc_92eb5ffe",
            "e.d3.c2.b1.a3": "a",
            "e.d3.c2.b2": "b_a2_19613f6e",
            "e.d3.c2.b2.a1": "a",
            "e.d3.c2.b2.a2": "a_desc_8277e091",
            "e.d3.c2.b2.a3": "a",
            "e.d3.c2.b3": "b",
            "e.d3.c2.b3.a1": "a",
            "e.d3.c2.b3.a2": "a_desc_92eb5ffe",
            "e.d3.c2.b3.a3": "a",
            "e.d3.c3": "c",
            "e.d3.c3.b1": "b",
            "e.d3.c3.b1.a1": "a",
            "e.d3.c3.b1.a2": "a_desc_92eb5ffe",
            "e.d3.c3.b1.a3": "a",
            "e.d3.c3.b2": "b_a2_bf2a9099",
            "e.d3.c3.b2.a1": "a",
            "e.d3.c3.b2.a2": "a_desc_4a8a08f0",
            "e.d3.c3.b2.a3": "a",
            "e.d3.c3.b3": "b",
            "e.d3.c3.b3.a1": "a",
            "e.d3.c3.b3.a2": "a_desc_92eb5ffe",
            "e.d3.c3.b3.a3": "a",
        }

        for node in top.descendants():
            path = node.get_path()
            with self.subTest(path):
                if not isinstance(node, FieldNode):
                    self.assertEqual(node.type_name, expected_type_name[path])

    def test_dpas_and_refs_into_reordered_siblings(self):
        top = self.compile(
            ["rdl_src/dpa_sibling_lookup.rdl"],
            "dpa_sibling_lookup"
        )

        rf_a = top.find_by_path("dpa_sibling_lookup.rf_a")
        self.assertEqual([child.inst_name for child in rf_a.children()], ["r_lo", "r_mid", "r_hi"])

        self.assertEqual(top.find_by_path("dpa_sibling_lookup.rf_a.r_lo.f").get_property("reset"), 1)
        self.assertEqual(top.find_by_path("dpa_sibling_lookup.rf_a.r_mid.f").get_property("reset"), 2)
        self.assertEqual(top.find_by_path("dpa_sibling_lookup.rf_a.r_hi.f").get_property("reset"), 3)
        self.assertEqual(
            top.find_by_path("dpa_sibling_lookup.rf_a.r_hi.f").get_property("next").get_path(),
            "dpa_sibling_lookup.rf_a.r_lo.g"
        )
        self.assertEqual(
            top.find_by_path("dpa_sibling_lookup.rf_a.r_lo.f").get_property("next").get_path(),
            "dpa_sibling_lookup.rf_a.r_mid.g"
        )

        # rf_c is a separate lineage. Only its own DPA applies to it
        self.assertEqual(top.find_by_path("dpa_sibling_lookup.rf_c.r_hi.f").get_property("reset"), 7)
        self.assertEqual(top.find_by_path("dpa_sibling_lookup.rf_c.r_lo.f").get_property("reset"), 0)
        self.assertEqual(top.find_by_path("dpa_sibling_lookup.rf_c.r_mid.f").get_property("reset"), 0)

        # rf_b shares the definition but is not affected by the DPAs into rf_a or rf_c
        for reg_name in ("r_lo", "r_mid", "r_hi"):
            field = top.find_by_path(f"dpa_sibling_lookup.rf_b.{reg_name}.f")
            with self.subTest(reg_name):
                self.assertEqual(field.get_property("reset"), 0)
                self.assertIsNone(field.get_property("next"))
