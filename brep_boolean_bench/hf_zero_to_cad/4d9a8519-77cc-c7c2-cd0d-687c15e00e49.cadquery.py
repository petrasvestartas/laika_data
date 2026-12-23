import cadquery as cq

outer_radius = 15.0
wall_thickness = 2.0
inner_radius = outer_radius - wall_thickness
elbow_center_radius = 30.0
chamfer_size = 0.8
rib_thickness = 2.0
rib_width = 10.0
rib_height = 12.0
rib_angle = 45.0

outer = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .transformed(offset=(elbow_center_radius, 0, elbow_center_radius), rotate=(0, 90, 0))
    .circle(outer_radius)
    .loft()
)

inner = (
    cq.Workplane("XY")
    .circle(inner_radius)
    .transformed(offset=(elbow_center_radius, 0, elbow_center_radius), rotate=(0, 90, 0))
    .circle(inner_radius)
    .loft()
)

pipe = outer.cut(inner)

pipe = pipe.edges().chamfer(chamfer_size)

def rib_at_angle(angle_deg):
    import math
    rad = math.radians(angle_deg)
    x = elbow_center_radius * math.cos(rad) / 2
    y = elbow_center_radius * math.sin(rad) / 2
    z = elbow_center_radius / 2
    return (
        cq.Workplane()
        .transformed(offset=(x, y, z), rotate=(0, angle_deg, 0))
        .box(rib_thickness, rib_width, rib_height)
    )

rib1 = rib_at_angle(rib_angle)
rib2 = rib_at_angle(-rib_angle)

result = pipe.union(rib1).union(rib2)
