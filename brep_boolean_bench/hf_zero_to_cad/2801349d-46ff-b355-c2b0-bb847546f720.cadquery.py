import cadquery as cq

# Parameters
bracket_length = 60.0
bracket_thickness = 10.0
bracket_depth = 8.0
rib_thickness = 4.0
rib_height = 8.0
rib_spacing = 12.0
thread_hole_diam = 7.0
thread_hole_depth = 15.0
relief_width = 25.0
relief_height = 12.0
relief_offset = 5.0
outer_chamfer = 1.0

# Base L‑shaped bracket profile (right angle)
base_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(bracket_length, 0)
    .lineTo(bracket_length, bracket_thickness)
    .lineTo(bracket_thickness, bracket_thickness)
    .lineTo(bracket_thickness, bracket_length)
    .lineTo(0, bracket_length)
    .close()
)

base = base_profile.extrude(bracket_depth)

# Function to create a single rib at given XY centre
def rib_at(cx, cy):
    return (
        cq.Workplane("XY")
        .rect(rib_thickness, rib_height)
        .extrude(bracket_depth)
        .translate((cx, cy, 0))
    )

# Add ribs to horizontal leg (along +X)
num_ribs_h = int((bracket_length - bracket_thickness) // rib_spacing)
rib_union = base
for i in range(num_ribs_h):
    cx = bracket_thickness/2 + rib_spacing * i + rib_spacing/2
    cy = bracket_thickness/2
    rib_union = rib_union.union(rib_at(cx, cy))

# Add ribs to vertical leg (along +Y)
num_ribs_v = int((bracket_length - bracket_thickness) // rib_spacing)
for i in range(num_ribs_v):
    cx = bracket_thickness/2
    cy = bracket_thickness/2 + rib_spacing * i + rib_spacing/2
    rib_union = rib_union.union(rib_at(cx, cy))

# Threaded insert hole on vertical leg near outer edge
thread_cx = bracket_thickness/2
thread_cy = bracket_length - 5 - thread_hole_depth/2
part_with_hole = (
    rib_union
    .faces(">Z")
    .workplane()
    .center(thread_cx, thread_cy)
    .hole(thread_hole_diam, depth=thread_hole_depth)
)

# Relief cut near inner corner (inside the L opening)
relief = (
    part_with_hole
    .faces(">Z")
    .workplane()
    .center(relief_offset + relief_width/2, relief_offset + relief_height/2)
    .rect(relief_width, relief_height)
    .cutBlind(-bracket_depth)
)

# Apply outer chamfer to all outer edges
result = (
    relief
    .edges("|Z")
    .chamfer(outer_chamfer)
)
