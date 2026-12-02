import gc
import os
import sys
import unittest

from antlr4 import InputStream
from systemrdl.parser import sa_systemrdl

class TestInstalled(unittest.TestCase):
    def test_installed(self):
        if 'SYSTEMRDL_DISABLE_ACCELERATOR' not in os.environ:
            # Ensure that C++ accelerator installed correctly
            self.assertTrue(sa_systemrdl.USE_CPP_IMPLEMENTATION)

    def test_no_refcount_leak(self):
        if not sa_systemrdl.USE_CPP_IMPLEMENTATION:
            self.skipTest('C++ accelerator disabled')
        cases = (
            '',
            'addrmap top { reg { field { sw = rw; hw = r; } f1; } r1; };',
            'addrmap top { ??? };',
        )
        for src in cases:
            with self.subTest(src=src):
                stream = InputStream(src)
                rc_before = sys.getrefcount(stream)
                tree = sa_systemrdl.parse(
                    stream, 'root', sa_systemrdl.SA_ErrorListener()
                )
                del tree
                gc.collect()
                self.assertEqual(sys.getrefcount(stream), rc_before)
