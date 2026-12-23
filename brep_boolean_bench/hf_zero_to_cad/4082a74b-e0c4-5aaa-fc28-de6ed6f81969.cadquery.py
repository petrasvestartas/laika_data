import cadquery as cq
import math

disc_radius = 40
disc_thickness = 8
hub_radius = 12
flange_outer_radius = 60
flange_thickness = 4
fillet_radius = 2
central_hole_dia = 6
countersink_dia = 10
countersink_angle = 82
mounting_hole_dia = 4
mounting_hole_count = 4
mounting_hole_circle_radius = flange_outer_radius - 6
chamfer_distance = 1

profile = (
    cq.Workplane("XZ")
    .moveTo(hub_radius, 0)
    .lineTo(disc_radius, 0)
    .threePointArc((disc_radius + flange_thickness, disc_thickness / 2), (disc_radius + flange_thickness, disc_thickness))
    .lineTo(flange_outer_radius, disc_thickness)
    .lineTo(flange_outer_radius, disc_thickness + flange_thickness)
    .lineTo(0, disc_thickness + flange_thickness)
    .close()
)

solid = profile.revolve()

solid = solid.faces(">Z").edges().fillet(fillet_radius)

solid = (
    solid.faces("<Z")
    .workplane()
    .cskHole(central_hole_dia, countersink_dia, countersink_angle, depth=flange_thickness / 2)
)

mounting_pts = []
for i in range(mounting_hole_count):
    angle = 2 * math.pi * i / mounting_hole_count
    x = mounting_hole_circle_radius * math.cos(angle)
    y = mounting_hole_circle_radius * math.sin(angle)
    mounting_pts.append((x, y))

solid = (
    solid.faces(">Z")
    .workplane(offset=-flange_thickness/2)
    .pushPoints(mounting_pts)
    .hole(mounting_hole_dia)
)

solid = solid.faces("<Z").edges().chamfer(chamfer_distance)

result = solid