import cadquery as cq

arm_length = 80.0
arm_width = 30.0
arm_thickness = 8.0
hole_diameter = 6.0
hole_spacing = 40.0
rib_height = 3.0
rib_width = 5.0
rib_spacing = 20.0
taper_depth = 6.0
taper_angle = 5.0
chamfer_dist = 0.5

base = (
    cq.Workplane('XY')
    .rect(arm_width, arm_length)
    .extrude(arm_thickness)
)

base = (
    base
    .faces('>Z')
    .workplane()
    .pushPoints([(0, -hole_spacing/2), (0, hole_spacing/2)])
    .hole(hole_diameter)
)

rib_count = int(arm_length // rib_spacing)
rib_positions = [
    (-arm_width/2 + rib_width/2, -arm_length/2 + rib_spacing/2 + i * rib_spacing)
    for i in range(rib_count)
]

base = (
    base
    .faces('>Z')
    .workplane()
    .pushPoints(rib_positions)
    .rect(rib_width, rib_height)
    .extrude(rib_height)
)

base = (
    base
    .faces('<Y')
    .workplane()
    .polyline([
        (-arm_width/2 + 2, 0),
        (arm_width/2 - 2, 0),
        (arm_width/2 - 6, taper_depth),
        (-arm_width/2 + 6, taper_depth)
    ])
    .close()
    .cutBlind(arm_thickness + rib_height, taper=taper_angle)
)

result = base.edges().chamfer(chamfer_dist)
