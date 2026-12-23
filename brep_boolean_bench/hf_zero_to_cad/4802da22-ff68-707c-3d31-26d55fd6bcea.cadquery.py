import cadquery as cq

# Parameters
bracket_width = 70.0
bracket_thickness = 8.0
hinge_radius = 20.0
hinge_leaf_length = 30.0
pocket_width = 30.0
pocket_height = 20.0
pocket_depth = 6.0
mount_hole_d = 6.0
mount_counterbore_d = 10.0
mount_counterbore_depth = 4.0
chamfer_dist = 1.0

# Hinge leaf profile (XZ plane) revolved around Y axis
leaf = (
    cq.Workplane('XZ')
    .polyline([
        (hinge_radius, 0),
        (hinge_radius + bracket_thickness, 0),
        (hinge_radius + bracket_thickness, hinge_leaf_length),
        (hinge_radius, hinge_leaf_length),
    ])
    .close()
    .revolve(360, (0, 0, 0), (0, 1, 0))
)

# Base plate on XY plane, centered, extrusion in Z
plate = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(bracket_width, bracket_thickness)
    .extrude(bracket_thickness)
)

# Combine leaf and plate
bracket = leaf.union(plate)

# Recessed pocket on top face
bracket = (
    bracket.faces('>Z')
    .workplane()
    .center(0, 0)
    .rect(pocket_width, pocket_height)
    .cutBlind(-pocket_depth)
)

# Counterbore: larger shallow cut then through hole
bracket = (
    bracket.faces('>Z')
    .workplane()
    .center(0, 0)
    .cylinder(mount_counterbore_depth, mount_counterbore_d / 2.0, combine='cut')
)
bracket = (
    bracket.faces('>Z')
    .workplane()
    .center(0, 0)
    .hole(mount_hole_d, depth=hinge_leaf_length + bracket_thickness)
)

# Chamfer edges parallel to Z
bracket = bracket.edges('|Z').chamfer(chamfer_dist)

result = bracket