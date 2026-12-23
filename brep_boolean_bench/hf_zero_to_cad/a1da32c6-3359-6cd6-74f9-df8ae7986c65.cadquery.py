import cadquery as cq

# Parameters
leg_a = 80.0
leg_b = 60.0
leg_width = 20.0
plate_thk = 10.0
rib_height = 5.0
rib_width = 5.0
hole_dia = 5.0
hole_depth = plate_thk - 2.0
hole_grid_rows = 3
hole_grid_cols = 3
hole_spacing = 15.0
chamfer_dist = 1.0

# Base L‑shape outer profile points
outer_pts = [
    (0, 0),
    (leg_a, 0),
    (leg_a, leg_width),
    (leg_width, leg_width),
    (leg_width, leg_b + leg_width),
    (0, leg_b + leg_width),
]

# Extrude base plate
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(plate_thk)
)

# Inner rib profile (offset inward by rib_width)
inner_pts = [
    (rib_width, rib_width),
    (leg_a - rib_width, rib_width),
    (leg_a - rib_width, leg_width - rib_width),
    (leg_width - rib_width, leg_width - rib_width),
    (leg_width - rib_width, leg_b + leg_width - rib_width),
    (rib_width, leg_b + leg_width - rib_width),
]

result = (
    result
    .faces(">Z")
    .workplane()
    .polyline(inner_pts)
    .close()
    .extrude(rib_height)
)

# Center for blind hole grid in the long leg area
grid_center_x = leg_width + (leg_a - leg_width) / 2.0
grid_center_y = leg_width / 2.0

# Blind hole pattern (9 holes)
result = (
    result
    .faces(">Z")
    .workplane()
    .center(grid_center_x, grid_center_y)
    .rarray(hole_spacing, hole_spacing, hole_grid_cols, hole_grid_rows)
    .hole(hole_dia, depth=hole_depth)
)

# Chamfer outer vertical edges for safety
result = (
    result
    .edges("|Z")
    .chamfer(chamfer_dist)
)
