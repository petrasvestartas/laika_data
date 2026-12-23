import cadquery as cq

plate_length = 100.0
plate_width = 80.0
plate_thickness = 5.0
boss_height = 8.0
boss_diameter = 30.0
grid_hole_diameter = 4.0
grid_spacing_x = 12.0
grid_spacing_y = 12.0
grid_margin = 10.0
mount_hole_diameter = 5.0
mount_hole_offset = 8.0
edge_chamfer = 1.0
rib_thickness = 2.0
rib_width = 8.0
rib_length = plate_length - 20.0
rib_hole_diameter = 3.0

base_sketch = (
    cq.Sketch()
    .rect(plate_length, plate_width)
    .circle(boss_diameter / 2.0, mode="s")
)
base = cq.Workplane("XY").placeSketch(base_sketch).extrude(plate_thickness)

num_x = int((plate_length - 2 * grid_margin) // grid_spacing_x) + 1
num_y = int((plate_width - 2 * grid_margin) // grid_spacing_y) + 1
grid = (
    base.faces(">Z")
    .workplane()
    .center(-plate_length / 2 + grid_margin, -plate_width / 2 + grid_margin)
    .rarray(grid_spacing_x, grid_spacing_y, num_x, num_y)
    .hole(grid_hole_diameter)
)

mount = (
    grid.faces(">Z")
    .workplane()
    .pushPoints([
        (mount_hole_offset, mount_hole_offset),
        (plate_length - mount_hole_offset, mount_hole_offset),
        (mount_hole_offset, plate_width - mount_hole_offset),
        (plate_length - mount_hole_offset, plate_width - mount_hole_offset),
    ])
    .hole(mount_hole_diameter)
)

boss = (
    mount.faces(">Z")
    .workplane()
    .center(0, 0)
    .circle(boss_diameter / 2.0)
    .extrude(boss_height)
)

rib_sketch = (
    cq.Sketch()
    .rect(rib_length, rib_width)
    .circle(rib_hole_diameter / 2.0, mode="s")
)

rib = (
    cq.Workplane("XY")
    .center(0, 0)
    .placeSketch(rib_sketch)
    .extrude(rib_thickness)
)

base_chamfered = base.edges().chamfer(edge_chamfer)

result = base_chamfered.union(rib).union(boss).union(mount)
