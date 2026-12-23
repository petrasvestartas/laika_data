import cadquery as cq

# Parameters
outer_diameter = 60.0
inner_diameter = 48.0
body_length = 80.0
wall_thickness = (outer_diameter - inner_diameter) / 2.0
rib_height = 8.0
rib_width = 6.0
rib_count = 8
vent_slot_length = 30.0
vent_slot_width = 12.0
vent_slot_depth = wall_thickness + 0.5
chamfer_size = 1.0
overlap = 2.0

# Base valve body (cylindrical hollow)
base = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2.0)
    .circle(inner_diameter / 2.0)
    .extrude(body_length)
)

# Vent clearance slot cut through the top surface
base = (
    base
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(vent_slot_length, vent_slot_width)
    .cutBlind(-vent_slot_depth)
)

# Single external rib (ensuring solid intersection)
rib = (
    cq.Workplane("XZ")
    .rect(rib_width, rib_height)
    .extrude(body_length)
    .translate((outer_diameter / 2.0 + rib_height / 2.0 - overlap, 0, 0))
)

# Pattern ribs around circumference and fuse with base
result = base
for i in range(rib_count):
    angle = i * 360.0 / rib_count
    rib_i = rib.rotate((0, 0, 0), (0, 0, 1), angle)
    result = result.union(rib_i)

# Fuse all intersecting parts into a single solid
result = result.combine()

# Apply chamfer to top outer edge for safety
result = (
    result
    .faces(">Z")
    .edges()
    .chamfer(chamfer_size)
)
