import cadquery as cq

# Parameters
overall_length = 80.0
overall_width = 30.0
thickness = 8.0
bearing_dia = 20.0
wall_thickness = 4.0
tab_length = 20.0
tab_thickness = 4.0
tab_hinge_offset = 6.0
screw_hole_dia = 4.0
screw_head_dia = 8.0
countersink_angle = 82.0
chamfer_size = 0.8
hinge_slot_width = 3.0
hinge_depth = thickness * 0.75

# Base profile with spring tab
profile = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (overall_length, 0),
        (overall_length, overall_width),
        (overall_length - tab_hinge_offset, overall_width),
        (overall_length - tab_hinge_offset, overall_width + tab_thickness),
        (overall_length - tab_hinge_offset - tab_length, overall_width + tab_thickness),
        (overall_length - tab_hinge_offset - tab_length, overall_width),
        (0, overall_width),
        (0, 0)
    ])
    .close()
    .extrude(thickness)
)

# Bearing pocket (cylindrical hole through thickness)
result = (
    profile
    .faces(">Z")
    .workplane()
    .center(overall_length/2, overall_width/2)
    .hole(bearing_dia)
)

# Countersunk set screw hole near the tab
screw_x = overall_length - tab_hinge_offset - tab_length/2
screw_y = overall_width/2
result = (
    result
    .faces(">Z")
    .workplane()
    .center(screw_x, screw_y)
    .cskHole(screw_hole_dia, screw_head_dia, countersink_angle)
)

# Hinge slot to allow tab flex (partial cut)
result = (
    result
    .faces(">Z")
    .workplane()
    .center(overall_length - tab_hinge_offset - tab_length/2, overall_width + tab_thickness/2)
    .rect(hinge_slot_width, thickness)
    .cutBlind(hinge_depth)
)

# Add internal rib for stiffness (thin wall inside the main body)
rib_width = wall_thickness
rib_thick = 2.0
rib = (
    cq.Workplane("XY")
    .center(overall_length/4, overall_width/2)
    .rect(rib_width, rib_thick)
    .extrude(thickness)
)
result = result.union(rib)

# Chamfer outer edges for safety
result = result.edges().chamfer(chamfer_size)
