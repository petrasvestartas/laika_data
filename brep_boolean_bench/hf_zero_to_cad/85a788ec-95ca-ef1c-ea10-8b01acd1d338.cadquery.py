import cadquery as cq
import math

outer_diameter = 80.0
flange_thickness = 10.0
rib_outer_diameter = 90.0
rib_height = 12.0
rib_overlap = 0.5
hole_diameter = 6.0
countersink_angle = 82.0
hole_pattern_count = 8
hole_circle_radius = (outer_diameter / 2) - 12.0
chamfer_size = 1.0
radial_rib_count = 3
radial_rib_width = 5.0
radial_rib_height = 4.0
radial_rib_length = rib_outer_diameter / 2 - hole_circle_radius

base = cq.Workplane('XY').circle(outer_diameter / 2).extrude(flange_thickness)
rib = (
    cq.Workplane('XY')
    .workplane(offset=flange_thickness - rib_overlap)
    .circle(rib_outer_diameter / 2)
    .circle(outer_diameter / 2)
    .extrude(rib_height + rib_overlap)
)
solid = base.union(rib)
solid = solid.edges().chamfer(chamfer_size)
radial_ribs = None
for i in range(radial_rib_count):
    angle = i * 360.0 / radial_rib_count
    rib_piece = (
        cq.Workplane('XY')
        .workplane(offset=flange_thickness + rib_height)
        .center(hole_circle_radius + radial_rib_length / 2, 0)
        .rect(radial_rib_length, radial_rib_width)
        .extrude(-radial_rib_height)
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    radial_ribs = rib_piece if radial_ribs is None else radial_ribs.union(rib_piece)
solid = solid.union(radial_ribs)
points = []
for i in range(hole_pattern_count):
    theta = math.radians(i * 360.0 / hole_pattern_count)
    x = hole_circle_radius * math.cos(theta)
    y = hole_circle_radius * math.sin(theta)
    points.append((x, y))
result = (
    solid.faces('>Z')
    .workplane()
    .pushPoints(points)
    .cskHole(hole_diameter, flange_thickness + rib_height, countersink_angle)
)
