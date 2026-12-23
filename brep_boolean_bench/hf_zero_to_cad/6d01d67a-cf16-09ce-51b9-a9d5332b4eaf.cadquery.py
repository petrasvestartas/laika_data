import cadquery as cq

# Parameters
base_length = 60.0
base_width = 30.0
base_height = 30.0
wall_thickness = 2.0
grip_extra_radius = 5.0
grip_length = 20.0
groove_width = 6.0
groove_depth = 2.0
fillet_radius = 1.0
chamfer_size = 0.5
inner_radius = 7.0

# Helper to get first solid
def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

# Base rectangular slab
base = (
    cq.Workplane("XZ")
    .rect(base_width, base_height)
    .extrude(base_length)
)

# Rounded finger grip - cylinder at end of slab
grip = (
    cq.Workplane("XZ")
    .center(0, 0)
    .circle(base_width/2 + wall_thickness + grip_extra_radius)
    .extrude(grip_length)
    .translate((0, base_length/2 - grip_length/2, 0))
)

# Combine and center
knob = base.union(grip).translate((0, -base_length/2, 0))

# Central sliding bore along Y axis
knob = (
    knob
    .workplane()
    .center(0, 0)
    .circle(inner_radius)
    .cutThruAll()
)

# Peripheral groove on outer cylindrical surface (+X side)
knob = (
    knob
    .faces(">X")
    .workplane()
    .rect(groove_width, base_length)
    .center(groove_depth/2, 0)
    .cutBlind(-groove_depth)
)

# Fillet outer edges parallel to Y
knob = (
    knob
    .firstSolid()
    .edges("|Y")
    .fillet(fillet_radius)
)

# Chamfer bottom face (<Y) for handling
knob = (
    knob
    .firstSolid()
    .faces("<Y")
    .chamfer(chamfer_size)
)

result = knob