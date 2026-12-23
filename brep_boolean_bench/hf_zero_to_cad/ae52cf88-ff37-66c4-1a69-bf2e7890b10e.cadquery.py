import cadquery as cq

# Parameters
base_radius = 12.0
base_height = 10.0
knob_dome_radius = 25.0
through_hole_diameter = 6.0
fillet_radius = 1.0
rib_width = 2.0
rib_height = 8.0
rib_depth = 2.0
rib_count = 6
pocket_diameter = 10.0
pocket_depth = 2.0
pocket_offset = 3.0

# Base cylinder
base = cq.Workplane("XY").circle(base_radius).extrude(base_height)

# Hemispherical dome using revolve of quarter-circle profile
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(knob_dome_radius, 0)
    .threePointArc((knob_dome_radius, knob_dome_radius), (0, knob_dome_radius))
    .close()
)
hemisphere = profile.revolve().translate((0, 0, base_height))

# Combine base and dome
knob_body = base.union(hemisphere)

# Central through-hole (cut through entire part)
knob_hole = knob_body.faces(">Z").workplane().hole(through_hole_diameter)

# Shallow top pocket for attachment (placed on dome surface)
pocket = (
    cq.Workplane("XY")
    .center(0, base_height + knob_dome_radius - pocket_offset)
    .circle(pocket_diameter / 2)
    .extrude(-pocket_depth)
)
knob_with_pocket = knob_hole.cut(pocket)

# Add radial ribs for grip using a loop
knob_with_ribs = knob_with_pocket
for i in range(rib_count):
    angle = i * 360.0 / rib_count
    rib = (
        cq.Workplane("XY")
        .center(base_radius, base_height / 2)
        .rotate((0, 0, 0), (0, 0, 1), angle)
        .rect(rib_width, rib_height)
        .extrude(rib_depth)
    )
    knob_with_ribs = knob_with_ribs.union(rib)

# Fillet the lower outer edge (bottom of base)
result = knob_with_ribs.edges("<Z").fillet(fillet_radius)
