import cadquery as cq

knob_body_radius = 30.0
knob_body_height = 20.0
flange_radius = 45.0
flange_thickness = 5.0
split_ring_thickness = 2.0
split_ring_gap_width = 6.0
set_screw_hole_diameter = 4.0
fillet_radius = 1.0

profile = (
    cq.Workplane("XZ")
    .polyline([
        (0, 0),
        (flange_radius, 0),
        (flange_radius, flange_thickness),
        (knob_body_radius, flange_thickness),
        (knob_body_radius, flange_thickness + knob_body_height),
        (0, flange_thickness + knob_body_height),
    ])
    .close()
)

result = profile.revolve()

result = result.faces(">X").tag("outer_side")

ring_outer_radius = knob_body_radius + 2.0
ring_inner_radius = knob_body_radius - 2.0
ring_center_z = flange_thickness + knob_body_height / 2.0

ring = (
    cq.Workplane("XY", origin=(0, 0, ring_center_z))
    .circle(ring_outer_radius)
    .extrude(split_ring_thickness)
    .faces("<Z")
    .workplane()
    .hole(ring_inner_radius * 2)
)

split_gap = (
    cq.Workplane("XY")
    .center(ring_outer_radius, 0)
    .rect(split_ring_thickness * 2, split_ring_gap_width)
    .extrude(split_ring_thickness * 2)
    .translate((0, 0, ring_center_z - split_ring_thickness))
)

result = result.union(ring).cut(split_gap)

result = result.workplaneFromTagged("outer_side").hole(set_screw_hole_diameter)

result = result.edges(">Z").fillet(fillet_radius)
