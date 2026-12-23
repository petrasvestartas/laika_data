import cadquery as cq

inlet_radius = 12
outlet_radius = 20
taper_length = 28
body_length = 50
lip_height = 8
lip_thickness = 4
wall_thickness = 2
pin_hole_diameter = 5
pin_hole_offset = 10
chamfer_distance = 1
rib_width = 4
rib_height = 6
slot_width = 6
slot_depth = 3

outer = (
    cq.Workplane("XZ")
    .polyline([
        (inlet_radius, 0),
        (inlet_radius, taper_length),
        (outlet_radius, body_length),
        (outlet_radius + lip_thickness, body_length),
        (outlet_radius + lip_thickness, body_length + lip_height),
        (inlet_radius, body_length + lip_height),
    ])
    .close()
    .revolve()
)

body = outer.shell(-wall_thickness)

body = body.edges().chamfer(chamfer_distance)

body = (
    body.faces(">Z")
    .workplane()
    .center(pin_hole_offset, 0)
    .hole(pin_hole_diameter)
)

body = (
    body.faces(">Z")
    .workplane()
    .center(0, lip_thickness / 2)
    .rect(lip_thickness, slot_width)
    .cutBlind(-slot_depth)
)

body = (
    body.faces("<Z")
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_height)
    .extrude(wall_thickness)
)

result = body