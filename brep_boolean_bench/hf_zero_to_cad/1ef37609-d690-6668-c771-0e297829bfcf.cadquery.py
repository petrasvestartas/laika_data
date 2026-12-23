import cadquery as cq

# Parameters
arm_length = 80.0
arm_width = 30.0
arm_thickness = 8.0
taper_length = 20.0
mount_hole_diameter = 5.0
mount_hole_spacing = 20.0
mount_hole_offset = 10.0
rib_height = 3.0
rib_width = 12.0
cutout_width = 8.0
cutout_height = 10.0
cutout_margin = 5.0
cutout_count = 5
edge_clearance = 10.0
chamfer_distance = 1.0

half_width = arm_width / 2.0

# Base rectangular plate
base = (
    cq.Workplane("XY")
    .rect(arm_length, arm_width)
    .extrude(arm_thickness)
)

# Tapered cutout at far end to form arm tip
base = (
    base.faces(">X").workplane()
    .moveTo(0, half_width)
    .lineTo(-taper_length, 0)
    .lineTo(0, -half_width)
    .close()
    .cutThruAll()
)

# Stiffening rib on top surface, centered width-wise
base = (
    base.faces(">Z").workplane()
    .center(0, 0)
    .rect(rib_width, arm_length - taper_length - 10)
    .extrude(rib_height)
)

# Mounting holes near the base (both sides)
base = (
    base.faces("<Z").workplane()
    .pushPoints([
        (-mount_hole_spacing/2, mount_hole_offset),
        (mount_hole_spacing/2, mount_hole_offset),
        (-mount_hole_spacing/2, -mount_hole_offset),
        (mount_hole_spacing/2, -mount_hole_offset)
    ])
    .hole(mount_hole_diameter)
)

# Mirrored cutout pattern to reduce weight
cutout_y = half_width - cutout_margin - cutout_width/2.0
spacing_x = (arm_length - 2*edge_clearance - taper_length) / (cutout_count + 1)
cutout_positions = [edge_clearance + spacing_x * (i+1) for i in range(cutout_count)]
points = []
for x in cutout_positions:
    points.append((x, cutout_y))
    points.append((x, -cutout_y))

base = (
    base.faces(">Z").workplane()
    .pushPoints(points)
    .rect(cutout_width, cutout_height)
    .cutBlind(-arm_thickness)
)

# Chamfer external vertical edges
result = (
    base.edges("|Z")
    .chamfer(chamfer_distance)
)
