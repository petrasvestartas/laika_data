import cadquery as cq

# Dimensions
bracket_width = 80.0
bracket_length = 70.0
bracket_thickness = 6.0
mount_hole_diameter = 5.0
mount_cbore_diameter = 8.0
mount_cbore_depth = 2.0
mount_hole_spacing = 45.0
stiffener_thickness = 2.5
stiffener_height = bracket_thickness - 1.0
stiffener_offset = 15.0
insert_hole_diameter = 5.5
insert_cavity_depth = 12.0
insert_counterbore_diameter = 9.0
insert_counterbore_depth = 3.0
perimeter_chamfer = 0.8

# Base bracket plate
base = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_length)
    .extrude(bracket_thickness)
)
# Mounting holes on +Y face
mount_points = [(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)]
base = (
    base.faces(">Y").workplane()
    .pushPoints(mount_points)
    .cboreHole(mount_hole_diameter, mount_cbore_diameter, mount_cbore_depth)
)
# Internal stiffeners as separate solids merged with union
left_stiffener = (
    cq.Workplane("XY")
    .center(-bracket_width/2 + stiffener_offset, 0)
    .rect(stiffener_height, bracket_length - 2*stiffener_offset)
    .extrude(stiffener_thickness)
)
right_stiffener = (
    cq.Workplane("XY")
    .center(bracket_width/2 - stiffener_offset, 0)
    .rect(stiffener_height, bracket_length - 2*stiffener_offset)
    .extrude(stiffener_thickness)
)
# Merge stiffeners with base
result = base.union(left_stiffener).union(right_stiffener)
# Threaded insert features on top face
result = (
    result.faces(">Z").workplane()
    .hole(insert_counterbore_diameter, insert_counterbore_depth)
)
result = (
    result.faces(">Z").workplane()
    .hole(insert_hole_diameter, insert_counterbore_depth + insert_cavity_depth)
)
# Chamfer outer edges
result = result.edges("|Z or >Z or <Z").chamfer(perimeter_chamfer)
