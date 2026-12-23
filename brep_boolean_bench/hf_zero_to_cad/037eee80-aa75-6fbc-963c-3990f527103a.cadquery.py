import cadquery as cq

outer_radius = 45
inner_radius = 30
retainer_thickness = 12
pocket_width = 15
pocket_length = 10
pocket_depth = 6
rib_width = 8
rib_height = 30
rib_thickness = 5
rib_count = 3
hole_diameter = 4
hole_count = 23
hole_pattern_radius = outer_radius - (outer_radius - inner_radius)/2 - 1
chamfer_len = 1

base_sketch = cq.Sketch().circle(outer_radius).circle(inner_radius)

result = (
    cq.Workplane("XY")
    .placeSketch(base_sketch)
    .extrude(retainer_thickness)
)

result = (
    result
    .faces("<Z")
    .workplane()
    .rect(pocket_width, pocket_length)
    .cutBlind(pocket_depth)
)

rib_radius = outer_radius - rib_thickness/2
result = (
    result
    .faces(">Z")
    .workplane()
    .polarArray(count=rib_count, radius=rib_radius, startAngle=0, angle=360)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)

result = (
    result
    .faces(">Z")
    .workplane()
    .polarArray(count=hole_count, radius=hole_pattern_radius, startAngle=0, angle=360)
    .hole(hole_diameter)
)

result = result.edges("|Z").chamfer(chamfer_len)
