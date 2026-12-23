import cadquery as cq

# Parameters
length = 80
height = 30
thickness = 8
tab_width = 15
tab_height = 10
slot_width = 20
slot_depth = 5
hole_diameter = 5
hole_depth = thickness - 2
hole_spacing_x = 25
hole_spacing_y = 15
hole_grid_origin_x = length / 4
hole_grid_origin_y = height / 4
rib_width = 8
rib_length = 20
rib_height = 2
chamfer_size = 1

# Base profile using polyline (non‑trivial closed shape)
base = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (length, 0),
        (length, height - tab_height),
        (length - tab_width, height - tab_height),
        (length - tab_width, height),
        (0, height),
        (0, 0)
    ])
    .close()
    .extrude(thickness)
)

# Recessed slot on top surface, centered
with_slot = (
    base
    .faces(">Z")
    .workplane()
    .center(length/2, height/2)
    .rect(slot_width, slot_depth)
    .cutBlind(slot_depth)
)

# Four blind holes pattern on top surface
with_holes = (
    with_slot
    .faces(">Z")
    .workplane()
    .center(hole_grid_origin_x, hole_grid_origin_y)
    .rarray(hole_spacing_x, hole_spacing_y, 2, 2)
    .hole(hole_diameter, hole_depth)
)

# Reinforcing ribs on the left side face, penetrating into the part
rib_offsets = [(0, -height/4), (0, height/4)]
side_ribs = (
    with_holes
    .faces("<X")
    .workplane()
    .pushPoints(rib_offsets)
    .rect(rib_width, rib_length)
    .extrude(-rib_height)
)

combined = with_holes.union(side_ribs)

# Chamfer edges on the left side face for safety
result = combined.faces("<X").edges().chamfer(chamfer_size)
