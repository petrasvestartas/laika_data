import cadquery as cq

plate_width = 80.0
plate_height = 80.0
plate_thickness = 5.0
cylinder_radius = 10.0
cylinder_height = 5.0
chamfer_distance = 1.0
hole_diameter = 5.0
hole_offset = 15.0
rib_width = 10.0
rib_thickness = 2.0
rib_height = 2.0
slot_length = 40.0
slot_width = 5.0

# Base plate
base_plate = (
    cq.Workplane("XY")
    .rect(plate_width, plate_height)
    .extrude(plate_thickness)
)

# Central raised cylinder with top chamfer
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cylinder_radius)
    .extrude(cylinder_height)
    .edges()
    .chamfer(chamfer_distance)
)

# Position cylinder on top of plate and merge
combined = base_plate.union(cylinder.translate((0, 0, plate_thickness)))

# Four mounting holes through entire thickness
combined = (
    combined.faces("<Z")
    .workplane()
    .pushPoints([
        (hole_offset, hole_offset),
        (-hole_offset, hole_offset),
        (-hole_offset, -hole_offset),
        (hole_offset, -hole_offset),
    ])
    .hole(hole_diameter)
)

# Central rectangular slot through the plate (not cutting cylinder)
combined = (
    combined.faces("<Z")
    .workplane()
    .center(0, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-plate_thickness)
)

# Underside ribs for stiffness
ribs = (
    combined.faces("<Z")
    .workplane(offset=-rib_height)
    .pushPoints([(-plate_width/4, 0), (plate_width/4, 0)])
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

result = combined.union(ribs)
