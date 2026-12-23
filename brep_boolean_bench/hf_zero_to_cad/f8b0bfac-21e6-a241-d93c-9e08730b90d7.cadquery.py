import cadquery as cq
import math

# Parameters
conduit_length = 80.0
outer_diameter = 40.0
wall_thickness = 2.0
slot_width = 4.0
countersink_diameter = 6.0
countersink_angle = 90.0
countersink_depth = wall_thickness + 0.2
chamfer_distance = 0.5

# Base solid cylinder and thin wall
base = cq.Workplane("XY").cylinder(conduit_length, outer_diameter/2)
thin = base.shell(-wall_thickness)
# Slot cut
slot_center_x = outer_diameter/2 - slot_width/2
slot_box = (
    cq.Workplane("XY")
    .center(slot_center_x, 0)
    .box(slot_width, outer_diameter*2, conduit_length)
    .translate((0, 0, conduit_length/2))
)
with_slot = thin.cut(slot_box)

# Function to create a countersink hole shape at given angle (radians)
def make_hole(angle_rad):
    radius = outer_diameter/2 - wall_thickness/2
    x = radius * math.cos(angle_rad)
    y = radius * math.sin(angle_rad)
    # Cylindrical through part
    cyl = (
        cq.Workplane("XY")
        .circle(countersink_diameter/2)
        .extrude(wall_thickness + 0.5)
    )
    # Conical countersink part
    cone = cq.Solid.makeCone(countersink_diameter/2, countersink_depth, countersink_depth)
    hole_shape = cyl.union(cone)
    # Align radially: rotate 90° about Y then rotate about Z to angle
    hole_shape = (
        hole_shape
        .rotate((0,0,0), (0,1,0), 90)
        .rotate((0,0,0), (0,0,1), math.degrees(angle_rad))
        .translate((x, y, conduit_length/2))
    )
    return hole_shape

# Apply three countersink holes spaced 120 degrees
angles = [0, 2*math.pi/3, 4*math.pi/3]
result_body = with_slot
for a in angles:
    result_body = result_body.cut(make_hole(a))

# Chamfer outer cylindrical edges
result = result_body.edges("|Z").chamfer(chamfer_distance)
