import cadquery as cq

# Parameters
knob_width = 60.0
knob_depth = 40.0
knob_height = 20.0
wall_thk = 2.0
fillet_rad = 3.0
chamfer_dist = 1.0
boss_dia = 12.0
boss_height = 8.0

# Helper to get first solid after operations
def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

# Base rectangular knob body
base = (
    cq.Workplane("XY")
    .rect(knob_width, knob_depth)
    .extrude(knob_height)
    .firstSolid()
    .edges("|Z")
    .fillet(fillet_rad)
    .faces("<Z")
    .chamfer(chamfer_dist)
)

# Create a hollow interior using shell operation
hollow = base.shell(wall_thk)

# Add central mounting boss inside the hollow cavity
# Workplane on the inner top face (the face opposite to the original bottom)
boss = (
    hollow
    .faces(">Z")
    .workplane(offset=-wall_thk)  # offset into the cavity by wall thickness
    .center(0, 0)
    .circle(boss_dia / 2)
    .extrude(boss_height)
)

# Tag a workplane for potential attachment features
result = (
    boss
    .faces("<Z")
    .workplane()
    .tag("attachment_wp")
    # Example of an attachment pad (non‑functional placeholder)
    .center(0, 0)
    .rect(10, 10)
    .extrude(2)
)
