import unittest
import os

from systemrdl import RDLCompiler, RDLCompileError
from systemrdl import rdltypes

from unittest_utils import TestPrinter

this_dir = os.path.dirname(os.path.realpath(__file__))

class TestMultipleElab(unittest.TestCase):
    def test_multiple_different_elab(self):
        rdlc = RDLCompiler(message_printer=TestPrinter())
        rdlc.compile_file(os.path.join(this_dir, "rdl_src/all_params.rdl"))

        myAmap_root = rdlc.elaborate("myAmap")
        param_types_root = rdlc.elaborate("param_types")
        nested_root = rdlc.elaborate("nested_params")
        param_scope_root = rdlc.elaborate("param_scope")

        # Test that each root only contains one top, and that it is the expected one
        self.assertListEqual(myAmap_root.children(), [myAmap_root.top])
        self.assertEqual(myAmap_root.top, myAmap_root.get_child_by_name("myAmap"))

        self.assertListEqual(param_types_root.children(), [param_types_root.top])
        self.assertEqual(param_types_root.top, param_types_root.get_child_by_name("param_types"))

        self.assertListEqual(nested_root.children(), [nested_root.top])
        self.assertEqual(nested_root.top, nested_root.get_child_by_name("nested_params"))

        self.assertListEqual(param_scope_root.children(), [param_scope_root.top])
        self.assertEqual(param_scope_root.top, param_scope_root.get_child_by_name("param_scope"))

    def test_repeat_elab(self):
        rdlc = RDLCompiler(message_printer=TestPrinter())
        rdlc.compile_file(os.path.join(this_dir, "rdl_src/nested_params.rdl"))

        inst1_root = rdlc.elaborate("nested_params", "inst1")
        inst2_root = rdlc.elaborate("nested_params", "inst2")

        self.assertListEqual(inst1_root.children(), [inst1_root.top])
        self.assertEqual(inst1_root.top, inst1_root.get_child_by_name("inst1"))

        self.assertListEqual(inst2_root.children(), [inst2_root.top])
        self.assertEqual(inst2_root.top, inst2_root.get_child_by_name("inst2"))

    def test_multi_elab_params(self):
        rdlc = RDLCompiler(message_printer=TestPrinter())
        rdlc.compile_file(os.path.join(this_dir, "rdl_src/elab_params.rdl"))

        default_root = rdlc.elaborate("elab_params")
        W10_root = rdlc.elaborate("elab_params", parameters={
            "STR": "ovr1",
            "INT": 10,
            "INTARR": [20, 30],
            "UNUSED_STR": "ovr2",
        })

        self.assertEqual(default_root.top.find_by_path("r1.f").width, 1)
        self.assertEqual(W10_root.top.find_by_path("r1.f").width, 10)

        expected = {
            "STR": "default",
            "INT": 1,
            "INTARR": [2, 3],
            "ONWR": rdltypes.OnWriteType.woset,
            "BOOL": True,
            "UNUSED_STR": "asdf",
        }
        # Test old parameter API - Was not explicitly made a private API!
        for param in default_root.top.inst.parameters:
            self.assertEqual(expected[param.name], param.get_value())
        # Test new parameter API
        for name, value in default_root.top.parameters.items():
            self.assertEqual(expected[name], value)


        expected = {
            "STR": "ovr1",
            "INT": 10,
            "INTARR": [20, 30],
            "ONWR": rdltypes.OnWriteType.woset,
            "BOOL": True,
            "UNUSED_STR": "ovr2",
        }
        # Test old parameter API - Was not explicitly made a private API!
        for param in W10_root.top.inst.parameters:
            self.assertEqual(expected[param.name], param.get_value())
        # Test new parameter API
        for name, value in W10_root.top.parameters.items():
            self.assertEqual(expected[name], value)


    def test_inst_name_override(self):
        rdlc = RDLCompiler(message_printer=TestPrinter())
        rdlc.compile_file(os.path.join(this_dir, "rdl_src/nested_params.rdl"))

        for inst_name in (None, "a", "_", "Top_09", "reg"):
            with self.subTest(inst_name=inst_name):
                root = rdlc.elaborate(inst_name=inst_name)
                self.assertEqual(root.top.inst_name, inst_name if inst_name is not None else "nested_params")

    def test_invalid_inst_name_override(self):
        for inst_name in ("", "9top", "top.name", "top-name", "top name", "top\n", "top\u00e9", "\\reg"):
            with self.subTest(inst_name=inst_name):
                rdlc = RDLCompiler(message_printer=TestPrinter())
                rdlc.compile_file(os.path.join(this_dir, "rdl_src/nested_params.rdl"))
                with self.assertRaisesRegex(RDLCompileError, "Invalid instance name:"):
                    rdlc.elaborate(inst_name=inst_name)


    def test_multi_elab_common_dpa(self):
        rdlc = RDLCompiler(message_printer=TestPrinter())
        rdlc.compile_file(os.path.join(this_dir, "rdl_src/shared_dpa.rdl"))

        top_root = rdlc.elaborate("top")
        top_a_root = rdlc.elaborate("top_a")
        top_b_root = rdlc.elaborate("top_b")

        self.assertEqual(top_root.top.find_by_path("myreg").get_property("desc"), "reg default")
        self.assertEqual(top_root.top.find_by_path("myreg.f").get_property("desc"), "field default")
        self.assertEqual(top_a_root.top.find_by_path("myreg").get_property("desc"), "reg a")
        self.assertEqual(top_a_root.top.find_by_path("myreg.f").get_property("desc"), "field a")
        self.assertEqual(top_b_root.top.find_by_path("myreg").get_property("desc"), "reg b")
        self.assertEqual(top_b_root.top.find_by_path("myreg.f").get_property("desc"), "field b")

    def test_repeat_elab_is_stable(self):
        rdlc = RDLCompiler(message_printer=TestPrinter())
        rdlc.compile_file(os.path.join(this_dir, "rdl_src/nested_dpa.rdl"))

        def get_info(root):
            return [
                (node.get_path(), node.type_name, sorted(node.property_src_ref))
                for node in root.descendants()
            ]

        # Elaborated instances share source refs and DPA bookkeeping with their
        # definition. Elaborating again shall not see changes from a prior one
        first_root = rdlc.elaborate("e")
        first = get_info(first_root)
        self.assertEqual(get_info(rdlc.elaborate("e")), first)
        self.assertEqual(get_info(first_root), first)

        # Only explicitly assigned properties have a source reference
        self.assertEqual(sorted(first_root.find_by_path("e.d2.c2.b2.a2").property_src_ref), ["desc"])
        self.assertEqual(sorted(first_root.find_by_path("e.d2.c2.b2.a2.f").property_src_ref), [])
        self.assertEqual(sorted(first_root.find_by_path("e.d2.c2.b2").property_src_ref), [])

    def test_compile_after_elab(self):
        rdlc = RDLCompiler(message_printer=TestPrinter())
        rdlc.compile_file(os.path.join(this_dir, "rdl_src/references_direct_lhs.rdl"))
        sig1 = rdlc.elaborate("top").get_child_by_name("glbl_sig")
        self.assertEqual(sig1.property_src_ref["activehigh"].line, 7)

        # A file compiled later assigns to the root-level signal from the root scope
        rdlc.compile_file(os.path.join(this_dir, "rdl_src/incdir/root_signal_dpa.rdl"))
        sig2 = rdlc.elaborate("top").get_child_by_name("glbl_sig")
        self.assertEqual(sig2.get_property("desc"), "assigned by a file that was compiled later")
        self.assertEqual(sig2.property_src_ref["activehigh"].line, 2)

        # ... which does not affect the design that was elaborated before it
        self.assertIsNone(sig1.get_property("desc"))
        self.assertEqual(sig1.type_name, "glbl_sig")
        self.assertEqual(sig1.property_src_ref["activehigh"].line, 7)
        self.assertNotIn("desc", sig1.property_src_ref)
