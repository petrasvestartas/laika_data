import cadquery as cq

# Dimensions
bracket_length = 80.0
bracket_width = 40.0
bracket_thickness = 8.0
wall_thickness = 4.0

pocket_length = 30.0
pocket_width = 20.0
pocket_depth = 4.0

fillet_radius = 2.0
chamfer_distance = 1.0

mount_hole_diameter = 5.0
mount_hole_offset = 10.0

# Base profile sketch with tab and inner cutout
profile = (
    cq.Workplane("XY")
    .moveTo(-bracket_length/2, -bracket_width/2)
    .line(bracket_length, 0)
    .line(0, bracket_width - wall_thickness)
    .line(-bracket_length/2 + wall_thickness, 0)  # step towards center
    .threePointArc((-bracket_length/2 + wall_thickness/2, bracket_width - wall_thickness + wall_thickness/2),
                  (-bracket_length/2, bracket_width - wall_thickness + wall_thickness))
    .line(0, -bracket_width + wall_thickness)
    .close()
)

# Extrude to create solid bracket
solid_bracket = profile.extrude(bracket_thickness)

# Add fillet to outer vertical edges
solid_bracket = solid_bracket.edges("|Z").fillet(fillet_radius)

# Add chamfer to top front edge for safety
solid_bracket = solid_bracket.edges("<Y and >Z").chamfer(chamfer_distance)

# Create milled pocket on top face
pocket = (
    solid_bracket.faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(pocket_length, pocket_width)
    .cutBlind(pocket_depth)
)

# Add mounting holes symmetric about center on top face
hole_positions = [
    (mount_hole_offset, mount_hole_offset),
    (-mount_hole_offset, mount_hole_offset),
    (-mount_hole_offset, -mount_hole_offset),
    (mount_hole_offset, -mount_hole_offset)
]
result = (
    pocket.faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_diameter)
)
