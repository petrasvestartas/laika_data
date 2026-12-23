import cadquery as cq

jaw_width = 80.0
jaw_height = 20.0
jaw_thickness = 10.0
finger_width = 12.0
finger_length = 30.0
bolt_hole_diameter = 8.0
chamfer_dist = 1.0
slot_depth = jaw_thickness/4
slot_width_factor = 0.6
rib_thickness = jaw_thickness*0.2
rib_width_factor = 0.6
rib_height_factor = 0.2
finger_inset = 2.0

spacing = (jaw_width - 3*finger_width)/4
finger_x_positions = [
    -jaw_width/2 + spacing + finger_width/2,
    0.0,
    jaw_width/2 - spacing - finger_width/2
]

result = (cq.Workplane("XY")
    .rect(jaw_width, jaw_height)
    .extrude(jaw_thickness)
)

for x in finger_x_positions:
    finger = (cq.Workplane("XY")
        .rect(finger_width, finger_length)
        .extrude(jaw_thickness)
        .translate((x, jaw_height/2 + finger_length/2, -finger_inset))
    )
    result = result.union(finger)

result = result.faces(">Z").workplane().hole(bolt_hole_diameter)

slot_width = finger_width * slot_width_factor
for x in finger_x_positions:
    result = (result.faces(">Z").workplane()
        .center(x, jaw_height/2 + finger_length/2)
        .rect(slot_width, finger_length*0.5)
        .cutBlind(-slot_depth)
    )

rib_width = jaw_width * rib_width_factor
rib_height = jaw_height * rib_height_factor
rib = (cq.Workplane("XY")
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
    .translate((0, 0, rib_thickness/2))
)
result = result.union(rib)

result = result.faces(">Z").edges().chamfer(chamfer_dist)
