import cadquery as cq

body_diameter = 40
body_length = 80
flange_length = 10
flange_diameter = 60
bore_diameter = 20
spline_length = 30
spline_tooth_depth = 2
num_teeth = 8
set_screw_hole_diameter = 4
set_screw_counterbore_diameter = 8
set_screw_counterbore_depth = 2
fillet_radius = 2

body_radius = body_diameter / 2.0
flange_radius = flange_diameter / 2.0
bore_radius = bore_diameter / 2.0

profile = (
    cq.Workplane("XZ")
    .moveTo(0, -body_length/2)
    .lineTo(0, -body_length/2 + flange_length)
    .lineTo(flange_radius, -body_length/2 + flange_length)
    .lineTo(flange_radius, body_length/2 - flange_length)
    .lineTo(body_radius, body_length/2 - flange_length)
    .lineTo(body_radius, body_length/2)
    .lineTo(0, body_length/2)
    .close()
)
solid = profile.revolve()
solid = solid.faces("<Z").workplane().hole(bore_diameter)
solid = solid.edges().fillet(fillet_radius)

# splined teeth
tooth = (
    cq.Workplane("XY")
    .center(bore_radius - spline_tooth_depth/2, 0)
    .circle(spline_tooth_depth/2)
    .extrude(spline_length)
    .translate((0, 0, -spline_length/2))
)
teeth = cq.Workplane("XY")
for i in range(num_teeth):
    angle = i * 360/num_teeth
    teeth = teeth.union(tooth.rotate((0,0,0), (0,0,1), angle))
solid = solid.cut(teeth)

# set-screw counterbore on lower flange
offset_z = -body_length/2 + flange_length/2
solid = (
    solid.workplane(offset=offset_z)
    .center(flange_radius - set_screw_counterbore_diameter/2 - 2, 0)
    .cboreHole(set_screw_hole_diameter, set_screw_counterbore_diameter, set_screw_counterbore_depth)
)

result = solid