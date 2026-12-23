import cadquery as cq

corner_width = 30
corner_height = 30
thickness = 8
base_depth = thickness
chamfer_dist = 0.5
hole_dia = 5
hole_spacing = 12
web_thickness = 4
rib_offset = 2
stack_extrude_depth = 6

base = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (corner_width, 0),
        (corner_width, thickness),
        (thickness, thickness),
        (thickness, corner_height),
        (0, corner_height)
    ])
    .close()
    .extrude(base_depth)
    .edges("|Z")
    .chamfer(chamfer_dist)
)

hole_positions = []
for i in range(1, int(corner_height / hole_spacing)):
    hole_positions.append((thickness/2, i*hole_spacing))
for i in range(1, int(corner_width / hole_spacing)):
    hole_positions.append((i*hole_spacing, thickness/2))

base = (
    base
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_dia)
)

web = (
    cq.Workplane("XY")
    .box(corner_width - thickness, corner_height - thickness, base_depth, centered=False)
    .translate((thickness, thickness, 0))
)

combined = base.union(web)

gusset = (
    combined
    .faces(">Z")
    .workplane()
    .center(corner_width/2, corner_height/2)
    .rect(corner_width - 2 * rib_offset, corner_height - 2 * rib_offset)
    .extrude(stack_extrude_depth)
)

result = combined.union(gusset)
