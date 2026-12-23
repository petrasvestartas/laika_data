import cadquery as cq

# Parameter definitions
plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
plate_chamfer = 0.5
mount_hole_diameter = 5.0
mount_hole_offset = 10.0
boss_length = 40.0
boss_width = 30.0
boss_height = 15.0
boss_fillet_radius = 3.0
boss_offset_y = plate_width/2 - boss_width/2 - 10.0
groove_length = 30.0
groove_width = 20.0
groove_depth = 3.0
groove_offset_y = boss_offset_y
rib_height = 3.0
rib_width = 20.0
rib_thickness = 4.0
rib_spacing = 15.0
rib_count = 2

# Base plate creation
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)
# Chamfer outer vertical edges of plate
plate = plate.edges("|Z").chamfer(plate_chamfer)
# Mounting holes at four corners
hole_positions = [
    (-plate_length/2 + mount_hole_offset, -plate_width/2 + mount_hole_offset),
    ( plate_length/2 - mount_hole_offset, -plate_width/2 + mount_hole_offset),
    (-plate_length/2 + mount_hole_offset,  plate_width/2 - mount_hole_offset),
    ( plate_length/2 - mount_hole_offset,  plate_width/2 - mount_hole_offset),
]
plate = (
    plate
    .faces("<Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_diameter)
)
# Add rectangular boss on top of plate
boss = (
    plate
    .faces(">Z")
    .workplane()
    .center(0, boss_offset_y)
    .rect(boss_length, boss_width)
    .extrude(boss_height)
)
# Fillet the top edges of the boss
boss = boss.faces(">Z").edges().fillet(boss_fillet_radius)
# Mill a rectangular groove into the boss top surface
boss = (
    boss
    .faces(">Z")
    .workplane()
    .center(0, groove_offset_y)
    .rect(groove_length, groove_width)
    .cutBlind(-groove_depth)
)
# Add reinforcing ribs on the underside of the plate
rib_base = (
    boss
    .faces("<Z")
    .workplane()
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)
# Create an array of ribs spaced along the X direction
ribs = rib_base
for i in range(1, rib_count):
    offset = i * rib_spacing
    ribs = ribs.union(
        rib_base.translate((offset, 0, 0))
    )
# Combine ribs with the rest of the part
result = ribs
