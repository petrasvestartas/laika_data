import cadquery as cq

# Parameters
bracket_length = 80.0
bracket_width = 30.0
bracket_thickness = 6.0
edge_radius = 2.0
chamfer_size = 0.5
slot_width = 8.0
slot_height = 20.0
slot_offset_y = 0.0
slot_offset_x = 10.0
rib_thickness = 2.0
rib_height = 4.0
rib_length = 30.0
hole_diameter = 4.0
hole_spacing = 30.0
edge_clearance = 5.0

# Base plate sketch and extrusion
base = (
    cq.Workplane("XY")
    .box(bracket_length, bracket_width, bracket_thickness, centered=(True, True, False))
)

# Add rolled edge (fillet) on top perimeter edges
rolled = (
    base.edges("|Z and (not <Z)")
    .fillet(edge_radius)
)

# Add wiring slot (centered along width, offset from one end)
slot = (
    rolled.faces(">Z")
    .workplane()
    .center(-bracket_length/2 + slot_offset_x + slot_width/2, slot_offset_y)
    .rect(slot_width, slot_height)
    .cutBlind(-bracket_thickness)
)

# Add reinforcing rib on bottom side
rib = (
    slot.faces("<Z")
    .workplane()
    .center(-bracket_length/2 + rib_length/2 + edge_clearance, 0)
    .rect(rib_length, bracket_width - 2*edge_clearance)
    .extrude(rib_thickness)
)

# Subtract rib from base to create pocket then add material back (rib as stiffener)
# Actually create rib by extruding a pocket and then add material back as solid rib
rib_pocket = (
    rib.faces("<Z")
    .workplane()
    .center(0, 0)
    .rect(rib_length, bracket_width - 2*edge_clearance)
    .cutBlind(-rib_height)
)

# Add rib solid on bottom (integrated)
stiff_rib = (
    rib_pocket.faces("<Z")
    .workplane()
    .center(0, 0)
    .rect(rib_length, bracket_width - 2*edge_clearance)
    .extrude(rib_height)
)

# Combine base with stiff rib
combined = slot.union(stiff_rib)

# Add mounting holes pattern on top surface
holes = (
    combined.faces(">Z")
    .workplane()
    .pushPoints([
        (-bracket_length/2 + edge_clearance, -bracket_width/2 + edge_clearance),
        (-bracket_length/2 + edge_clearance, bracket_width/2 - edge_clearance),
        (bracket_length/2 - edge_clearance, -bracket_width/2 + edge_clearance),
        (bracket_length/2 - edge_clearance, bracket_width/2 - edge_clearance),
    ])
    .hole(hole_diameter)
)

# Add chamfer to all outer vertical edges
final = (
    holes.edges("|Z and (not <Z)")
    .chamfer(chamfer_size)
)

result = final