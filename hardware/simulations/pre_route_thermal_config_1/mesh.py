# pre_route_thermal_config_1: mesh for a first thermal run, before routing.
# Solid board (outline only, no holes, no copper) + plain boxes for U1, IC1-IC4, J1 (USB-C) and the LEDs.
# Output: geometry.xao (shape) and mesh.msh. Volume groups: board, U1, IC1, IC2, IC3, IC4, J1, LEDs. Surface group: outside.
import math, re, gmsh
from pathlib import Path

HERE = Path(__file__).resolve().parent
PCB = HERE.parents[1] / "v1-electronics" / "slack.kicad_pcb"
OUT = HERE / "mesh.msh"
BOARD_T = 1.565        # board thickness (mm), from the stack-up
BOARD_SIZE = 3.0       # mesh element size on the board (mm) - raise for faster runs
PART_SIZE = 0.6        # mesh element size at the parts (mm)
# part body heights (mm), from the parts' 3D models; J1 = GCT USB4105 drawing (3.31)
HEIGHT = {"U1": 2.0, "IC1": 0.95, "IC2": 0.85, "IC3": 0.75, "IC4": 0.75, "J1": 3.31, "LEDs": 0.4}

s = PCB.read_text()
gmsh.initialize()
gmsh.model.add("pre_route_thermal_config_1")
occ = gmsh.model.occ

# --- board: the Edge.Cuts polygon (arcs joined by straight lines), extruded ---
edge = next(s[m.start():s.find("\n\t)", m.start() + 5)] for m in re.finditer(r"\n\t\(gr_poly", s)
            if "Edge.Cuts" in s[m.start():s.find("\n\t)", m.start() + 5)])
arcs = re.findall(r"\(start ([-\d.]+) ([-\d.]+)\)\s*\(mid ([-\d.]+) ([-\d.]+)\)\s*\(end ([-\d.]+) ([-\d.]+)\)", edge)
pt = lambda x, y: occ.addPoint(float(x), -float(y), 0)   # flip y: KiCad's y points down
curves = []
for i, (sx, sy, mx, my, ex, ey) in enumerate(arcs):
    a, b, c = pt(sx, sy), pt(mx, my), pt(ex, ey)
    curves.append(occ.addCircleArc(a, b, c, center=False))
    nsx, nsy = arcs[(i + 1) % len(arcs)][:2]
    if (ex, ey) != (nsx, nsy):
        curves.append(occ.addLine(c, pt(nsx, nsy)))
face = occ.addPlaneSurface([occ.addCurveLoop(curves)])
board = [t for d, t in occ.extrude([(2, face)], 0, 0, BOARD_T) if d == 3][0]

# --- parts: one box per footprint, size from its Fab outline ---
boxes = {k: [] for k in HEIGHT}
for f in re.split(r"\n\t\(footprint ", s)[1:]:
    ref = re.search(r'\(property "Reference" "([^"]*)"', f).group(1)
    key = "LEDs" if "LED" in ref else ref
    if key not in HEIGHT:
        continue
    x, y, *rot = map(float, re.search(r"\n\t\t\(at ([^)]*)\)", f).group(1).split())
    top = '(layer "F.Cu")' in f.split("\n\t\t(property", 1)[0]
    xs, ys = [], []
    for g in re.finditer(r"\(fp_(?:line|rect|poly)((?:(?!\n\t\t\().)*)", f, re.S):
        if "Fab" in g.group(1):
            for px, py in re.findall(r"\((?:start|end|xy) ([-\d.]+) ([-\d.]+)\)", g.group(1)):
                xs.append(float(px)); ys.append(float(py))
    w, d, h = max(xs) - min(xs), max(ys) - min(ys), HEIGHT[key]
    box = occ.addBox(x - w / 2, -y - d / 2, BOARD_T if top else -h, w, d, h)
    occ.rotate([(3, box)], x, -y, 0, 0, 0, 1, math.radians(rot[0] if rot else 0))
    boxes[key].append(box)

# --- glue everything so parts and board share faces (heat can cross) ---
tools = [(3, t) for group in boxes.values() for t in group]
_, out_map = occ.fragment([(3, board)], tools)
occ.synchronize()
new = dict(zip([t for _, t in tools], out_map[1:]))
gmsh.model.addPhysicalGroup(3, [t for _, t in out_map[0]], name="board")
for key, group in boxes.items():
    gmsh.model.addPhysicalGroup(3, [t for b in group for _, t in new[b]], name=key)
outside = gmsh.model.getBoundary(gmsh.model.getEntities(3), combined=True)
gmsh.model.addPhysicalGroup(2, [abs(t) for _, t in outside], name="outside")

# --- mesh: coarse on the board, finer on the small parts ---
gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 0)
gmsh.option.setNumber("Mesh.MeshSizeMax", BOARD_SIZE)
gmsh.option.setNumber("Mesh.Algorithm3D", 10)          # HXT: fast, multi-threaded
gmsh.option.setNumber("General.NumThreads", 0)         # use all cores
for pieces in new.values():
    gmsh.model.mesh.setSize(gmsh.model.getBoundary(pieces, combined=False, recursive=True), PART_SIZE)
gmsh.write(str(HERE / "geometry.xao"))                  # shape + named groups, opens in the gmsh window
gmsh.model.mesh.generate(3)
gmsh.write(str(OUT))
print(len(tools), "parts;", len(gmsh.model.mesh.getElementsByType(4)[0]), "tetrahedra ->", OUT)
gmsh.finalize()
