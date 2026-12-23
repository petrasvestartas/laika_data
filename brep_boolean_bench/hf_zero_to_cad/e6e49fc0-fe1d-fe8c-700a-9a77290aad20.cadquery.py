import cadquery as cq

# Parameters
overall_length = 60
overall_height = 40
wall_thickness = 8
rib_width = 20
rib_height = 25
rib_thickness = 4
slot_width = 12
slot_length = 30
chamfer_distance = 1

# Base extruded profile with step rib shape (non‑trivial outer contour)
base = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (overall_length, 0),
        (overall_length, overall_height - rib_height),
        (overall_length - rib_width, overall_height - rib_height),
        (overall_length - rib_width, overall_height),
        (0, overall_height),
    ])
    .close()
    .extrude(wall_thickness)
)

# Side slot cut on the front face (<Y)
slot_center_y = overall_height / 2
base = (
    base.faces("<Y")
    .workplane()
    .center(overall_length / 2, slot_center_y)
    .rect(slot_width, slot_length)
    .cutThruAll()
)

# Chamfer outer edges (reduced distance)
base = base.edges("|Z or >X or <X or >Y or <Y").chamfer(chamfer_distance)

# Reinforcing rib on the interior back face (>X)
rib = (
    cq.Workplane("XY")
    .center(overall_length - rib_width / 2, overall_height / 2)
    .polyline([
        (-rib_thickness / 2, -rib_height / 2),
        (rib_thickness / 2, -rib_height / 2),
        (0, rib_height / 2),
    ])
    .close()
    .extrude(wall_thickness / 2)
)

result = base.union(rib)
