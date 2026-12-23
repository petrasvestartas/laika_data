import cadquery as cq

base_length = 80.0
base_width = 80.0
base_thickness = 6.0
rib_width = 10.0
rib_length = 40.0
rib_height = 12.0
hex_outer_radius = 30.0
frame_clearance = 2.0
hex_inner_radius = hex_outer_radius - frame_clearance
frame_height = 8.0
hole_diameter = 5.5
hole_pattern_radius = 35.0
chamfer_size = 0.5

base_with_rib = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
    .faces(">Z")
    .workplane()
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)

frame_ring = (
    cq.Workplane("XY")
    .polygon(6, hex_outer_radius)
    .extrude(frame_height)
    .faces(">Z")
    .workplane()
    .polygon(6, hex_inner_radius)
    .cutBlind(-frame_height)
)

result = (
    base_with_rib.union(frame_ring)
    .edges("|Z")
    .chamfer(chamfer_size)
    .faces(">Z")
    .workplane()
    .polarArray(radius=hole_pattern_radius, startAngle=0, angle=360, count=6)
    .hole(hole_diameter)
)
