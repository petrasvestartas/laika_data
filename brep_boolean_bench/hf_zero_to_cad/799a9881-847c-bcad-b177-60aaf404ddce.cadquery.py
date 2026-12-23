import cadquery as cq

# Parameters
lever_length = 80.0
lever_height = 30.0
lever_thickness = 8.0
base_fillet_radius = 2.0
mount_hole_diameter = 5.0
mount_hole_offset = 10.0
key_slot_width = 4.0
rib_width = 6.0
rib_height = 4.0
counterbore_diameter = 8.0
counterbore_depth = 4.0
clearance_width = 8.0
clearance_depth = 4.0

# Base triangular prism with filleted base edges
result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(lever_length, 0)
    .lineTo(lever_length / 2, lever_height)
    .close()
    .extrude(lever_thickness)
    .edges("|Z")
    .fillet(base_fillet_radius)
)

# Mounting holes with counterbore at each end
hole_positions = [
    (mount_hole_offset, lever_height / 2),
    (lever_length - mount_hole_offset, lever_height / 2),
]
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_diameter)
    .faces(">Z")
    .workplane()
    .pushPoints([hole_positions[0]])
    .cskHole(mount_hole_diameter, counterbore_diameter, counterbore_depth)
    .faces(">Z")
    .workplane()
    .pushPoints([hole_positions[1]])
    .cskHole(mount_hole_diameter, counterbore_diameter, counterbore_depth)
)

# Central key slot cut through thickness
slot_center_y = lever_height / 2
slot_length = lever_length - 2 * mount_hole_offset
result = (
    result
    .faces(">Z")
    .workplane()
    .center(lever_length / 2, slot_center_y)
    .rect(key_slot_width, slot_length)
    .cutBlind(lever_thickness)
)

# Single stiffening rib (web) on top surface, created separately and united
rib_length = lever_length - 2 * mount_hole_offset
rib_solid = (
    cq.Workplane("XY")
    .center(lever_length / 2, lever_height / 2)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)
result = result.union(rib_solid)

# Clearance pocket near tip for cable routing
result = (
    result
    .faces(">Z")
    .workplane()
    .center(lever_length - 12, lever_height / 2)
    .rect(clearance_width, clearance_depth)
    .cutBlind(lever_thickness)
)
