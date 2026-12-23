import cadquery as cq

outer_radius = 30.0
knob_height = 20.0
wall_thickness = 5.0
inner_radius = outer_radius - wall_thickness
fillet_radius = 1.5
countersink_diameter = 6.0
countersink_angle = 45.0
screw_hole_diameter = 2.0
shaft_hole_radius = 6.0
base_width = 50.0
base_depth = 30.0
base_thickness = 4.0
mount_hole_diameter = 3.0
mount_hole_spacing = 20.0

# Create knob body by revolving a composite profile
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(0, knob_height - fillet_radius)
    .threePointArc((fillet_radius, knob_height - fillet_radius), (outer_radius, knob_height))
    .lineTo(outer_radius, 0)
    .close()
)
knob_body = profile.revolve()

# Countersunk screw hole on top using offset workplane
knob_body = (
    knob_body.workplane(offset=knob_height)
    .cskHole(screw_hole_diameter, countersink_diameter, countersink_angle, knob_height)
)

# Hollow interior
hollow_cutter = cq.Workplane("XY").circle(inner_radius).extrude(knob_height)
knob_body = knob_body.cut(hollow_cutter)

# Central shaft passage
shaft_cutter = cq.Workplane("XY").circle(shaft_hole_radius).extrude(knob_height + 5)
knob_body = knob_body.cut(shaft_cutter)

# Add mounting flange at bottom
flange = (
    cq.Workplane("XY")
    .rect(base_width, base_depth)
    .extrude(base_thickness)
)

# Create mounting holes pattern on flange
hole1 = (
    cq.Workplane("XY")
    .center(-mount_hole_spacing/2, 0)
    .circle(mount_hole_diameter/2)
    .extrude(base_thickness)
)
hole2 = (
    cq.Workplane("XY")
    .center(mount_hole_spacing/2, 0)
    .circle(mount_hole_diameter/2)
    .extrude(base_thickness)
)
hole_pattern = hole1.union(hole2)
flange = flange.cut(hole_pattern)

# Combine knob and flange
result = knob_body.union(flange)

# Apply fillet to outer vertical edges for safety
result = result.edges("|Z").fillet(fillet_radius)
