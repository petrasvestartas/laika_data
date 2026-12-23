import cadquery as cq

flange_length = 80.0
flange_width = 50.0
flange_thickness = 6.0
corner_fillet_radius = 3.0
rib_width = 6.0
rib_height = 4.0
rib_positions = [-flange_length/3, flange_length/3]
boss_diameter = 20.0
boss_height = 8.0
hole_diameter = 5.0
hole_clearance = 2.0
hole_columns = 3
hole_rows = 2
hole_spacing_x = 20.0
hole_spacing_y = 15.0

base = (
    cq.Workplane("XY")
    .box(flange_length, flange_width, flange_thickness)
    .edges("|Z")
    .fillet(corner_fillet_radius)
)

ribs = cq.Workplane("XY")
for x in rib_positions:
    ribs = ribs.union(
        cq.Workplane("XY")
        .center(x, 0)
        .rect(rib_width, flange_width)
        .extrude(rib_height)
    )

boss = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(boss_diameter / 2)
    .extrude(boss_height)
)

result = base.union(ribs).union(boss)

points = []
for i in range(hole_columns):
    x = (i - (hole_columns - 1) / 2) * hole_spacing_x
    for j in range(hole_rows):
        y = (j - (hole_rows - 1) / 2) * hole_spacing_y
        points.append((x, y))

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter + hole_clearance)
)
