import cadquery as cq

base_size = 70.0
base_thickness = 5.0
fin_height = 20.0
fin_thickness = 3.0
fin_spacing = 12.0
fin_chamfer = 0.5
mounting_hole_dia = 3.0
boss_radius = 8.0
boss_height = 8.0
num_fins = 5
fin_margin = (base_size - (num_fins - 1) * fin_spacing) / 2.0
fin_start_x = -base_size / 2.0 + fin_margin
fin_start_y = -base_size / 2.0 + fin_margin

result = cq.Workplane("XY").rect(base_size, base_size).extrude(base_thickness)
result = result.faces(">Z").workplane().circle(boss_radius).extrude(boss_height)

hole_positions = [
    (base_size/2 - 10, base_size/2 - 10),
    (-base_size/2 + 10, base_size/2 - 10),
    (base_size/2 - 10, -base_size/2 + 10),
    (-base_size/2 + 10, -base_size/2 + 10),
]
result = result.faces(">Z").workplane().pushPoints(hole_positions).hole(mounting_hole_dia)

points = []
for i in range(num_fins):
    for j in range(num_fins):
        x = fin_start_x + i * fin_spacing
        y = fin_start_y + j * fin_spacing
        points.append((x, y))

for pt in points:
    fin = (
        cq.Workplane("XY")
        .center(pt[0], pt[1])
        .polyline([
            (0, 0),
            (fin_thickness, 0),
            (fin_thickness/2, fin_height)
        ])
        .close()
        .extrude(fin_height)
        .edges("|Z")
        .chamfer(fin_chamfer)
    )
    result = result.union(fin)
