import cadquery as cq

base_radius = 20
top_radius = 30
height = 60
clearance_diameter = 10
chamfer_dist = 0.8
rib_thickness = 4
rib_width = 20
rib_height = 12
side_hole_dia = 6
side_hole_spacing = 30
side_hole_offset = 15
mount_hole_pattern = 2

base_sketch = (
    cq.Sketch()
    .circle(base_radius)
    .rect(base_radius * 2, base_radius / 2, mode='s')
)

top_sketch = (
    cq.Sketch()
    .circle(top_radius)
    .rect(top_radius * 2, top_radius / 3, mode='s')
)

body = (
    cq.Workplane('XY')
    .placeSketch(base_sketch, top_sketch.moved(z=height))
    .loft()
)

body = (
    body.faces('>Z')
    .workplane()
    .hole(clearance_diameter)
)

body = (
    body.edges()
    .chamfer(chamfer_dist)
)

body = (
    body.workplane()
    .transformed(offset=(top_radius - side_hole_offset, 0, 0))
    .rarray(side_hole_spacing, 1, mount_hole_pattern, 1)
    .hole(side_hole_dia)
)

body = (
    body.workplane()
    .transformed(offset=(-(top_radius - side_hole_offset), 0, 0))
    .rarray(side_hole_spacing, 1, mount_hole_pattern, 1)
    .hole(side_hole_dia)
)

rib = (
    cq.Workplane('XY')
    .workplane(offset=height / 2)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

body = body.union(rib)

body = (
    body.faces('>Z')
    .workplane()
    .rect(rib_width / 2, rib_thickness)
    .cutBlind(rib_height / 2)
)

result = body