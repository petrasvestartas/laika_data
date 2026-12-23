import cadquery as cq

body_diameter = 40.0
body_length = 60.0
flange_diameter = 70.0
flange_thickness = 10.0
bore_diameter = 20.0
counterbore_diameter = 30.0
counterbore_depth = 8.0
set_screw_diameter = 5.0
set_screw_offset = 15.0
chamfer_size = 1.0
rib_width = 5.0
rib_height = 30.0
rib_thickness = 3.0
rib_count = 4

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(0, body_length + flange_thickness)
    .lineTo(flange_diameter / 2, body_length + flange_thickness)
    .lineTo(flange_diameter / 2, body_length)
    .lineTo(body_diameter / 2, body_length)
    .lineTo(body_diameter / 2, 0)
    .close()
)

solid = profile.revolve()

solid = (
    solid
    .faces(">Z")
    .workplane()
    .cboreHole(bore_diameter, counterbore_diameter, counterbore_depth)
)

solid = (
    solid
    .faces(">Z")
    .workplane()
    .center(set_screw_offset, 0)
    .hole(set_screw_diameter)
)

solid = solid.edges("|Z").chamfer(chamfer_size)

rib = cq.Workplane("XY").box(rib_thickness, rib_width, rib_height)
angle_step = 360 / rib_count
for i in range(rib_count):
    angle = angle_step * i
    rib_i = (
        rib
        .translate((body_diameter / 2 - rib_thickness / 2, 0, body_length / 2))
        .rotate((0, 0, 0), (0, 0, 1), angle)
        .val()
    )
    solid = solid.union(rib_i)

result = solid