import cadquery as cq

arm_length = 80.0
arm_width = 30.0
arm_thickness = 8.0
notch_width = 12.0
notch_depth = 6.0
rib_height = 4.0
rib_thickness = 4.0
boss_diameter = 12.0
boss_height = 10.0
pilot_hole_diameter = 3.0
mount_hole_diameter = 5.0
mount_hole_spacing = 20.0
chamfer_distance = 0.8

base = (
    cq.Workplane("XY")
    .rect(arm_length, arm_width)
    .extrude(arm_thickness)
)

base = (
    base.faces(">Z").workplane()
    .center(-arm_length/4, 0)
    .rect(notch_width, notch_depth)
    .cutBlind(-arm_thickness)
)

base = (
    base.faces("<Z").workplane()
    .center(arm_length/4, 0)
    .rect(rib_thickness, rib_height)
    .cutBlind(-rib_height)
)

base = (
    base.faces(">Z").workplane()
    .center(-arm_length/4, 0)
    .circle(boss_diameter/2)
    .extrude(boss_height)
)

base = (
    base.faces(">Z").workplane()
    .center(-arm_length/4, 0)
    .hole(pilot_hole_diameter)
)

base = (
    base.faces(">Z").workplane()
    .pushPoints([(-arm_length/2 + mount_hole_spacing, arm_width/4),
                 (-arm_length/2 + mount_hole_spacing, -arm_width/4)])
    .hole(mount_hole_diameter)
)

base = (
    base.faces("<Z").workplane()
    .center(arm_length/4, 0)
    .rect(rib_thickness, arm_width - 2*notch_depth)
    .extrude(-rib_height)
)

result = base.edges("|Z").chamfer(chamfer_distance)
