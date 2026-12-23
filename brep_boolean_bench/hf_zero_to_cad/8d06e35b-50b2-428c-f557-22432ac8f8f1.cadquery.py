import cadquery as cq

# Parameters
base_length = 70.0
base_width = 40.0
base_thickness = 8.0
tube_outer_dia = 30.0
tube_wall_thk = 2.0
tube_inner_dia = tube_outer_dia - 2 * tube_wall_thk
tube_length = 30.0
slot_width = 5.0
slot_depth = 4.0
counterbore_dia = 10.0
screw_hole_dia = 4.0
counterbore_depth = 3.0
screw_shank_depth = 10.0

# Composite sketch for base with central clearance for tube outer diameter
profile = (
    cq.Sketch()
    .rect(base_length, base_width, mode="a")
    .circle(tube_outer_dia / 2, mode="s")
)

base = (
    cq.Workplane("XY")
    .placeSketch(profile)
    .extrude(base_thickness)
)

# Cylindrical shell representing the tube
outer_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(tube_outer_dia / 2)
    .extrude(tube_length)
)
inner_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(tube_inner_dia / 2)
    .extrude(tube_length)
)

tube_shell = outer_cyl.cut(inner_cyl)

# Combine base and tube
result = base.union(tube_shell)

# Radial slots on tube wall
slot = (
    cq.Workplane("XY")
    .rect(slot_width, tube_length)
    .extrude(slot_depth)
    .translate((tube_outer_dia / 2 - slot_depth / 2, 0, 0))
)
slot_combined = slot
for i in range(1, 4):
    rotated = slot.rotate((0, 0, 0), (0, 0, 1), i * 90)
    slot_combined = slot_combined.union(rotated)

result = result.cut(slot_combined)

# Counterbore and set‑screw hole on top of tube
head_cut = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(counterbore_dia / 2)
    .extrude(counterbore_depth)
    .translate((0, 0, base_thickness + tube_length - counterbore_depth))
)
shank_cut = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(screw_hole_dia / 2)
    .extrude(counterbore_depth + screw_shank_depth)
    .translate((0, 0, base_thickness + tube_length - (counterbore_depth + screw_shank_depth)))
)
result = result.cut(head_cut)
result = result.cut(shank_cut)
