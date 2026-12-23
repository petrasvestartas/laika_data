import cadquery as cq

arm_length = 40.0
arm_width = 12.0
center_thickness = 8.0
boss_radius = 6.0
boss_height = 12.0
hole_dia = 5.0
hole_depth = boss_height + center_thickness
chamfer_size = 1.0
clearance_edge = 2.0
pocket_width = 6.0
pocket_depth = 4.0

half_w = arm_width / 2.0
full_len = arm_length + half_w

pts = [
    (-half_w, -full_len),
    (-half_w, -half_w),
    (-full_len, -half_w),
    (-full_len, half_w),
    (-half_w, half_w),
    (-half_w, full_len),
    (half_w, full_len),
    (half_w, half_w),
    (full_len, half_w),
    (full_len, -half_w),
    (half_w, -half_w),
    (half_w, -full_len)
]

cross_section = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(center_thickness)
)

boss = cq.Workplane("XY").circle(boss_radius).extrude(boss_height)

part = cross_section.union(boss)

part = part.edges("|Z").chamfer(chamfer_size)

for x, y in [(full_len, 0), (-full_len, 0), (0, full_len), (0, -full_len)]:
    part = (
        part.faces(">Z").workplane()
        .pushPoints([(x, y)])
        .hole(hole_dia, depth=hole_depth)
    )

for x, y in [(half_w + arm_length/2, 0), (-(half_w + arm_length/2), 0), (0, half_w + arm_length/2), (0, -(half_w + arm_length/2))]:
    part = (
        part.faces(">Z").workplane()
        .center(x, y)
        .rect(pocket_width, arm_width)
        .cutBlind(-pocket_depth)
    )

result = part