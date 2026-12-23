import cadquery as cq

base_length = 100
base_width = 80
base_thickness = 10
shoulder_margin = 10
shoulder_extra_height = 6
pocket_length = 40
pocket_width = 30
pocket_depth = 6
hole_diameter = 5
hole_spacing = 15
hole_start_offset = 20
chamfer_distance = 1.5
rib_width = 5
rib_thickness = 2

result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

result = (
    result.faces(">Z")
    .workplane()
    .rect(base_length - 2 * shoulder_margin, base_width - 2 * shoulder_margin)
    .extrude(shoulder_extra_height)
)

result = (
    result.faces(">Z")
    .workplane()
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
)

start_offset = -base_length / 2 + hole_start_offset
result = (
    result.faces(">Z")
    .workplane()
    .moveTo(start_offset, 0)
    .rarray(hole_spacing, 0, 5, 1)
    .hole(hole_diameter)
)

result = (
    result.faces("<Z")
    .workplane()
    .rect(base_length - 2 * shoulder_margin, rib_width)
    .extrude(rib_thickness)
)

result = result.edges("|Z").chamfer(chamfer_distance)
