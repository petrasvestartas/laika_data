import cadquery as cq

arm_length = 80
arm_width = 20
arm_thickness = 8
pivot_radius = 12
roll_radius = 2
pin_hole_diameter = 6
counterbore_diameter = 10
counterbore_depth = 5
rib_height = 4
rib_thickness = 6

base = cq.Workplane("XY").rect(arm_length, arm_width).extrude(arm_thickness)
base = base.edges("|Z").fillet(roll_radius)
pivot = cq.Workplane("XY").center(arm_length/2, 0).circle(pivot_radius).extrude(arm_thickness)
part = base.union(pivot)
rib = (
    part.faces(">Z").workplane()
    .center(arm_length/3, 0)
    .rect(rib_thickness, rib_height)
    .extrude(rib_height)
)
part = part.union(rib)
counterbore_x = arm_length * 0.4
counterbore = (
    cq.Workplane("XY")
    .center(counterbore_x, 0)
    .circle(counterbore_diameter/2)
    .extrude(counterbore_depth)
)
through_hole = (
    cq.Workplane("XY")
    .center(counterbore_x, 0)
    .circle(pin_hole_diameter/2)
    .extrude(arm_thickness)
)
part = part.cut(counterbore).cut(through_hole)
result = part