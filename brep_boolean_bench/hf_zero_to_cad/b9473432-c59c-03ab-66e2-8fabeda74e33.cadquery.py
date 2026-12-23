import cadquery as cq

overall_width = 80.0
overall_height = 60.0
thickness = 5.0
lip_height = 8.0
rim_offset = 4.0
vent_margin = 10.0
vent_diameter = 6.0
vent_grid_rows = 4
vent_grid_cols = 5
vent_spacing_x = (overall_width - 2 * vent_margin) / (vent_grid_cols - 1)
vent_spacing_y = (overall_height - 2 * vent_margin) / (vent_grid_rows - 1)
blind_hole_diameter = 5.0
blind_hole_depth = 3.0
blind_hole_spacing = 12.0
blind_hole_offset = 8.0
rib_width = 6.0
rib_thickness = 3.0
chamfer_size = 0.8

# Base plate
base = cq.Workplane("XY").rect(overall_width, overall_height).extrude(thickness)

# Lip (extruded perimeter)
lip_outer = (
    cq.Workplane("XY", origin=(0, 0, thickness))
    .rect(overall_width + 2 * rim_offset, overall_height + 2 * rim_offset)
    .extrude(lip_height)
)
lip_inner = (
    cq.Workplane("XY", origin=(0, 0, thickness))
    .rect(overall_width, overall_height)
    .extrude(lip_height)
)
lip = lip_outer.cut(lip_inner)

# Combine base and lip
result = base.union(lip)

# Vent holes (through all)
vent_points = []
for i in range(vent_grid_cols):
    for j in range(vent_grid_rows):
        x = -overall_width / 2 + vent_margin + i * vent_spacing_x
        y = -overall_height / 2 + vent_margin + j * vent_spacing_y
        vent_points.append((x, y))
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(vent_points)
    .hole(vent_diameter)
)

# Blind holes along lower edge
blind_points = []
num_blind = int((overall_width - 2 * blind_hole_offset) / blind_hole_spacing) + 1
for i in range(num_blind):
    x = -overall_width / 2 + blind_hole_offset + i * blind_hole_spacing
    y = -overall_height / 2 + blind_hole_offset
    blind_points.append((x, y))
for pt in blind_points:
    result = (
        result
        .faces("<Z")
        .workplane()
        .center(pt[0], pt[1])
        .hole(blind_hole_diameter, depth=blind_hole_depth)
    )

# Structural ribs (cross) extending full height of plate + lip
h_rib = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(overall_width, rib_width)
    .extrude(thickness + lip_height)
)
v_rib = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(rib_width, overall_height)
    .extrude(thickness + lip_height)
)
result = result.union(h_rib).union(v_rib)

# No chamfer applied
