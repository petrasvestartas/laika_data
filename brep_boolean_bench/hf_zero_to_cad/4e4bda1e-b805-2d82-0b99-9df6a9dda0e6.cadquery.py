import cadquery as cq

# Parameters
cover_width = 80.0
cover_height = 60.0
cover_thickness = 5.0
pin_diameter = 4.0
pin_height = 3.0
pin_offset_x = 12.0
pin_offset_y = 12.0
hole_diameter = 4.2
edge_chamfer = 0.8
inner_slot_width = 30.0
inner_slot_height = 20.0

# Base cover extrusion
base = (
    cq.Workplane('XY')
    .rect(cover_width, cover_height)
    .extrude(cover_thickness)
)

# Internal rectangular pocket through full thickness
base = (
    base
    .faces('>Z')
    .workplane()
    .rect(inner_slot_width, inner_slot_height)
    .cutBlind(-cover_thickness)
)

# Chamfer external edges of the base cover
base = base.edges().chamfer(edge_chamfer)

# Define pin grid positions (four pins symmetrically placed)
pin_positions = [
    ( pin_offset_x,  pin_offset_y),
    (-pin_offset_x,  pin_offset_y),
    ( pin_offset_x, -pin_offset_y),
    (-pin_offset_x, -pin_offset_y),
]

# Create alignment pins on top surface
pins = (
    base
    .faces('>Z')
    .workplane()
    .pushPoints(pin_positions)
    .circle(pin_diameter / 2)
    .extrude(pin_height)
)

# Combine cover with pins
combined = base.union(pins)

# Drill matching clearance holes through cover and pins
combined = (
    combined
    .faces('<Z')
    .workplane()
    .pushPoints(pin_positions)
    .circle(hole_diameter / 2)
    .cutBlind(-(cover_thickness + pin_height))
)

result = combined
