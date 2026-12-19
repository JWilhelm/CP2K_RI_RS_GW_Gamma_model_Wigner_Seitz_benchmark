"""Inputs of the lattice test of PR #7104 (Γ-point model of RI-RS G0W0 with k-points, current CP2K master vs PR).
Test set fixed before the runs: Si, MgO, LiF (fcc), CsCl (simple cubic), AlN, GaN (wurtzite), h-BN (layered hexagonal),
and Si and AlN in a skewed (non-reduced) cell of the same lattice, where the band edges must not change.
Experimental lattice constants. Writes <system>/gw_template.inp with KMESH as placeholder."""
import math, os

def fcc(a):
    return [[0, a / 2, a / 2], [a / 2, 0, a / 2], [a / 2, a / 2, 0]]

def hexa(a, c):
    return [[a, 0, 0], [-a / 2, a * math.sqrt(3) / 2, 0], [0, 0, c]]

def wurtzite(a, c, u, x, y):
    return hexa(a, c), [(x, (1/3, 2/3, 0)), (x, (2/3, 1/3, 0.5)), (y, (1/3, 2/3, u)), (y, (2/3, 1/3, 0.5 + u))]

kinds = {"Si": ("aug-DZVP-MOLOPT-GTH-q4-tier-2", "GTH-PBE-q4"), "Mg": ("aug-DZVP-MOLOPT-GTH-q10-tier-2", "GTH-PBE-q10"),
         "O": ("aug-DZVP-MOLOPT-GTH-q6-tier-2", "GTH-PBE-q6"), "Li": ("aug-DZVP-MOLOPT-GTH-q3-tier-2", "GTH-PBE-q3"),
         "F": ("aug-DZVP-MOLOPT-GTH-q7-tier-2", "GTH-PBE-q7"), "Cs": ("aug-DZVP-MOLOPT-GTH-q9-tier-2", "GTH-PBE-q9"),
         "Cl": ("aug-DZVP-MOLOPT-GTH-q7-tier-2", "GTH-PBE-q7"), "Al": ("aug-DZVP-MOLOPT-GTH-q3-tier-2", "GTH-PBE-q3"),
         "N": ("aug-DZVP-MOLOPT-GTH-q5-tier-2", "GTH-PBE-q5"), "Ga": ("aug-DZVP-MOLOPT-GTH-q13-tier-2", "GTH-PBE-q13"),
         "B": ("aug-DZVP-MOLOPT-GTH-q3-tier-2", "GTH-PBE-q3")}

systems = {}
systems["si"] = (fcc(5.431), [("Si", (0, 0, 0)), ("Si", (0.25, 0.25, 0.25))])
systems["mgo"] = (fcc(4.212), [("Mg", (0, 0, 0)), ("O", (0.5, 0.5, 0.5))])
systems["lif"] = (fcc(4.026), [("Li", (0, 0, 0)), ("F", (0.5, 0.5, 0.5))])
systems["cscl"] = ([[4.123, 0, 0], [0, 4.123, 0], [0, 0, 4.123]], [("Cs", (0, 0, 0)), ("Cl", (0.5, 0.5, 0.5))])
systems["aln"] = wurtzite(3.112, 4.982, 0.382, "Al", "N")
systems["gan"] = wurtzite(3.189, 5.185, 0.377, "Ga", "N")
systems["hbn"] = (hexa(2.504, 6.661), [("B", (1/3, 2/3, 0)), ("N", (2/3, 1/3, 0)), ("B", (2/3, 1/3, 0.5)), ("N", (1/3, 2/3, 0.5))])
# skewed cells of the same lattices: c' = a + b + c (Si), c' = c + a (AlN); unimodular, same k mesh points
for name, new in (("si", lambda h: [h[0], h[1], [h[0][i] + h[1][i] + h[2][i] for i in range(3)]]), ("aln", lambda h: [h[0], h[1], [h[2][i] + h[0][i] for i in range(3)]])):
    h, at = systems[name]
    systems[name + "_skewed"] = (new(h), [(el, tuple(sum(f[j] * h[j][i] for j in range(3)) for i in range(3))) for el, f in at], "cartesian")

tmpl = open("gw_template_head.inp").read()
for name, s in systems.items():
    h, atoms = s[0], s[1]
    cart = len(s) == 3
    os.makedirs(name, exist_ok=True)
    cell = "\n".join(f"      {ax} {v[0]:.8f} {v[1]:.8f} {v[2]:.8f}" for ax, v in zip("ABC", h))
    coord = "\n".join(f"      {el} {p[0]:.8f} {p[1]:.8f} {p[2]:.8f}" for el, p in atoms)
    kind = "\n".join(f"    &KIND {el}\n      BASIS_SET {kinds[el][0]}\n      POTENTIAL {kinds[el][1]}\n    &END KIND"
                     for el in sorted({el for el, _ in atoms}))
    txt = tmpl.replace("@CELL@", cell).replace("@COORD@", coord).replace("@KINDS@", kind).replace("@SCALED@", "F" if cart else "T")
    open(f"{name}/gw_template.inp", "w").write(txt)
print(list(systems))
