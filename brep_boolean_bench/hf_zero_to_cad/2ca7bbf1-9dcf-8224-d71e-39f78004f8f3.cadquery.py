import cadquery as cq

bracket_length = 80.0
bracket_width = 40.0
bracket_thickness = 5.0
flange_width = 20.0
flange_thickness = bracket_thickness
hole_diameter = 5.0
hole_offset_x = 10.0
hole_offset_y = 10.0
rib_height = 4.0
rib_width = 6.0
rib_spacing = 12.0
vent_slot_width = 4.0
vent_slot_height = 30.0
vent_slot_count = 5
chamfer_dist = 1.0

# Compute derived values
vent_slot_spacing = (bracket_length - 2 * hole_offset_x - vent_slot_count * vent_slot_width) / (vent_slot_count - 1)
rib_count = int((bracket_length - 2 * hole_offset_x) / rib_spacing) + 1

# Base plate
base = cq.Workplane("XY").rect(bracket_length, bracket_width).extrude(bracket_thickness)
# Flange attached to the +Y side
flange = (
    cq.Workplane("XY", origin=(0, (bracket_width + flange_width) / 2, 0))
    .rect(bracket_length, flange_width)
    .extrude(flange_thickness)
)
result = base.union(flange)
# Mounting holes (4 corners)
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints([
        (-bracket_length/2 + hole_offset_x, -bracket_width/2 + hole_offset_y),
        (bracket_length/2 - hole_offset_x, -bracket_width/2 + hole_offset_y),
        (-bracket_length/2 + hole_offset_x, bracket_width/2 - hole_offset_y),
        (bracket_length/2 - hole_offset_x, bracket_width/2 - hole_offset_y),
    ])
    .hole(hole_diameter)
)
# Stiffening ribs on top surface, spanning width
result = (
    result.faces(">Z")
    .workplane()
    .rarray(rib_spacing, 0, rib_count, 1)
    .rect(rib_width, bracket_width)
    .extrude(rib_height)
)
# Vent slots cut through main body (excluding flange side)
result = (
    result.faces(">Y")
    .workplane(centerOption='CenterOfBoundBox')
    .rarray(vent_slot_spacing, 0, vent_slot_count, 1)
    .rect(vent_slot_width, vent_slot_height)
    .cutBlind(-bracket_thickness)
)
# Apply a uniform chamfer to all edges
result = result.edges().chamfer(chamfer_dist)
