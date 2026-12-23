import cadquery as cq

plate_width = 80.0
plate_height = 60.0
base_thickness = 4.0
ridge_width = 6.0
ridge_height = 3.0
fillet_radius = 2.0
chamfer_size = 0.5
hole_diameter = 8.0
hole_grid_spacing_x = 30.0
hole_grid_spacing_y = 20.0
boss_radius = 10.0
boss_height = 5.0
slot_width = 8.0
slot_length = 30.0

# Base flange plate
base = cq.Workplane("XY").rect(plate_width, plate_height).extrude(base_thickness)

# Peripheral ridge as a raised ring
ridge = (
    cq.Workplane("XY")
    .rect(plate_width, plate_height)
    .extrude(ridge_height)
    .faces(">Z")
    .workplane()
    .rect(plate_width - 2 * ridge_width, plate_height - 2 * ridge_width)
    .cutThruAll()
)

# Combine base and ridge
flange = base.union(ridge)

# Central mounting boss on top of ridge
boss = (
    flange.faces(">Z")
    .workplane()
    .circle(boss_radius)
    .extrude(boss_height)
)
flange = flange.union(boss)

# Cable access slot through base and ridge (not through boss)
flange = (
    flange
    .faces(">Z")
    .workplane()
    .center(plate_width / 2 - slot_length / 2 - ridge_width, 0)
    .rect(slot_length, slot_width)
    .cutBlind(base_thickness + ridge_height)
)

# Five through holes (one central, four offset)
hole_positions = [
    (0, 0),
    (hole_grid_spacing_x / 2, hole_grid_spacing_y / 2),
    (-hole_grid_spacing_x / 2, hole_grid_spacing_y / 2),
    (hole_grid_spacing_x / 2, -hole_grid_spacing_y / 2),
    (-hole_grid_spacing_x / 2, -hole_grid_spacing_y / 2),
]
flange = (
    flange
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

# Fillet outer top edges for safety
flange = flange.faces(">Z").edges().filter(lambda e: e.Length() > 5).fillet(fillet_radius)

# Chamfer outer bottom edges for deburring
flange = flange.faces("<Z").edges().filter(lambda e: e.Length() > 5).chamfer(chamfer_size)

result = flange