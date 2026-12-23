import cadquery as cq

length_leg1 = 80.0
length_leg2 = 60.0
bar_thickness = 10.0
flange_thickness = 15.0
inner_corner_radius = 5.0
chamfer_distance = 4.0
hole_diameter = 8.0
hole_offset = 12.0
hole_spacing = 20.0
num_holes_horiz = 2
num_holes_vert = 2
pocket_width = 30.0
pocket_depth = 8.0
rib_height = 5.0

horizontal = (
    cq.Workplane("XY")
    .rect(length_leg1, bar_thickness)
    .translate((length_leg1 / 2.0, bar_thickness / 2.0, 0))
    .extrude(flange_thickness)
)
vertical = (
    cq.Workplane("XY")
    .rect(bar_thickness, length_leg2)
    .translate((bar_thickness / 2.0, length_leg2 / 2.0, 0))
    .extrude(flange_thickness)
)
flange = horizontal.union(vertical)

# Rounded inner concave corner via cylindrical cut
cylinder = (
    cq.Workplane("XY")
    .center(inner_corner_radius, inner_corner_radius)
    .circle(inner_corner_radius)
    .extrude(flange_thickness)
)
flange = flange.cut(cylinder)

flange = flange.edges("|Z and >X").chamfer(chamfer_distance)
flange = flange.edges("|Z and >Y").chamfer(chamfer_distance)

points_horiz = []
for i in range(num_holes_horiz):
    x = length_leg1 - hole_offset - i * hole_spacing
    y = bar_thickness / 2.0
    points_horiz.append((x, y))
points_vert = []
for i in range(num_holes_vert):
    x = bar_thickness / 2.0
    y = length_leg2 - hole_offset - i * hole_spacing
    points_vert.append((x, y))
flange = (
    flange.faces(">Z")
    .workplane()
    .pushPoints(points_horiz + points_vert)
    .hole(hole_diameter)
)

flange = (
    flange.faces(">Z")
    .workplane(offset=-flange_thickness / 2.0)
    .rect(pocket_width, pocket_depth)
    .cutBlind(pocket_depth)
)

rib = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (bar_thickness, 0),
        (0, bar_thickness),
        (0, 0),
    ])
    .close()
    .extrude(rib_height)
)
flange = flange.union(rib)

result = flange