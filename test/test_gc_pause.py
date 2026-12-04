import gc

from unittest_utils import RDLSourceTestCase

class TestGCPause(RDLSourceTestCase):
    def test_gc_restored_after_compile_error(self):
        self.assertRDLCompileError(
            ["rdl_err_src/err_compile.rdl"],
            None,
            r"Could not resolve hierarchical reference to 'badpath'"
        )
        self.assertTrue(gc.isenabled())

    def test_gc_stays_disabled_if_caller_disabled_it(self):
        gc.disable()
        try:
            self.compile(["rdl_src/scopes.rdl"], "scope_test")
            self.assertFalse(gc.isenabled())
        finally:
            gc.enable()
