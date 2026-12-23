import cadquery as cq

arm_length = 80.0
arm_width = 30.0
arm_thickness = 8.0
taper_length = 15.0
taper_width = 15.0
rib_height = 2.0
rib_width = 6.0
rib_spacing = 10.0
rib_margin = 5.0
collar_length = 20.0
collar_outer_dia = 22.0
collar_inner_dia = 18.0
hole_diameter = 5.0
hole_offset = 12.0
chamfer_size = 0.5

main_body_len = arm_length - collar_length
rib_length = main_body_len - 2 * rib_margin
num_ribs = int(rib_length // rib_spacing) + 1

# Main arm body with tapered end and central hole
body = (
    cq.Workplane('XY')
    .moveTo(-arm_width / 2, -arm_thickness / 2)
    .lineTo(arm_width / 2, -arm_thickness / 2)
    .lineTo(arm_width / 2, arm_thickness / 2)
    .lineTo(taper_width / 2, arm_thickness / 2)
    .lineTo(0, arm_thickness / 2 + taper_length)
    .lineTo(-taper_width / 2, arm_thickness / 2)
    .lineTo(-arm_width / 2, arm_thickness / 2)
    .close()
    .extrude(main_body_len)
    .faces('>Z')
    .workplane()
    .center(hole_offset, 0)
    .hole(hole_diameter)
    .edges('|Z')
    .chamfer(chamfer_size)
)

# Generate ribs attached to +X side wall
rib_objects = []
for i in range(num_ribs):
    z_pos = rib_margin + i * rib_spacing
    if z_pos + rib_height / 2 > main_body_len - rib_margin:
        break
    rib = (
        cq.Workplane('XY')
        .center(arm_width / 2 + rib_width / 2, 0)
        .rect(rib_width, rib_height)
        .extrude(rib_length)
        .translate((0, 0, z_pos))
    )
    rib_objects.append(rib)

rib_union = rib_objects[0]
for rib in rib_objects[1:]:
    rib_union = rib_union.union(rib)

# Cylindrical collar with clearance cavity
collar_outer = (
    cq.Workplane('XY')
    .circle(collar_outer_dia / 2)
    .extrude(collar_length)
    .translate((0, 0, main_body_len))
)
collar_inner = (
    cq.Workplane('XY')
    .circle(collar_inner_dia / 2)
    .extrude(collar_length + 0.2)
    .translate((0, 0, main_body_len))
)
collar = collar_outer.cut(collar_inner)

result = body.union(rib_union).union(collar)
