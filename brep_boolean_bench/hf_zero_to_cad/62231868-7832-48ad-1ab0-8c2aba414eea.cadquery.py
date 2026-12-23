import cadquery as cq

tooth_pitch = 5.0
tooth_thickness = 2.0  # not directly used, shape defined by pitch
root_height = 4.0
reinforcement_height = 2.0
rack_thickness = 10.0
repeats = 56
chamfer_dist = 0.5

mid_x = tooth_pitch / 2.0
peak_y = root_height + reinforcement_height

# 2D tooth profile points (counter‑clockwise)
points_tooth = [
    (0, 0),
    (tooth_pitch, 0),
    (tooth_pitch, root_height),
    (mid_x, peak_y),
    (0, root_height)
]

# Create one tooth solid
one_tooth = (
    cq.Workplane("XY")
    .polyline(points_tooth)
    .close()
    .extrude(rack_thickness)
)

# Build full rack by linear array of teeth
rack = cq.Workplane("XY")
for i in range(repeats):
    rack = rack.union(one_tooth.translate((i * tooth_pitch, 0, 0)))

# Apply front chamfer on the +Y face
result = (
    rack
    .faces(">Y")
    .edges()
    .chamfer(chamfer_dist)
)
