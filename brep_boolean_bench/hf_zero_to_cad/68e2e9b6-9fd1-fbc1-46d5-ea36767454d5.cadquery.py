
import cadquery as cq
import math

# Primary dimensions
overall_length = 80.0
overall_width = 40.0
jaw_thickness = 8.0
slot_length = 40.0
slot_width = 12.0
chamfer_angle_deg = 30.0
hole_diameter = 10.5
hole_spacing = 20.0
hole_offset_y = slot_width/2 + 6.0
rib_width = 5.0
rib_height = 4.0
rib_spacing = 15.0
mount_tab_length = 12.0
mount_tab_width = 20.0
mount_tab_thick = 4.0
mount_hole_dia = 5.0
fillet_radius = 0.8

# Derived values
chamfer_dist = jaw_thickness * math.tan(math.radians(chamfer_angle_deg))

# Base jaw with central slot
base_sketch = (
    cq.Sketch()
    .rect(overall_length, overall_width, mode="a")
    .rect(slot_length, slot_width, mode="s")
)

base = (
    cq.Workplane("XY")
    .placeSketch(base_sketch)
    .extrude(jaw_thickness)
    .edges("|X and >Z")
    .chamfer(chamfer_dist)
)

# Ribs for stiffness (two rows, mirrored across centerline)
rib_sketch = cq.Sketch().rect(rib_width, rib_height, mode="a")

rib_positions = []
num_ribs_per_side = 4
for i in range(num_ribs_per_side):
    x = -slot_length/2 + (i + 0.5) * rib_spacing
    rib_positions.append((x, -(overall_width/2 - rib_width/2)))
    rib_positions.append((x,  (overall_width/2 - rib_width/2)))

ribs = (
    cq.Workplane("XY")
    .pushPoints(rib_positions)
    .placeSketch(rib_sketch)
    .extrude(jaw_thickness)
)

# Mounting tabs at each end
tab_sketch = (
    cq.Sketch()
    .rect(mount_tab_length, mount_tab_width, mode="a")
    .circle(mount_hole_dia/2, mode="s")
)

left_tab = (
    cq.Workplane("XY")
    .center(-overall_length/2 + mount_tab_length/2, 0)
    .placeSketch(tab_sketch)
    .extrude(mount_tab_thick)
)

right_tab = (
    cq.Workplane("XY")
    .center(overall_length/2 - mount_tab_length/2, 0)
    .placeSketch(tab_sketch)
    .extrude(mount_tab_thick)
)

# Combine primary body with ribs and tabs
result = base.union(ribs).union(left_tab).union(right_tab)

# Drill six M10 clearance holes (three each side of slot)
hole_positions = []
for i in range(3):
    x = -hole_spacing + i * hole_spacing
    hole_positions.append((x, -hole_offset_y))
    hole_positions.append((x,  hole_offset_y))

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

# Small fillet on outer vertical edges for safety
result = result.edges("<Z and |Y").fillet(fillet_radius)
