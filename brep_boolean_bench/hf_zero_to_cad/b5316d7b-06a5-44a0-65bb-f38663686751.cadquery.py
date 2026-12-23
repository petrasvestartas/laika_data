import cadquery as cq

plate_length = 100
plate_width = 60
plate_thickness = 8
corner_fillet_radius = 2
hole_diameter = 5
hole_spacing_x = 30
hole_spacing_y = 20
hole_rows = 2
hole_cols = 4
stagger_offset = 10
rib_height = 4
rib_width = 10
rib_length = plate_length - 20
rib_fillet = 2
chamfer_distance = 1

base = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

pocket = (
    cq.Workplane("XY")
    .rect(plate_length - 20, plate_width - 30)
    .extrude(plate_thickness / 2)
    .translate((0, 0, plate_thickness / 4))
)

base = base.cut(pocket)

base = base.edges("|Z").fillet(corner_fillet_radius)

rib = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(rib_length, rib_width)
    .extrude(rib_height)
    .translate((0, 0, plate_thickness))
)

result = base.union(rib)

x_start = - (hole_spacing_x * (hole_cols - 1) / 2)
y_start = - (hole_spacing_y * (hole_rows - 1) / 2)
points = []
for i in range(hole_cols):
    for j in range(hole_rows):
        x = x_start + i * hole_spacing_x
        if j % 2 == 1:
            x += stagger_offset
        y = y_start + j * hole_spacing_y
        points.append((x, y))

result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter, depth=plate_thickness + rib_height)
)

result = result.edges("|Z").chamfer(chamfer_distance)
