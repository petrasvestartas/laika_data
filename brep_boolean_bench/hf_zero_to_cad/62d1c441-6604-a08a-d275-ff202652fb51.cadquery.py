import cadquery as cq

handle_length = 80.0
handle_width = 30.0
handle_height = 15.0
notch_dia = 12.0
pocket_width = 40.0
pocket_height = 10.0
pocket_depth = 20.0
hole_dia = 5.0
hole_spacing_x = 30.0
hole_spacing_y = 20.0
fillet_radius = 0.5
rib_thickness = 3.0
rib_height = 5.0
rib_spacing = 6.0
rib_count = 3

base_sketch = (
    cq.Sketch()
    .rect(handle_length, handle_width)
    .circle(notch_dia, mode="s")
)

result = (
    cq.Workplane("XY")
    .placeSketch(base_sketch)
    .extrude(handle_height)
)

rib_profile = (
    cq.Workplane("XY")
    .rect(rib_thickness, handle_width)
    .extrude(rib_height)
)

for i in range(rib_count):
    offset = -handle_width / 2 + rib_thickness / 2 + i * (rib_thickness + rib_spacing)
    result = (
        result.faces(">Z")
        .workplane()
        .transformed(offset=(offset, 0, 0))
        .union(rib_profile)
    )

pocket_sketch = (
    cq.Sketch()
    .rect(pocket_width, pocket_height)
    .vertices()
    .fillet(1.0)
)

result = (
    result.faces(">Y")
    .workplane()
    .placeSketch(pocket_sketch)
    .cutBlind(-pocket_depth)
)

result = (
    result.faces(">Z")
    .workplane()
    .rarray(hole_spacing_x, hole_spacing_y, 2, 2)
    .hole(hole_dia)
)

result = result.edges("|Z").fillet(fillet_radius)
