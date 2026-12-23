import cadquery as cq

base_length = 80.0
base_width = 60.0
base_thickness = 5.0
base_chamfer = 1.0
bottom_chamfer = 0.5
hole_diameter = 4.0
hole_pitch_x = 40.0
hole_pitch_y = 30.0
flange_height = 10.0
leg_width = 10.0
leg_length_vertical = 30.0
leg_length_horizontal = 20.0
flange_chamfer = 0.8
pocket_width = 12.0
pocket_height = 8.0
pocket_depth = 4.0

hole_positions = [
    (-hole_pitch_x/2, -hole_pitch_y/2),
    (-hole_pitch_x/2, 0),
    (-hole_pitch_x/2, hole_pitch_y/2),
    (hole_pitch_x/2, -hole_pitch_y/2),
    (hole_pitch_x/2, 0),
    (hole_pitch_x/2, hole_pitch_y/2),
]

base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .edges("|Z").chamfer(base_chamfer)
    .faces("<Z").chamfer(bottom_chamfer)
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

flange = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (0, leg_length_vertical),
        (leg_width, leg_length_vertical),
        (leg_width, leg_width),
        (leg_length_horizontal, leg_width),
        (leg_length_horizontal, 0),
        (0, 0),
    ])
    .close()
    .extrude(flange_height)
    .edges("|Z").chamfer(flange_chamfer)
    .translate((base_length/2 - leg_width, base_width/2 - leg_width, base_thickness))
)

result = base.union(flange)

result = (
    result
    .faces(">Z")
    .workplane()
    .rect(pocket_width, pocket_height)
    .cutBlind(-pocket_depth)
)
