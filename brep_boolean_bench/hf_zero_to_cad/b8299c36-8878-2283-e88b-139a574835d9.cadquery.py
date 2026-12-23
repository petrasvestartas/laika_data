import cadquery as cq
import math

base_radius = 20.0
base_height = 5.0
arm_length = 50.0
arm_outer_radius = 12.0
arm_inner_radius = 8.0
inner_fillet_radius = 2.0
blind_hole_diameter = 4.0
blind_hole_depth = 15.0
rib_width = 30.0
rib_thickness = 3.0
rib_height = 6.0
hole_angle_1 = 45.0
hole_angle_2 = -45.0

outer_profile = (
    cq.Workplane("XZ")
    .polyline([
        (base_radius, 0),
        (base_radius, base_height),
        (arm_outer_radius, base_height + arm_length),
        (base_radius, base_height + arm_length),
    ])
    .close()
    .revolve()
)

inner_cylinder = (
    cq.Workplane()
    .cylinder(base_height + arm_length, arm_inner_radius)
)

inner_cylinder = inner_cylinder.faces("<Z").edges().fillet(inner_fillet_radius)

result = outer_profile.cut(inner_cylinder)

hole_points = [
    (
        arm_outer_radius * math.cos(math.radians(hole_angle_1)),
        arm_outer_radius * math.sin(math.radians(hole_angle_1)),
    ),
    (
        arm_outer_radius * math.cos(math.radians(hole_angle_2)),
        arm_outer_radius * math.sin(math.radians(hole_angle_2)),
    ),
]

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(hole_points)
    .hole(blind_hole_diameter, blind_hole_depth)
)

rib = (
    result.faces("<Z")
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

result = result.union(rib)
