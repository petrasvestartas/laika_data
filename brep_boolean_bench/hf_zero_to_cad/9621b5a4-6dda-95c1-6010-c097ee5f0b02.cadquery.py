import cadquery as cq

# Parameters
outer_diameter = 60
bottom_radius = outer_diameter / 2
top_diameter = 40
top_radius = top_diameter / 2
height_total = 30
base_thickness = 5
step_outward = 5
step_height = 5
fillet_radius = 2
guide_pin_diameter = 5
groove_width = 4
groove_depth = 2
groove_offset = bottom_radius - 2

# Helper to get first solid
def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

body = (
    cq.Workplane("XY")
    .moveTo(bottom_radius, 0)
    .lineTo(bottom_radius, base_thickness)
    .lineTo(bottom_radius + step_outward, base_thickness)
    .lineTo(bottom_radius + step_outward, base_thickness + step_height)
    .lineTo(top_radius, base_thickness + step_height)
    .lineTo(top_radius, height_total)
    .lineTo(0, height_total)
    .lineTo(0, 0)
    .close()
    .revolve(360)
    .tag("knob_body")
)

body = body.firstSolid().edges().fillet(fillet_radius)

body = body.workplaneFromTagged("knob_body").hole(guide_pin_diameter)

body = (
    body.firstSolid()
    .faces("|Z")
    .workplane(centerOption="CenterOfMass")
    .center(groove_offset, 0)
    .rect(groove_width, groove_depth)
    .cutBlind(-groove_depth)
)

result = body
