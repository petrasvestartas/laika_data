
import cadquery as cq

# Parameter definitions
plate_width = 80.0
plate_height = 60.0
plate_thickness = 8.0
rib_base_width = 40.0
rib_height = 30.0
rib_thickness = 6.0
hole_diameter = 20.0
corner_hole_diameter = 6.0
corner_hole_offset = 10.0
stiffener_width = plate_width * 0.6
stiffener_thickness = 8.0
stiffener_height = 4.0
boss_diameter = 12.0
boss_height = 6.0
chamfer_distance = 1.0

# Base plate with chamfer on its outer vertical edges
base_plate = (
    cq.Workplane("XY")
    .rect(plate_width, plate_height)
    .extrude(plate_thickness)
    .edges("|Z")
    .chamfer(chamfer_distance)
)

# Triangular reinforcement rib on the back side (attached to bottom of plate)
rib = (
    cq.Workplane("XY")
    .workplane(offset=-rib_thickness)
    .polyline([
        (-rib_base_width / 2, 0),
        (rib_base_width / 2, 0),
        (0, rib_height),
    ])
    .close()
    .extrude(rib_thickness)
)

# Center stiffening bar on the top side
stiffener = (
    cq.Workplane("XY")
    .workplane(offset=plate_thickness)
    .rect(stiffener_width, stiffener_thickness)
    .extrude(stiffener_height)
)

# Central boss on top face
boss = (
    cq.Workplane("XY")
    .workplane(offset=plate_thickness + stiffener_height)
    .circle(boss_diameter / 2)
    .extrude(boss_height)
)

# Assemble all features
combined = base_plate.union(rib).union(stiffener).union(boss)

# Central circular hole through entire part
combined = combined.faces(">Z").workplane().hole(hole_diameter)

# Corner mounting holes (symmetrically placed)
corner_points = [
    (-plate_width / 2 + corner_hole_offset, -plate_height / 2 + corner_hole_offset),
    ( plate_width / 2 - corner_hole_offset, -plate_height / 2 + corner_hole_offset),
    ( plate_width / 2 - corner_hole_offset,  plate_height / 2 - corner_hole_offset),
    (-plate_width / 2 + corner_hole_offset,  plate_height / 2 - corner_hole_offset),
]
combined = combined.faces(">Z").workplane().pushPoints(corner_points).hole(corner_hole_diameter)

result = combined
