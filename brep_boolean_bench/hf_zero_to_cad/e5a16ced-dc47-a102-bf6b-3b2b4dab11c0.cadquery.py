import cadquery as cq

hub_radius = 20.0
tip_radius = 45.0
blade_thickness = 5.0
leading_edge_radius = 2.0
camber_height = 6.0
hole_diameter = 4.0
hole_radial_position = (hub_radius + tip_radius) / 2.0
chamfer_distance = 0.5
fillet_radius = 0.8

mid_radius = (hub_radius + tip_radius) / 2.0

blade = (
    cq.Workplane("XZ")
    .moveTo(hub_radius, -blade_thickness/2)
    .threePointArc((hub_radius - leading_edge_radius, 0), (hub_radius, blade_thickness/2))
    .lineTo(mid_radius, camber_height)
    .lineTo(tip_radius, camber_height)
    .lineTo(tip_radius, -camber_height)
    .threePointArc((mid_radius, -camber_height), (hub_radius, -blade_thickness/2))
    .close()
    .revolve()
)

hole_cylinder = (
    cq.Workplane("XZ")
    .center(hole_radial_position, 0)
    .cylinder(height=blade_thickness*2, radius=hole_diameter/2)
    .rotate((0,0,0), (1,0,0), 90)
)

result = blade.cut(hole_cylinder)
