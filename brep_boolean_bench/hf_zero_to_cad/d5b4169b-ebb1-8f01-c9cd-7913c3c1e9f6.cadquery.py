import cadquery as cq

# Dimensions (max 100 units)
bracket_width = 80.0
bracket_height = 60.0
bracket_thickness = 6.0
rib_width = 20.0
rib_height = 30.0
rib_thickness = 4.0
slot_length = 40.0
slot_width = 8.0
slot_offset_from_bottom = 20.0
hole_diameter = 5.0
hole_clearance = 0.5
cbore_diameter = hole_diameter + 2 * hole_clearance
cbore_depth = 2.0
fillet_radius = 2.0
chamfer_size = 0.5

# Base bracket solid
result = (
    cq.Workplane("XY")
    .box(bracket_width, bracket_thickness, bracket_height)
)

# Mounting holes on front face (>Y)
result = (
    result.faces(">Y")
    .workplane()
    .pushPoints([
        (-bracket_width/4, bracket_height/3),
        (bracket_width/4, bracket_height/3),
        (-bracket_width/4, -bracket_height/3),
        (bracket_width/4, -bracket_height/3),
    ])
    .cboreHole(hole_diameter, cbore_diameter, cbore_depth)
)

# Rib on back face (<Y) – extruded upward from a rectangular base
result = (
    result.faces("<Y")
    .workplane(centerOption='CenterOfBoundBox')
    .center(0, -bracket_height/2 + rib_height/2)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

# Slot on side (+X) – cut through the thickness
slot = (
    cq.Workplane("XY")
    .rect(slot_length, slot_width)
    .extrude(bracket_thickness + 2)  # overshoot for clean cut
)
result = (
    result.faces(">X")
    .workplane(centerOption='CenterOfBoundBox')
    .center(bracket_width/2 + 1, -bracket_height/2 + slot_offset_from_bottom + slot_width/2)
    .cut(slot)
)

# Fillet on leading edges of the front face (edges parallel to Z on >Y face)
result = (
    result.faces(">Y")
    .edges("|Z")
    .fillet(fillet_radius)
)

# Small chamfer on front face horizontal edges (parallel to X) for safety
result = (
    result.faces(">Y")
    .edges("|X")
    .chamfer(chamfer_size)
)
