import cadquery as cq

# Parameters
leg_length_x = 70.0
leg_length_y = 50.0
leg_width = 12.0
plate_thickness = 5.0
rib_width = 8.0
rib_height = 8.0
rib_thickness = plate_thickness
edge_chamfer = 0.8
screw_shaft_dia = 5.0
screw_head_dia = 9.0
counterbore_depth = 3.0
edge_clearance = 8.0
pocket_dia = 6.0
pocket_depth = 3.0

# Base L‑profile sketch and extrusion
l_profile = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (leg_length_x, 0),
        (leg_length_x, leg_width),
        (leg_width, leg_width),
        (leg_width, leg_length_y),
        (0, leg_length_y),
        (0, 0)
    ])
    .close()
    .extrude(plate_thickness)
)

# Reinforcing rib placed in interior corner
rib = (
    cq.Workplane("XY")
    .center(leg_width, leg_width)
    .polyline([
        (0, 0),
        (rib_width, 0),
        (0, rib_height),
        (0, 0)
    ])
    .close()
    .extrude(rib_thickness)
)

combined = l_profile.union(rib)

# Pocket for wiring on vertical leg (circular cut)
bracket_with_pocket = (
    combined
    .faces(">Z")
    .workplane()
    .center(leg_width/2, leg_length_y/2)
    .circle(pocket_dia/2)
    .cutBlind(pocket_depth)
)

# Counterbore holes on horizontal leg
hole_positions = [
    (edge_clearance + screw_shaft_dia/2, leg_width/2),
    (leg_length_x - edge_clearance - screw_shaft_dia/2, leg_width/2)
]

bracket_with_holes = (
    bracket_with_pocket
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .cboreHole(screw_shaft_dia, screw_head_dia, counterbore_depth)
)

result = (
    bracket_with_holes
    .edges("|Z")
    .chamfer(edge_chamfer)
)
