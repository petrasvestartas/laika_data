import cadquery as cq

outer_diameter = 80.0
inner_diameter = 20.0
plate_thickness = 8.0
central_hole_dia = 5.0
tap_hole_dia = 6.0
edge_chamfer = 1.0
central_chamfer = 0.5
rib_thickness = 2.0
rib_height = 3.0
slot_width = 30.0
slot_height = 10.0

base_sketch = (
    cq.Workplane("XY")
    .sketch()
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .rect(slot_width, slot_height)
    .finalize()
)

base_plate = cq.Workplane("XY").add(base_sketch).extrude(plate_thickness)

base_plate = base_plate.edges().chamfer(edge_chamfer)

base_plate = base_plate.faces(">Z").workplane().hole(central_hole_dia)

rib = (
    cq.Workplane("XY")
    .circle((inner_diameter / 2) + rib_thickness)
    .circle(inner_diameter / 2)
    .extrude(rib_height)
    .translate((0, 0, plate_thickness))
)

assembly = base_plate.union(rib)

hole_radius = (outer_diameter / 2) - edge_chamfer - (tap_hole_dia / 2)
assembly = (
    assembly.faces(">Z")
    .workplane()
    .polarArray(radius=hole_radius, count=8, startAngle=0, angle=360)
    .hole(tap_hole_dia)
)

result = assembly