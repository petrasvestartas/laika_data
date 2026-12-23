import cadquery as cq

# Parameters
knob_total_height = 60.0
base_radius = 20.0
cyl_section_height = 30.0
cone_tip_height = 15.0
cone_tip_radius = 8.0
wall_thickness = 2.0
fillet_radius = 1.5
chamfer_distance = 0.5
slot_width = 10.0
slot_length = 30.0
slot_depth = wall_thickness
hole_diameter = 4.0
num_holes = 4
hole_circle_radius = 15.0

# Helper to retrieve first solid

def first_solid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.first_solid = first_solid

# 2D profile with built‑in filleted transition
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(base_radius, 0)
    .lineTo(base_radius, cyl_section_height - fillet_radius)
    .threePointArc((base_radius, cyl_section_height), (cone_tip_radius + fillet_radius, cyl_section_height + cone_tip_height - fillet_radius))
    .lineTo(cone_tip_radius, cyl_section_height + cone_tip_height)
    .lineTo(0, cyl_section_height + cone_tip_height)
    .close()
)

# Revolve to generate solid knob core
core = (
    profile
    .revolve(360)
    .first_solid()
    .faces("<Z")
    .chamfer(chamfer_distance)
)

# Uniform wall thickness using shell operation
hollow = core.shell(-wall_thickness)

# Longitudinal sliding slot
with_slot = (
    hollow
    .faces('>Z')
    .workplane()
    .center(0, cyl_section_height / 2)
    .rect(slot_width, slot_length)
    .cutBlind(-slot_depth)
)

# Tag base for mounting holes
base_tagged = (
    with_slot
    .faces('<Z')
    .workplane()
    .tag('base_wp')
)

# Mounting holes around base
result = (
    base_tagged
    .workplaneFromTagged('base_wp')
    .polarArray(hole_circle_radius, 0, 360, num_holes)
    .hole(hole_diameter)
)
