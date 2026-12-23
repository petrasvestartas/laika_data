import cadquery as cq
import math

outer_radius = 45
inner_radius = 30
cover_thickness = 4
flange_overhang = 5
flange_thickness = 3
flange_bevel_angle = 10
rib_thickness = 1.5
rib_count = 12
rib_height = 2
through_hole_diameter = 2
counterbore_diameter = 4
counterbore_depth = 1.5
hole_count = 6
hole_center_radius = outer_radius + flange_overhang/2

base = cq.Workplane("XY").circle(outer_radius).extrude(cover_thickness)
flange = (cq.Workplane("XY")
          .circle(outer_radius + flange_overhang)
          .extrude(flange_thickness, taper=-flange_bevel_angle)
          .translate((0, 0, cover_thickness)))
result = base.union(flange)

rib_center_radius = inner_radius + (outer_radius - inner_radius) / 2
ribs = (cq.Workplane("XY")
        .polarArray(radius=rib_center_radius, startAngle=0, angle=360, count=rib_count)
        .rect(rib_thickness, outer_radius - inner_radius)
        .extrude(rib_height)
        .translate((0, 0, cover_thickness)))
result = result.union(ribs)

vent = cq.Workplane("XY").circle(inner_radius).extrude(cover_thickness + flange_thickness)
result = result.cut(vent)

total_thickness = cover_thickness + flange_thickness
result = (result
          .faces(">Z")
          .workplane()
          .polarArray(radius=hole_center_radius, startAngle=0, angle=360, count=hole_count)
          .hole(through_hole_diameter, total_thickness))
result = (result
          .faces(">Z")
          .workplane()
          .polarArray(radius=hole_center_radius, startAngle=0, angle=360, count=hole_count)
          .hole(counterbore_diameter, counterbore_depth))
