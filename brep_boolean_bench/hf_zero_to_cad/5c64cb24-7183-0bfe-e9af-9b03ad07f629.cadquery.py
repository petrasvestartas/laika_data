import cadquery as cq
import math

# Parameters
outer_diameter = 80.0
outer_radius = outer_diameter / 2.0
cap_height = 30.0
inner_step1_radius = 20.0
inner_step2_radius = 30.0
inner_step1_depth = 10.0
inner_step2_depth = cap_height - inner_step1_depth  # 20.0
wall_thickness = outer_radius - inner_step2_radius  # 10.0
chamfer_size = 2.0
mount_hole_diameter = 5.0
mount_hole_radius = 30.0
slot_width = 5.0
slot_height = 10.0
slot_depth = wall_thickness
rib_width = 8.0
rib_thickness = 3.0
rib_height = 12.0
knob_diameter = 12.0
knob_depth = 4.0

# Outer cylinder
outer = cq.Workplane('XY').circle(outer_radius).extrude(cap_height)

# Interior stepped bore
step1 = cq.Workplane('XY').circle(inner_step1_radius).extrude(inner_step1_depth)
step2 = (
    cq.Workplane('XY')
    .transformed(offset=(0, 0, inner_step1_depth))
    .circle(inner_step2_radius)
    .extrude(inner_step2_depth)
)
stepped_bore = step1.union(step2)

# Cut interior cavity
cap = outer.cut(stepped_bore)

# Chamfer interior step transition edge
cap = (
    cap.edges()
    .filter(lambda e: abs(e.Center().z - inner_step1_depth) < 1e-3)
    .chamfer(chamfer_size)
)

# Mounting holes on top face (four equally spaced)
mount_points = [
    (mount_hole_radius * math.cos(a), mount_hole_radius * math.sin(a))
    for a in [0, math.pi/2, math.pi, 3*math.pi/2]
]
cap = cap.faces('>Z').workplane().pushPoints(mount_points).hole(mount_hole_diameter)

# Recessed knob on top face
cap = (
    cap
    .faces('>Z')
    .workplane()
    .circle(knob_diameter/2)
    .cutBlind(-knob_depth)
)

# Slot on right side (X+)
cap = (
    cap
    .faces('>X')
    .workplane()
    .center(0, cap_height/2)
    .rect(slot_width, slot_height)
    .cutBlind(-slot_depth)
)

# Add four ribs on side faces, rotated around Z
for i in range(4):
    angle_deg = i * 90.0
    rib = (
        cq.Workplane('XY')
        .box(rib_width, rib_thickness, rib_height)
        .translate((0, outer_radius - wall_thickness/2 - rib_thickness/2, rib_height/2))
        .rotate((0, 0, 0), (0, 0, 1), angle_deg)
    )
    cap = cap.union(rib)

result = cap