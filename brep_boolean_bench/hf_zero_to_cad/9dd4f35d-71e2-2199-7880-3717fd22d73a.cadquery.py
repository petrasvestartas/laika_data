import cadquery as cq
import math

handle_length = 80.0
outer_diameter = 40.0
outer_radius = outer_diameter / 2.0
wall_thickness = 2.0
knurl_depth = 2.0
knurl_width = 5.0
knurl_band_height = 6.0
knurl_ring_center = handle_length / 2.0
ridge_width = 2.0
mount_hole_diameter = 6.0
mount_hole_depth = 25.0
chamfer_distance = 0.5

base = cq.Workplane('XY').circle(outer_radius).extrude(handle_length)
shell = base.shell(-wall_thickness)
inner_knurl_radius = outer_radius - 0.1
knurl_outer = (cq.Workplane('XY')
               .circle(outer_radius + knurl_depth)
               .circle(inner_knurl_radius)
               .extrude(knurl_band_height)
               .translate((0, 0, knurl_ring_center - knurl_band_height/2)))
ridge = (cq.Workplane('XY')
         .rect(ridge_width, knurl_band_height)
         .extrude(knurl_depth)
         .translate((outer_radius, 0, knurl_ring_center - knurl_band_height/2)))
ridge_count = int(2 * math.pi * outer_radius / (ridge_width * 2))
ridges = ridge
for i in range(1, ridge_count):
    angle = 360.0 * i / ridge_count
    ridges = ridges.union(ridge.rotate((0,0,0), (0,0,1), angle))
knurl = knurl_outer.union(ridges)
body = shell.union(knurl)
hole_cylinder = (cq.Workplane('XY')
                .circle(mount_hole_diameter/2)
                .extrude(mount_hole_depth)
                .translate((0, 0, handle_length - mount_hole_depth)))
body = body.cut(hole_cylinder)
body = body.faces('>Z').edges().chamfer(chamfer_distance)
body = body.faces('<Z').edges().chamfer(chamfer_distance)
result = body