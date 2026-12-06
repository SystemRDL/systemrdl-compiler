"""
Benchmark compile/elaborate time of components with many children that are
the target of dynamic property assignments and references.

Usage: python profile_wide.py [N ...]
"""
import os
import sys
import tempfile
import time

from systemrdl import RDLCompiler

REG_DEF = "reg r_t { field { hw=rw; we; } f[8] = 0; field {} g[8] = 0; };\n"

def write_assigned_through_regfile(f, n_regs: int) -> None:
    # Declare all registers, then assign to them through the regfile instance
    f.write(REG_DEF)
    f.write("regfile rf_t {\n")
    for i in range(n_regs):
        f.write(f"    r_t r{i};\n")
    f.write("};\n")
    f.write("addrmap top {\n")
    f.write("    rf_t rf;\n")
    for i in range(1, n_regs):
        f.write(f"    rf.r{i}.f->next = rf.r{i-1}.g;\n")
    f.write("};\n")

def write_interleaved(f, n_regs: int) -> None:
    # Assign to each register right after declaring it, in the same scope
    f.write(REG_DEF)
    f.write("addrmap top {\n")
    f.write("    r_t r0;\n")
    for i in range(1, n_regs):
        f.write(f"    r_t r{i};\n")
        f.write(f"    r{i}.f->next = r{i-1}.g;\n")
    f.write("};\n")

LAYOUTS = {
    "through-regfile": write_assigned_through_regfile,
    "interleaved": write_interleaved,
}

def main() -> None:
    sizes = [int(arg) for arg in sys.argv[1:]] or [1000, 2000, 4000, 8000]
    print(f"{'layout':>16s} {'regs':>8s} {'compile':>10s} {'elaborate':>10s}")
    with tempfile.TemporaryDirectory() as tmpdir:
        for layout, write_rdl in LAYOUTS.items():
            for n_regs in sizes:
                path = os.path.join(tmpdir, f"{layout}_{n_regs}.rdl")
                with open(path, "w", encoding="utf-8") as f:
                    write_rdl(f, n_regs)

                rdlc = RDLCompiler()
                t_start = time.perf_counter()
                rdlc.compile_file(path)
                t_compiled = time.perf_counter()
                rdlc.elaborate()
                t_elaborated = time.perf_counter()
                print(f"{layout:>16s} {n_regs:8d} {t_compiled - t_start:9.3f}s {t_elaborated - t_compiled:9.3f}s")

if __name__ == "__main__":
    main()
