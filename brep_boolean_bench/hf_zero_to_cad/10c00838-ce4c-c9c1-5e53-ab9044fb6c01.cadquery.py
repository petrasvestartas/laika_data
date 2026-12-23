import cadquery as cq
import math
overall_length = 80.0
outer_diameter = 30.0
wall_thickness = 3.0
rib_height = 6.0
rib_thickness = 2.0
rib_length = 20.0
rib_spacing = 12.0
clip_hole_diameter = 8.0
outer_radius = outer_diameter / 2.0
base = (cq.Workplane('XY')
        .circle(outer_radius)
        .extrude(overall_length)
        .shell(-wall_thickness))
hole_cyl = (cq.Workplane('YZ')
            .circle(clip_hole_diameter / 2.0)
            .extrude(wall_thickness * 2.0)
            .translate((outer_radius - wall_thickness / 2.0, 0, overall_length / 2.0)))
base = base.cut(hole_cyl)
rib_count = int((overall_length - rib_spacing) // rib_spacing)
for i in range(rib_count):
    z_pos = rib_spacing / 2.0 + i * rib_spacing
    angle = i * 360.0 / rib_count
    rib = (cq.Workplane('XY')
            .center(outer_radius - wall_thickness / 2.0 - rib_height / 2.0, 0)
            .box(rib_height, rib_thickness, rib_length)
            .rotate((0, 0, 0), (0, 0, 1), angle)
            .translate((0, 0, z_pos)))
    base = base.union(rib)
result = base