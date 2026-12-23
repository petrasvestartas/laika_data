import cadquery as cq
import math

flange_length = 80.0
flange_width = 80.0
flange_thickness = 10.0
rib_diameter = 40.0
pocket_diameter = 30.0
pocket_depth = 6.0
hole_diameter = 5.0
countersink_diameter = 8.5
countersink_angle = 82.0
chamfer_distance = 2.0
tab_length = 20.0
tab_width = 10.0
tab_height = flange_thickness
inner_circle_radius = 10.0
middle_circle_radius = 20.0
outer_circle_radius = 30.0
holes_per_circle = 3

base = (
    cq.Workplane("XY")
    .rect(flange_length, flange_width)
    .extrude(flange_thickness)
)

rib = (
    cq.Workplane("XY")
    .circle(rib_diameter / 2)
    .extrude(flange_thickness)
)

tabs = (
    cq.Workplane("XY")
    .union(
        cq.Workplane("XY")
        .center(0, flange_width / 2 + tab_width / 2)
        .rect(tab_length, tab_width)
        .extrude(tab_height)
    )
    .union(
        cq.Workplane("XY")
        .center(0, -flange_width / 2 - tab_width / 2)
        .rect(tab_length, tab_width)
        .extrude(tab_height)
    )
    .union(
        cq.Workplane("XY")
        .center(flange_length / 2 + tab_width / 2, 0)
        .rect(tab_width, tab_length)
        .extrude(tab_height)
    )
    .union(
        cq.Workplane("XY")
        .center(-flange_length / 2 - tab_width / 2, 0)
        .rect(tab_width, tab_length)
        .extrude(tab_height)
    )
)

combined = base.union(rib).union(tabs)

pre_chamfer = combined.edges("|Z").chamfer(chamfer_distance)
pre_chamfer = pre_chamfer.edges(">Z").chamfer(chamfer_distance)
pre_chamfer = pre_chamfer.edges("<Z").chamfer(chamfer_distance)

pocketed = (
    pre_chamfer.faces(">Z")
    .workplane()
    .circle(pocket_diameter / 2)
    .cutBlind(-pocket_depth)
)

hole_points = []
for radius in [inner_circle_radius, middle_circle_radius, outer_circle_radius]:
    for j in range(holes_per_circle):
        angle = 2 * math.pi * j / holes_per_circle
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)
        hole_points.append((x, y))

csk = (
    pocketed.faces(">Z")
    .workplane()
    .pushPoints(hole_points)
    .cskHole(hole_diameter, countersink_diameter, countersink_angle)
)

result = csk
