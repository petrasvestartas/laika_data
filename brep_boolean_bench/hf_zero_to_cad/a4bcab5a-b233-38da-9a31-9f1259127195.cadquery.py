import cadquery as cq

panel_width = 100.0
panel_height = 70.0
panel_thickness = 5.0

boss_radius = 10.0
boss_height = 8.0
boss_rect_width = 30.0
boss_rect_height = 20.0

hole_diameter = 6.0
num_holes = 6
hole_spacing = 12.0
hole_start_x = -((num_holes - 1) * hole_spacing) / 2.0

chamfer_size = 0.5

result = cq.Workplane("XY").box(panel_width, panel_height, panel_thickness)

# Rectangular part of central boss
result = result.workplane(offset=panel_thickness/2, centerOption='CenterOfBoundBox')\
    .center(0, 0)\
    .rect(boss_rect_width, boss_rect_height)\
    .extrude(boss_height)

# Cylindrical addition to boss (overlaps rectangular part)
result = result.union(
    cq.Workplane("XY")
    .center(0, 0)
    .circle(boss_radius)
    .extrude(boss_height)
)

for i in range(num_holes):
    result = (result.workplane(offset=panel_thickness/2, centerOption='CenterOfBoundBox')
              .center(hole_start_x + i*hole_spacing, 0)
              .circle(hole_diameter/2)
              .cutThruAll())

result = result.edges("|Z").chamfer(chamfer_size)
