import cadquery as cq

# Dimensions (max 100 units)
knob_length = 80.0  # length along X
knob_height = 30.0  # total height Y
wall_thickness = 2.0
fillet_radius = 2.0
chamfer_dist = 1.0
# Dovetail parameters
dovetail_width_top = 20.0
dovetail_width_bottom = 30.0
dovetail_depth = 10.0
# Finger ergonomic groove radius
groove_radius = 5.0
# Mounting hole
hole_diameter = 4.0
hole_offset = 15.0

# Helper method to get the solid object for later edge/face ops
def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

# Start building the knob
base_profile = (
    cq.Workplane("XZ")
    # Composite profile: start with a rectangle, add a central rounded groove for finger, and a side cutout for ergonomics
    .moveTo(-knob_length/2, -knob_height/2)
    .lineTo(knob_length/2 - groove_radius, -knob_height/2)
    .threePointArc((knob_length/2, -knob_height/2 + groove_radius), (knob_length/2, 0))
    .lineTo(knob_length/2, knob_height/2)
    .lineTo(-knob_length/2, knob_height/2)
    .close()
    .extrude(wall_thickness)
)

# Add ergonomic finger groove on the side (cut) – create a pocket
ergonomic_groove = (
    base_profile
    .faces("<Z")
    .workplane()
    .center(0, -knob_height/4)
    .rect(groove_radius*2, knob_height/2)
    .cutBlind(-wall_thickness/2)
)

# Create a dovetail slot on the underside (Y negative direction)
# Sketch dovetail shape on bottom face
slot = (
    ergonomic_groove
    .faces("<Y")
    .workplane()
    .moveTo(-dovetail_width_bottom/2, 0)
    .lineTo(-dovetail_width_top/2, -dovetail_depth)
    .lineTo(dovetail_width_top/2, -dovetail_depth)
    .lineTo(dovetail_width_bottom/2, 0)
    .close()
    .cutBlind(-wall_thickness)
)

# Add mounting holes on the front face (>Y)
holes = (
    slot
    .faces(">Y")
    .workplane()
    .pushPoints([(-hole_offset, 0), (hole_offset, 0)])
    .hole(hole_diameter)
)

# Apply fillet to vertical edges for ergonomics
filleted = (
    holes
    .firstSolid()
    .edges("|Y")
    .fillet(fillet_radius)
)

# Chamfer the front edge (front face >Y outer perimeter)
result = (
    filleted
    .firstSolid()
    .faces(">Y")
    .chamfer(chamfer_dist)
)
