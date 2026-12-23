import cadquery as cq
from types import SimpleNamespace as Measures

measures = Measures(
    plate_width = 80.0,
    plate_depth = 80.0,
    plate_thickness = 8.0,
    central_hole_diameter = 30.0,
    rib_width = 8.0,
    rib_length = 30.0,
    rib_height = 4.0,
    rib_offset = 25.0,
    chamfer_distance = 1.0
)
m = measures

base = (
    cq.Workplane("XY")
    .rect(m.plate_width, m.plate_depth)
    .extrude(m.plate_thickness)
)

# Chamfer outer edges for safety
base = base.edges("|Z").chamfer(m.chamfer_distance)

# Add central reinforcement hole
base = base.faces(">Z").workplane().hole(m.central_hole_diameter)

# Define rib positions (centered on each side)
rib_positions = [
    (0, m.rib_offset),
    (0, -m.rib_offset),
    (m.rib_offset, 0),
    (-m.rib_offset, 0)
]

rib = (
    cq.Workplane("XY")
    .rect(m.rib_width, m.rib_length)
    .extrude(m.rib_height)
)

# Add ribs to base
for pos in rib_positions:
    base = base.union(rib.translate((pos[0], pos[1], m.plate_thickness)))

result = base