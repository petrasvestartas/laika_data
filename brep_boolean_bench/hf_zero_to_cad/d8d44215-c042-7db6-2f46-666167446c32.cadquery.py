import cadquery as cq
import math

outer_diameter = 80.0
wall_thickness = 5.0
body_length = 100.0
inner_diameter = outer_diameter - 2 * wall_thickness
flange_thickness = 10.0
flange_outer_diameter = 100.0
inlet_step1_diameter = 30.0
inlet_step1_length = 15.0
inlet_step2_diameter = 15.0
inlet_step2_length = 30.0
step_fillet_radius = 2.0
vent_diameter = 10.0
mount_hole_diameter = 5.0
mount_hole_setback = 10.0
mount_hole_count = 4
chamfer_distance = 1.0

body = (
    cq.Workplane("XY")
    .cylinder(body_length, outer_diameter / 2)
)

flange = (
    cq.Workplane("XY")
    .cylinder(flange_thickness, flange_outer_diameter / 2)
    .translate((0, 0, body_length / 2 + flange_thickness / 2))
)

valve = body.union(flange)

inner_cavity = (
    cq.Workplane("XY")
    .cylinder(body_length, inner_diameter / 2)
)
valve = valve.cut(inner_cavity)

step1 = (
    cq.Workplane("XY")
    .circle(inlet_step1_diameter / 2)
    .extrude(inlet_step1_length)
)
step2 = (
    cq.Workplane("XY", origin=(0, 0, inlet_step1_length))
    .circle(inlet_step2_diameter / 2)
    .extrude(inlet_step2_length)
)
step_cut = step1.union(step2).fillet(step_fillet_radius)
valve = valve.cut(step_cut)

vent = (
    cq.Workplane("XY")
    .circle(vent_diameter / 2)
    .extrude(body_length + flange_thickness)
)
valve = valve.cut(vent)

mount_radius = (flange_outer_diameter / 2) - mount_hole_setback
points = [(mount_radius * math.cos(2 * math.pi * i / mount_hole_count),
           mount_radius * math.sin(2 * math.pi * i / mount_hole_count))
          for i in range(mount_hole_count)]
for pt in points:
    valve = valve.cut(
        cq.Workplane("XY")
        .center(pt[0], pt[1])
        .circle(mount_hole_diameter / 2)
        .extrude(flange_thickness + 2)
    )

valve = valve.edges("|Z").chamfer(chamfer_distance)

result = valve