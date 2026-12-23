import cadquery as cq
import math
outer_diameter = 50.0
outer_radius = outer_diameter/2
thickness = 10.0
central_hole_diameter = 20.0
set_screw_diameter = 4.0
set_screw_radius = (outer_radius + central_hole_diameter/2)/2
tooth_height = 5.0
tooth_count = 5
tooth_angle = 360.0/tooth_count
tooth_width = 0.8 * (2*math.pi*outer_radius/tooth_count)
chamfer_distance = 0.5
# Base cylinder
result = (cq.Workplane("XY")
          .circle(outer_radius)
          .extrude(thickness))
# Central clearance hole
result = (result.faces(">Z")
          .workplane()
          .hole(central_hole_diameter))
# Single tooth block positioned on +X side
tooth = (cq.Workplane("XY")
         .rect(tooth_width, thickness)
         .extrude(tooth_height)
         .translate((outer_radius + tooth_height/2, 0, 0)))
# Replicate tooth around Z axis
for i in range(tooth_count):
    angle = i * tooth_angle
    result = result.union(tooth.rotate((0, 0, 0), (0, 0, 1), angle))
# Set screw holes at four quadrants
points = [
    (set_screw_radius, 0),
    (0, set_screw_radius),
    (-set_screw_radius, 0),
    (0, -set_screw_radius)
]
result = (result.faces(">Z")
          .workplane()
          .pushPoints(points)
          .hole(set_screw_diameter))
# Chamfer outer edges for safety
result = result.edges("|Z").chamfer(chamfer_distance)
