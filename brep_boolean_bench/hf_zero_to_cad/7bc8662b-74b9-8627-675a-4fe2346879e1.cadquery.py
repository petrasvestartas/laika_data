import cadquery as cq

# Parameters
base_diameter = 20.0
top_diameter = 12.0
knob_height = 30.0
shoulder_fillet_radius = 2.0
lever_length = 25.0
lever_width = 7.0
lever_thickness = 3.0
clearance_hole_diameter = 5.0
top_edge_fillet = 1.0
lever_overlap = 0.6

# Helper to retain first solid after modifications
def first_solid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.first_solid = first_solid

# Build knob body by revolving a composite profile
profile = (
    cq.Workplane("XZ")
    .center(0, 0)
    .lineTo(base_diameter/2, 0)
    .lineTo(base_diameter/2, knob_height - shoulder_fillet_radius)
    .threePointArc((base_diameter/2 - shoulder_fillet_radius, knob_height), (top_diameter/2, knob_height))
    .lineTo(0, knob_height)
    .close()
)

body = profile.revolve()

# Fillet on top outer edge for comfort
body = (
    body.first_solid()
    .edges("<Z")
    .fillet(top_edge_fillet)
)

# Clearance hole through central axis before adding lever
body = (
    body.first_solid()
    .faces("<Z")
    .workplane()
    .hole(clearance_hole_diameter)
)

# Create offset lever as a rectangular block intersecting the body slightly
lever = (
    cq.Workplane("XY")
    .box(lever_length, lever_width, lever_thickness)
    .translate((base_diameter/2 + lever_length/2 - lever_overlap, 0, knob_height/2))
)

# Combine lever with body (fusion)
result = body.union(lever)
