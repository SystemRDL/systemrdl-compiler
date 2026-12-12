import os

from systemrdl import RDLCompiler
from unittest_utils import RDLSourceTestCase


class TestOverlappingGroupSize(RDLSourceTestCase):
    source_file = "rdl_src/overlapping_group_size.rdl"

    def test_size_independent_of_order(self):
        for name in ("wide_first", "wide_last"):
            with self.subTest(name=name):
                top = self.compile([self.source_file], name).top
                self.assertEqual(top.size, 8)

    def test_next_implicit_sibling(self):
        for name in ("nested", "nested_rf"):
            with self.subTest(name=name):
                top = self.compile([self.source_file], name).top
                self.assertEqual(top.find_by_path("group_inst").size, 8)
                self.assertEqual(top.find_by_path("next_reg").raw_address_offset, 8)
                self.assertEqual(top.size, 12)

    def test_implicit_array_stride(self):
        top = self.compile([self.source_file], "array_top").top
        self.assertEqual(top.find_by_path("groups").array_stride, 8)
        self.assertEqual(top.find_by_path("groups[1].wide").absolute_address, 8)
        self.assertEqual(top.size, 16)

    def test_parent_overlap_is_rejected(self):
        self.assertRDLCompileError(
            [self.source_file, "rdl_err_src/overlapping_group_size.rdl"],
            "illegal_overlap",
            r"overlaps with 'group_inst'"
        )

    def test_extent_separate_for_each_elaboration(self):
        compiler = RDLCompiler()
        compiler.compile_file(os.path.join(os.path.dirname(__file__), self.source_file))
        first = compiler.elaborate("parameterized").top
        second = compiler.elaborate("parameterized", parameters={"OFFSET": 32}).top
        self.assertEqual(first.size, 20)
        self.assertEqual(second.size, 44)
        self.assertEqual(first.find_by_path("next_reg").raw_address_offset, 16)
        self.assertEqual(second.find_by_path("next_reg").raw_address_offset, 40)
