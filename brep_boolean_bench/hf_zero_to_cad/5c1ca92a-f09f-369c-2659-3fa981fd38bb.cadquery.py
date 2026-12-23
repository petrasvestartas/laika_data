import cadquery as cq

cap_diameter = 80.0
cap_height = 40.0
wall_thickness = 8.0
port_diameter = 30.0
port_depth = 10.0
set_screw_diameter = 5.0
set_screw_head_diameter = 9.0
set_screw_head_height = 3.0
chamfer_size = 2.0
set_screw_offset_angle = 45.0

outer_radius = cap_diameter / 2.0
inner_radius = outer_radius - wall_thickness

profile = (
    cq.Workplane("XZ")
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, cap_height - port_depth)
    .lineTo(inner_radius, cap_height - port_depth)
    .lineTo(inner_radius, cap_height)
    .lineTo(0, cap_height)
    .close()
    .revolve()
)

hollow = (
    cq.Workplane("XY")
    .circle(inner_radius)
    .extrude(cap_height)
)

result = profile.cut(hollow)

port_cutter = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(port_diameter / 2.0)
    .extrude(port_depth)
)
result = result.cut(port_cutter)

set_screw_radial = outer_radius - wall_thickness / 2.0
set_screw_z = cap_height / 2.0
set_screw_cyl = (
    cq.Workplane("XY")
    .circle(set_screw_diameter / 2.0)
    .extrude(wall_thickness + 1.0)
    .rotate((0, 0, 0), (0, 1, 0), 90)
    .translate((set_screw_radial, 0, set_screw_z))
)
result = result.cut(set_screw_cyl)

set_screw_head = (
    cq.Workplane("XY")
    .circle(set_screw_head_diameter / 2.0)
    .extrude(set_screw_head_height)
    .rotate((0, 0, 0), (0, 1, 0), 90)
    .translate((set_screw_radial, 0, set_screw_z + (wall_thickness + 1.0) / 2.0 - set_screw_head_height / 2.0))
)
result = result.cut(set_screw_head)

result = result.edges("<<Z").chamfer(chamfer_size)
