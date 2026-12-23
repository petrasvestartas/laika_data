import cadquery as cq
import math

outer_width = 80.0
outer_length = 80.0
block_height = 20.0
corner_radius = 8.0
bearing_seat_radius = 15.0
bearing_seat_depth = 15.0
mount_hole_diameter = 5.0
mount_circle_radius = 30.0
chamfer_distance = 1.5
rib_height = 5.0
rib_width = 5.0
rib_spacing = 20.0
pocket_depth = 5.0
pocket_width = 30.0
pocket_length = 30.0

# Base profile with rounded top corners using Workplane path
base_profile = (
    cq.Workplane("XY")
    .moveTo(-outer_width/2, -outer_length/2)
    .lineTo(outer_width/2, -outer_length/2)
    .lineTo(outer_width/2, outer_length/2 - corner_radius)
    .threePointArc((outer_width/2, outer_length/2), (outer_width/2 - corner_radius, outer_length/2))
    .lineTo(-outer_width/2 + corner_radius, outer_length/2)
    .threePointArc((-outer_width/2, outer_length/2), (-outer_width/2, outer_length/2 - corner_radius))
    .lineTo(-outer_width/2, -outer_length/2)
    .close()
)

base = base_profile.extrude(block_height)

# Central blind bearing seat
base = base.faces("<Z").workplane().hole(bearing_seat_radius*2, depth=bearing_seat_depth)

# Mounting holes (3 equally spaced)
mount_points = []
for i in range(3):
    angle = 2*math.pi*i/3
    x = mount_circle_radius*math.cos(angle)
    y = mount_circle_radius*math.sin(angle)
    mount_points.append((x, y))
base = base.faces("<Z").workplane().pushPoints(mount_points).hole(mount_hole_diameter)

# Chamfer outer vertical edges
base = base.edges("|Z").chamfer(chamfer_distance)

# Central pocket cutout to reduce weight (performed before ribs to keep top face planar)
base = (
    base.faces("+Z").workplane()
    .rect(pocket_width, pocket_length)
    .cutBlind(pocket_depth)
)

# Top ribs grid pattern
num_ribs_x = int((outer_width - rib_spacing) // rib_spacing)
num_ribs_y = int((outer_length - rib_spacing) // rib_spacing)
rib_origin_x = -outer_width/2 + rib_spacing/2
rib_origin_y = -outer_length/2 + rib_spacing/2
rib_locations = []
for i in range(num_ribs_x):
    for j in range(num_ribs_y):
        rib_locations.append((rib_origin_x + i*rib_spacing, rib_origin_y + j*rib_spacing))
base = (
    base.faces("+Z").workplane()
    .pushPoints(rib_locations)
    .rect(rib_width, rib_width)
    .extrude(rib_height)
)

result = base