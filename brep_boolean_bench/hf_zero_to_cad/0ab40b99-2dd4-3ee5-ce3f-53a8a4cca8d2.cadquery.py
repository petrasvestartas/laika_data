import cadquery as cq
import math
flange_diameter = 80.0
flange_thickness = 8.0
pocket_outer_diameter = 40.0
pocket_shell_thickness = 2.0
pocket_depth = 6.0
chamfer_distance = 1.0
mounting_hole_diameter = 7.5
mounting_hole_radius = (flange_diameter / 2) - 10.0
mounting_hole_count = 4
cbore_diameter = 12.0
cbore_depth = 2.0
pentagon_hole_diameter = 7.5
rib_width = 8.0
rib_thickness = 2.0
rib_length = 20.0
rib_height = 4.0
result = cq.Workplane("XY").circle(flange_diameter / 2).extrude(flange_thickness)
result = result.edges().chamfer(chamfer_distance)
inner_d = pocket_outer_diameter - 2 * pocket_shell_thickness
result = result.faces(">Z").workplane().circle(inner_d / 2).cutBlind(-pocket_depth)
angle_step = 360.0 / mounting_hole_count
mount_pts = []
for i in range(mounting_hole_count):
    th = math.radians(i * angle_step)
    mount_pts.append((mounting_hole_radius * math.cos(th), mounting_hole_radius * math.sin(th)))
result = result.faces(">Z").workplane().pushPoints(mount_pts).cboreHole(mounting_hole_diameter, cbore_diameter, cbore_depth, depth=flange_thickness)
pent_radius = (inner_d / 2) - pentagon_hole_diameter / 2 - 1.0
pent_pts = []
for i in range(5):
    th = math.radians(i * 72)
    pent_pts.append((pent_radius * math.cos(th), pent_radius * math.sin(th)))
result = result.faces(">Z").workplane().pushPoints(pent_pts).hole(pentagon_hole_diameter, depth=flange_thickness)
rib = cq.Workplane("XY").rect(rib_width, rib_thickness).extrude(rib_height)
for i in range(4):
    ang = i * 90
    off = (pocket_outer_diameter / 2) + (rib_length / 2)
    x = off * math.cos(math.radians(ang))
    y = off * math.sin(math.radians(ang))
    rib_inst = rib.translate((x, y, flange_thickness / 2 - rib_height / 2)).rotate((0,0,0), (0,0,1), ang)
    result = result.union(rib_inst)
