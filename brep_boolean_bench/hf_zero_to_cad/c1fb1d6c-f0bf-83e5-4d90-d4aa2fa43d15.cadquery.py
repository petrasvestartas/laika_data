import cadquery as cq

# Dimensions
knob_diameter = 60.0
knob_radius = knob_diameter / 2.0
knob_height = 30.0
wall_thickness = 2.5
bore_diameter = 20.0
through_hole_diameter = 10.0
entry_fillet_radius = 1.0
outer_chamfer = 0.5
slot_width = 4.0
slot_length = 8.0
slot_depth = 2.0
slot_count = 8
slot_radius = knob_radius - wall_thickness - slot_length / 2.0 - 2.0
rib_radius = (bore_diameter / 2.0 + wall_thickness) / 2.0
rib_height = knob_height / 4.0
rib_offset = knob_radius - rib_radius - 1.0

# Helper to get first solid
def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

# Composite profile for revolve
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(knob_radius, 0)
    .lineTo(knob_radius, knob_height)
    .lineTo(bore_diameter / 2.0 + wall_thickness, knob_height)
    .lineTo(bore_diameter / 2.0 + wall_thickness, 0)
    .close()
)

main_body = (
    profile
    .revolve()
    .firstSolid()
    .edges("<Z")
    .chamfer(outer_chamfer)
    .faces("+Z")
    .workplane()
    .tag("top_face")
    .workplaneFromTagged("top_face")
    .circle(bore_diameter / 2.0)
    .cutBlind(-knob_height)
    .faces("+Z")
    .edges()
    .fillet(entry_fillet_radius)
    .workplaneFromTagged("top_face")
    .circle(through_hole_diameter / 2.0)
    .cutBlind(-knob_height)
    .workplaneFromTagged("top_face")
    .rect(slot_length, slot_width)
    .polarArray(radius=slot_radius, count=slot_count, startAngle=0, angle=360)
    .cutBlind(-slot_depth)
)

rib = (
    cq.Workplane("XY")
    .center(rib_offset, 0)
    .circle(rib_radius)
    .extrude(rib_height)
    .translate((0, 0, knob_height / 2 - rib_height / 2))
)

result = main_body.union(rib)
