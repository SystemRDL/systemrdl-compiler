import gc
import os

from systemrdl import RDLCompiler
from unittest_utils import RDLSourceTestCase, TestPrinter

this_dir = os.path.dirname(os.path.realpath(__file__))

class TestGCPause(RDLSourceTestCase):
    def setUp(self):
        super().setUp()
        # Never leave GC disabled for the rest of the test session
        self.addCleanup(gc.enable)

    def test_gc_paused_during_compile_and_elaborate(self):
        rdlc = RDLCompiler(message_printer=TestPrinter())
        states = []

        orig_visit = rdlc.visitor.visit
        def visit(tree):
            states.append(("compile", gc.isenabled()))
            return orig_visit(tree)
        rdlc.visitor.visit = visit

        orig_create_root_inst = rdlc._elab_create_root_inst
        def create_root_inst(*args):
            states.append(("elaborate", gc.isenabled()))
            return orig_create_root_inst(*args)
        rdlc._elab_create_root_inst = create_root_inst

        rdlc.compile_file(os.path.join(this_dir, "rdl_src/scopes.rdl"))
        self.assertTrue(gc.isenabled())
        rdlc.elaborate("scope_test")
        self.assertTrue(gc.isenabled())

        # visit() recurses, so it records more than once
        self.assertEqual(set(states), {("compile", False), ("elaborate", False)})

    def test_gc_restored_after_compile_error(self):
        self.assertRDLCompileError(
            ["rdl_err_src/err_compile.rdl"],
            None,
            r"Could not resolve hierarchical reference to 'badpath'"
        )
        self.assertTrue(gc.isenabled())

    def test_gc_stays_disabled_if_caller_disabled_it(self):
        gc.disable()
        self.compile(["rdl_src/scopes.rdl"], "scope_test")
        self.assertFalse(gc.isenabled())
