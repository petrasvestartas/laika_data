import cadquery as cq

outer_diameter = 80.0
inner_diameter = 40.0
ring_thickness = 10.0
groove_width = 6.0
groove_depth = 5.0
fillet_radius = 1.0
chamfer_distance = 0.5
set_screw_hole_diameter = 4.0
set_screw_offset = 30.0
set_screw_count = 4

ring_profile = (
    cq.Sketch()
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
)

base_ring = (
    cq.Workplane("XY")
    .placeSketch(ring_profile)
    .extrude(ring_thickness)
)

groove_box = (
    cq.Workplane("XY")
    .center(outer_diameter/2 - groove_width/2, 0)
    .box(groove_width, ring_thickness, groove_depth, centered=(True, True, False))
)

ring_with_groove = base_ring.cut(groove_box)

ring_fillet = ring_with_groove.faces(">Z").edges().fillet(fillet_radius)

ring_chamfered = ring_fillet.edges("|Z").chamfer(chamfer_distance)

result = (
    ring_chamfered
    .faces(">Z")
    .workplane()
    .pushPoints([
        (set_screw_offset, 0),
        (0, set_screw_offset),
        (-set_screw_offset, 0),
        (0, -set_screw_offset)
    ])
    .hole(set_screw_hole_diameter)
)
