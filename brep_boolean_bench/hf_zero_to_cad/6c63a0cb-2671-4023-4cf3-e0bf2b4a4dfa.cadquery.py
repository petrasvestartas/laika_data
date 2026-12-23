import cadquery as cq

# Parameters
outer_radius = 20.0
frame_thickness = 5.0
inner_radius = outer_radius - frame_thickness
corner_length = 30.0
fillet_radius = 2.0
screw_hole_diameter = 4.0
screw_head_diameter = 8.0
screw_head_depth = 2.0
screw_hole_depth = frame_thickness + 2.0
radial_center = (inner_radius + outer_radius) / 2.0
hole_angle = 45.0

# Base profile for quarter tube
profile = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, corner_length)
    .lineTo(inner_radius, corner_length)
    .lineTo(inner_radius, 0)
    .close()
)

# Revolve 90 degrees to create corner
corner = profile.revolve(90)

# Fillet on inner edge where thickness meets inner radius
corner = corner.edges("|Z").fillet(fillet_radius)

# Create set screw hole (cylindrical) oriented radially
hole_cyl = (
    cq.Workplane("YZ")
    .circle(screw_hole_diameter / 2.0)
    .extrude(screw_hole_depth)
)
# Rotate to desired angle and translate to position
hole = (
    hole_cyl
    .rotate((0, 0, 0), (0, 0, 1), hole_angle)
    .translate((radial_center, 0, corner_length / 2.0))
)
# Create countersink (conical head) oriented same way
countersink = (
    cq.Workplane("YZ")
    .circle(screw_head_diameter / 2.0)
    .extrude(screw_head_depth)
    .rotate((0, 0, 0), (0, 0, 1), hole_angle)
    .translate((radial_center, 0, corner_length / 2.0))
)
# Combine hole and countersink for cutting
set_screw_feature = hole.union(countersink)

# Cut set screw feature from corner
result = corner.cut(set_screw_feature)
