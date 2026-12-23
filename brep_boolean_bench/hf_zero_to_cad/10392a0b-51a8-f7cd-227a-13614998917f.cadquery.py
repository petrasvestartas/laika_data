import cadquery as cq
import math

outer_radius = 45.0
bracket_height = 30.0
wall_thickness = 4.0
pocket_start_z = 5.0
pocket_depth = 15.0
pocket_top_radius = wall_thickness * 0.6
pocket_bottom_radius = wall_thickness * 1.4
set_screw_diameter = 4.0
set_screw_countersink_diameter = 7.0
set_screw_countersink_angle = 82.0
set_screw_shaft_length = 12.0
set_screw_position_z = bracket_height * 0.6
chamfer_distance = 0.8

result = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(bracket_height)
    .shell(-wall_thickness)
)

pocket = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=pocket_start_z)
    .add(cq.Solid.makeCone(pocket_top_radius, pocket_bottom_radius, pocket_depth))
)
result = result.cut(pocket)

csk_head_radius = set_screw_countersink_diameter / 2.0
csk_angle_rad = math.radians(set_screw_countersink_angle / 2.0)
csk_height = csk_head_radius / math.tan(csk_angle_rad)

countersink = (
    cq.Workplane("XY")
    .center(outer_radius - wall_thickness / 2.0, set_screw_position_z)
    .transformed(rotate=(0, 90, 0))
    .add(cq.Solid.makeCone(csk_head_radius, set_screw_diameter / 2.0, csk_height))
)
result = result.cut(countersink)

shaft_hole = (
    cq.Workplane("XY")
    .center(outer_radius - wall_thickness / 2.0, set_screw_position_z)
    .transformed(rotate=(0, 90, 0))
    .circle(set_screw_diameter / 2.0)
    .extrude(-set_screw_shaft_length)
)
result = result.cut(shaft_hole)

result = result.edges().chamfer(chamfer_distance)
