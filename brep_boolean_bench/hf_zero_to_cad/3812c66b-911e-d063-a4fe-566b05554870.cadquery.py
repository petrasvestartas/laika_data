import cadquery as cq

# Parameters
knob_diameter = 60.0
stem_diameter = 20.0
stem_length = 30.0
knob_extra_height = 15.0
transition_radius = 5.0
base_rim_width = 8.0
base_thickness = 4.0
central_hole_diameter = 6.0
mount_hole_diameter = 3.0
mount_hole_offset = 12.0
chamfer_distance = 1.0

# Helper to ensure operations apply to first solid

def firstSolid(self):
    return self.newObject([self.findSolid()])

cq.Workplane.firstSolid = firstSolid

# Radii
stem_radius = stem_diameter / 2.0
knob_radius = knob_diameter / 2.0
base_outer_radius = stem_radius + base_rim_width

# Create revolved knob profile
profile = (
    cq.Workplane("XZ")
    .moveTo(stem_radius, 0)
    .lineTo(stem_radius, stem_length)
    .threePointArc((stem_radius + transition_radius, stem_length + transition_radius), (knob_radius, stem_length + knob_extra_height/2.0))
    .lineTo(knob_radius, stem_length + knob_extra_height)
    .lineTo(stem_radius, stem_length + knob_extra_height)
    .close()
)

# Revolve profile to create knob
knob_body = (
    profile
    .revolve(360)
    .firstSolid()
    .edges()
    .chamfer(chamfer_distance)
    .tag("knob_outer")
)

# Add central bore through knob
knob_with_hole = (
    knob_body
    .faces(">Z")
    .workplane()
    .hole(central_hole_diameter)
)

# Add base rim as a cylindrical extension on bottom face
knob_with_base = (
    knob_with_hole
    .faces("<Z")
    .workplane()
    .circle(base_outer_radius)
    .extrude(base_thickness)
)

# Add mounting holes pattern on base rim
result = (
    knob_with_base
    .faces("<Z")
    .workplane()
    .pushPoints([
        (mount_hole_offset, mount_hole_offset),
        (-mount_hole_offset, mount_hole_offset),
        (mount_hole_offset, -mount_hole_offset),
        (-mount_hole_offset, -mount_hole_offset)
    ])
    .hole(mount_hole_diameter)
)
