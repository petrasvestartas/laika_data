import cadquery as cq

# Dimensions (max 100 units)
plate_width = 80.0
plate_height = 60.0
plate_thickness = 5.0
corner_radius = 8.0
hole_diameter = 20.0
chamfer_distance = 1.5
pocket_width = 30.0
pocket_height = 15.0
pocket_depth = 3.0

# Base plate profile using lines and a three-point arc for a rounded corner
result = (
    cq.Workplane("XY")
    .moveTo(-plate_width / 2, -plate_height / 2)
    .lineTo(plate_width / 2, -plate_height / 2)
    .lineTo(plate_width / 2, plate_height / 2 - corner_radius)
    .threePointArc(
        (plate_width / 2 - corner_radius, plate_height / 2),
        (-plate_width / 2, plate_height / 2),
    )
    .close()
    .extrude(plate_thickness)
    # Central circular hole
    .faces(">Z")
    .workplane()
    .hole(hole_diameter)
    # Side pocket feature
    .faces(">Z")
    .workplane()
    .center(-plate_width / 4, 0)
    .rect(pocket_width, pocket_height)
    .cutBlind(pocket_depth)
    # Chamfer outer edges for safety
    .edges()
    .chamfer(chamfer_distance)
)
