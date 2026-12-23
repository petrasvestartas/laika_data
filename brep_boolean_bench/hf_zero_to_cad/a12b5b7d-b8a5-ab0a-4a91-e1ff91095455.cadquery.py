import cadquery as cq

# -------------------- Parameters --------------------
block_width = 80.0          # X dimension of main block
block_depth = 50.0          # Y dimension of main block
block_height = 20.0         # Z extrusion of block
boss_diameter = 20.0        # Circular boss added to block profile
slot_width = 30.0           # Width of rectangular slot cut through block
slot_depth = 40.0           # Depth of slot (Y direction)
top_plate_thickness = 5.0   # Thickness of upper plate
top_plate_extension = 20.0  # Extension of plate beyond block in X
top_plate_height = 15.0     # Height of plate extrusion (Z)
chamfer_size = 1.0          # Size of edge chamfer
hole_diameter = 5.0         # Diameter of tapped holes
hole_depth = top_plate_thickness + 2.0
hole_pitch_x = 25.0
hole_pitch_y = 20.0
hole_rows = 2
hole_cols = 2
rib_thickness = 4.0
rib_width = 8.0

# -------------------- Base Block with Composite Sketch --------------------
base = (
    cq.Workplane("XY")
    .sketch()
    .rect(block_width, block_depth)            # outer rectangle
    .circle(boss_diameter)                     # circular boss
    .finalize()
    .extrude(block_height)
)

# Cut a rectangular slot through the block (non‑trivial feature)
base = (
    base
    .faces("<Z")
    .workplane()
    .rect(slot_width, slot_depth)
    .cutBlind(-block_height)  # cut through entire thickness
)

# -------------------- Top Plate (offset on +Z) --------------------
plate = (
    base
    .faces(">Z")
    .workplane()
    .rect(block_width + top_plate_extension, block_depth)
    .extrude(top_plate_thickness)
)

# -------------------- Side Ribs for Stiffness --------------------
# Rib on the -Y side
rib_minus_y = (
    plate
    .faces("<Y")
    .workplane(offset=0)
    .rect(rib_width, rib_thickness)
    .extrude(block_height)
)
# Rib on the +Y side
rib_plus_y = (
    rib_minus_y
    .faces(">Y")
    .workplane(offset=0)
    .rect(rib_width, rib_thickness)
    .extrude(block_height)
)

# -------------------- Tapped Hole Pattern on Top Surface --------------------
# Create a grid of holes centered on the plate
hole_positions = [
    (
        ( - (hole_cols - 1) / 2.0 * hole_pitch_x) + i * hole_pitch_x,
        ( - (hole_rows - 1) / 2.0 * hole_pitch_y) + j * hole_pitch_y,
    )
    for i in range(hole_cols)
    for j in range(hole_rows)
]

with_holes = (
    rib_plus_y
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(hole_positions)
    .hole(hole_diameter, depth=hole_depth)
)

# -------------------- Chamfer on Exterior Vertical Edges --------------------
result = (
    with_holes
    .edges("|Z and >X")
    .chamfer(chamfer_size)
)
