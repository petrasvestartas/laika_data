import cadquery as cq

base_diameter = 80.0
base_thickness = 8.0
rib_count = 3
rib_thickness = 2.0
rib_height = 4.0
rib_spacing = 6.0
groove_radius = 40.0
groove_width = 6.0
groove_depth = 2.0
groove_angle = 360.0
hole_diameter = 3.0
hole_depth = 6.0
hole_circle_radius = 30.0
hole_count = 8
chamfer_distance = 0.8

base = cq.Workplane('XY').circle(base_diameter/2).extrude(base_thickness)

ribs = cq.Workplane('XY')
for i in range(rib_count):
    outer_r = (base_diameter/2) - (i * rib_spacing) - rib_spacing
    inner_r = outer_r - rib_thickness
    ribs = ribs.union(
        cq.Workplane('XY')
        .circle(outer_r)
        .circle(inner_r)
        .extrude(rib_height)
    )

profile = (
    cq.Workplane('XZ')
    .center(groove_radius, 0)
    .rect(groove_width, groove_depth)
)

groove = profile.revolve(groove_angle, (0,0,0), (0,0,1))

body = base.union(ribs).cut(groove)

result = (
    body.faces('>Z').workplane()
    .polarArray(radius=hole_circle_radius, startAngle=0, angle=360, count=hole_count)
    .hole(hole_diameter, depth=hole_depth)
    .edges('|Z')
    .chamfer(chamfer_distance)
)
