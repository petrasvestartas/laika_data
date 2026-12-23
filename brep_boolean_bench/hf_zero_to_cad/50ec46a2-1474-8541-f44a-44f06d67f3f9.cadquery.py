import cadquery as cq

width = 80.0
depth = 60.0
thickness = 5.0
rib_width = 30.0
rib_thickness = 2.0
rib_height = 3.0
chamfer_size = 0.5
hole_diameter = 5.0
hole_spacing = 30.0
spline_raise = 10.0
spline_inset = 10.0

half_width = width / 2.0
half_depth = depth / 2.0

base_profile = (
    cq.Workplane("XY")
    .moveTo(-half_width, -half_depth)
    .lineTo(half_width, -half_depth)
    .lineTo(half_width, half_depth - spline_inset)
    .spline([
        (half_width, half_depth - spline_inset),
        (0, half_depth + spline_raise),
        (-half_width, half_depth - spline_inset),
    ])
    .lineTo(-half_width, -half_depth)
    .close()
)

lid_solid = base_profile.extrude(thickness)

lid_chamfered = lid_solid.edges().chamfer(chamfer_size)

rib = (
    lid_chamfered.faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

solid_with_rib = lid_chamfered.union(rib)

result = (
    solid_with_rib.faces("<Y")
    .workplane()
    .pushPoints([(-hole_spacing / 2, 0), (hole_spacing / 2, 0)])
    .hole(hole_diameter)
)
