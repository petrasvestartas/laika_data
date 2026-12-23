import cadquery as cq

# Parameters
plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
rib_length = 30.0
rib_width = 40.0
rib_height = 2.0
rib_offset_x = (plate_length - rib_length) / 2.0
rib_offset_y = (plate_width - rib_width) / 2.0
rib2_width = 20.0
rib2_height = 2.0
hole_diameter = 4.0
hole_grid_spacing = 10.0
hole_grid_offset = 5.0
chamfer_size = 0.5
rib_chamfer = 0.3
side_pocket_depth = 2.5
side_pocket_width = plate_thickness * 0.8
side_pocket_height = plate_width / 3.0

# Base plate extrude
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)
# Add non‑trivial side pocket (rectangular cut) on the +X face
result = (
    result.faces(">X")
    .workplane()
    .center(0, 0)
    .rect(side_pocket_width, side_pocket_height)
    .cutBlind(-side_pocket_depth)
)
# Primary rib on interior (bottom) face
rib_center_x = -plate_length / 2.0 + rib_offset_x + rib_length / 2.0
rib_center_y = -plate_width / 2.0 + rib_offset_y + rib_width / 2.0
rib = (
    result.faces(">Z")
    .workplane(invert=True)
    .center(rib_center_x, rib_center_y)
    .rect(rib_length, rib_width)
    .extrude(rib_height)
)
# Secondary orthogonal rib across width for reinforcement
rib2 = (
    result.faces(">Z")
    .workplane(invert=True)
    .center(0, 0)
    .rect(rib2_width, plate_width)
    .extrude(rib2_height)
)
# Union ribs with plate
result = result.union(rib).union(rib2)
# Grid of tapped holes at each corner (2x2 per corner)
points = []
corner_x = plate_length / 2.0 - hole_grid_offset
corner_y = plate_width / 2.0 - hole_grid_offset
offsets = [0, hole_grid_spacing]
for sx in (-1, 1):
    for sy in (-1, 1):
        base_x = sx * corner_x
        base_y = sy * corner_y
        for dx in offsets:
            for dy in offsets:
                points.append((base_x - sx * dx, base_y - sy * dy))
# Drill holes through top surface
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter)
)
# Chamfer vertical edges for safety
result = result.edges("|Z").chamfer(chamfer_size)
# Small chamfer on top horizontal edges (rib tops)
result = result.faces(">Z").edges().chamfer(rib_chamfer)
