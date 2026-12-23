import cadquery as cq

plate_length = 80.0
plate_width = 40.0
plate_thickness = 5.0
leg_length = 50.0
leg_width = 30.0
boss_across_flats = 20.0
boss_height = 12.0
boss_interlock = 0.5
tap_hole_diameter = 6.0
tap_hole_depth = 8.0
mount_hole_diameter = 5.0
mount_hole_spacing = 25.0
fillet_radius = 2.0
chamfer_distance = 1.0

# Base L‑shaped bracket profile
result = (cq.Workplane('XY')
    .polyline([
        (0, 0),
        (plate_length, 0),
        (plate_length, plate_width),
        (leg_width, plate_width),
        (leg_width, leg_length + plate_width),
        (0, leg_length + plate_width),
        (0, 0)
    ])
    .close()
    .extrude(plate_thickness)
)

# Add hexagonal boss with a slight interlock into the base
result = (result.faces('>Z')
    .workplane(offset=-boss_interlock)
    .center(plate_length/2, plate_width/2)
    .polygon(6, boss_across_flats)
    .extrude(boss_height + boss_interlock, combine='a')
)

# Blind tapped hole in the boss (partial depth)
result = (result.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .center(plate_length/2, plate_width/2)
    .hole(tap_hole_diameter, depth=tap_hole_depth)
)

# Mounting holes pattern on the vertical leg side
result = (result.faces('>Y')
    .workplane(centerOption='CenterOfBoundBox')
    .center(leg_width/2, leg_length/2 + plate_width)
    .rect(mount_hole_spacing, mount_hole_spacing, forConstruction=True)
    .vertices()
    .hole(mount_hole_diameter)
)

# Fillet outer vertical edges for safety
result = result.edges('|Z').fillet(fillet_radius)

# Chamfer outer horizontal edges for additional deburring
result = result.edges('#Z').chamfer(chamfer_distance)
